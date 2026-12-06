#!/usr/bin/env python3
"""Run preregistered E07 Gaussian controls for abstract M_d (not nuclear physics)."""
import argparse
import csv
import hashlib
import json
import math
import platform
import random
import resource
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "outputs" / "md_geometry_stability"
PROTOCOL = ROOT / "iterations" / "I-0002.md"
MODELS = (
    ("isotropic", 0, None),
    ("anisotropic", 1, None),
    ("translated_mu_0.5", 2, 0.5),
    ("translated_mu_0.75", 3, 0.75),
    ("translated_mu_1.0", 4, 1.0),
)
METRICS = ("centroid_ratio", "covariance_anisotropy")


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def peak_rss_bytes():
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return int(peak if sys.platform == "darwin" else peak * 1024)


def gaussian_point(rng, dimension, model, mu):
    if model == "anisotropic":
        return [rng.gauss(0.0, math.sqrt(index + 1)) for index in range(dimension)]
    point = [rng.gauss(0.0, 1.0) for _ in range(dimension)]
    if mu is not None:
        point[0] += mu
    return point


def random_frame(dimension, projection_dimension, seed):
    """Return projection_dimension orthonormal rows using seeded Gram-Schmidt."""
    rng = random.Random(seed)
    rows = []
    for _ in range(projection_dimension):
        vector = [rng.gauss(0.0, 1.0) for _ in range(dimension)]
        for basis in rows:
            overlap = sum(x * y for x, y in zip(vector, basis))
            vector = [x - overlap * y for x, y in zip(vector, basis)]
        norm = math.sqrt(sum(x * x for x in vector))
        if norm <= 1e-14:
            raise ArithmeticError("random frame Gram-Schmidt produced a zero row")
        rows.append([x / norm for x in vector])
    return rows


def project(point, basis):
    if basis is None:
        return point
    return [sum(weight * value for weight, value in zip(row, point)) for row in basis]


def projected_population(mean, covariance_diagonal, basis):
    if basis is None:
        projected_mean = list(mean)
        covariance = [[covariance_diagonal[i] if i == j else 0.0
                       for j in range(len(mean))] for i in range(len(mean))]
    else:
        projected_mean = [sum(row[i] * mean[i] for i in range(len(mean))) for row in basis]
        covariance = [
            [sum(left[i] * right[i] * covariance_diagonal[i] for i in range(len(mean)))
             for right in basis]
            for left in basis
        ]
    k = len(projected_mean)
    trace = sum(covariance[i][i] for i in range(k))
    mean_norm = math.sqrt(sum(value * value for value in projected_mean))
    centroid = mean_norm / math.sqrt(trace)
    average_variance = trace / k
    anisotropy = math.sqrt(sum(
        (covariance[i][j] - (average_variance if i == j else 0.0)) ** 2
        for i in range(k) for j in range(k)
    )) / trace
    return centroid, anisotropy


def sample_metrics(points, basis, prefix_size, draw_count):
    """Compute both nested-prefix metrics in one traversal of each projection."""
    total = None
    squares = None
    first = None
    k = len(points[0]) if basis is None else len(basis)
    targets = {prefix_size, draw_count}
    result = {}
    for index, point in enumerate(points, start=1):
        y = project(point, basis)
        if total is None:
            total = [0.0] * k
            squares = [[0.0] * k for _ in range(k)]
        for i in range(k):
            total[i] += y[i]
            for j in range(k):
                squares[i][j] += y[i] * y[j]
        if index in targets:
            mean = [value / index for value in total]
            covariance = [[(squares[i][j] - index * mean[i] * mean[j]) / (index - 1)
                           for j in range(k)] for i in range(k)]
            trace = sum(covariance[i][i] for i in range(k))
            if not math.isfinite(trace) or trace <= 0.0:
                raise ArithmeticError("sample covariance has nonpositive or nonfinite trace")
            average_variance = trace / k
            centroid = math.sqrt(sum(value * value for value in mean)) / math.sqrt(trace)
            anisotropy = math.sqrt(sum(
                (covariance[i][j] - (average_variance if i == j else 0.0)) ** 2
                for i in range(k) for j in range(k)
            )) / trace
            result[index] = (centroid, anisotropy)
    if set(result) != targets:
        raise ArithmeticError("did not record both preregistered nested sample sizes")
    return result


def check_limits(start, max_seconds, max_rss_bytes):
    elapsed = time.perf_counter() - start
    rss = peak_rss_bytes()
    if elapsed > max_seconds:
        raise TimeoutError(f"predeclared time limit exceeded: {elapsed:.1f}s > {max_seconds:.1f}s")
    if rss > max_rss_bytes:
        raise MemoryError(f"predeclared peak RSS exceeded: {rss} > {max_rss_bytes} bytes")
    return elapsed, rss


def verify_population_reference():
    for dimension in range(2, 17):
        unit_centroid, unit_anisotropy = projected_population(
            [0.0] * dimension, [1.0] * dimension, None
        )
        if abs(unit_centroid) > 1e-14 or abs(unit_anisotropy) > 1e-14:
            raise ArithmeticError("isotropic Gaussian population reference is not zero")
        expected = math.sqrt(sum((i + 1 - (dimension + 1) / 2) ** 2
                                 for i in range(dimension))) / sum(range(1, dimension + 1))
        _, observed = projected_population(
            [0.0] * dimension, [float(i + 1) for i in range(dimension)], None
        )
        if not math.isclose(observed, expected, rel_tol=1e-12, abs_tol=1e-14):
            raise ArithmeticError(f"anisotropic analytic reference check failed at d={dimension}")


def csv_writer(path, fieldnames):
    stream = path.open("w", newline="", encoding="utf-8")
    writer = csv.DictWriter(stream, fieldnames=fieldnames)
    writer.writeheader()
    return stream, writer


def summarize_rows(path):
    grouped = {}
    with path.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            key = (int(row["dimension"]), row["model"], int(row["sample_size"]),
                   row["projection"], int(row["projection_dimension"]))
            grouped.setdefault(key, []).append(row)
    output = []
    for key, rows in sorted(grouped.items()):
        dimension, model, sample_size, projection, projection_dimension = key
        per_replicate = {}
        for row in rows:
            rep = int(row["replicate"])
            per_replicate.setdefault(rep, []).append(row)
        record = {
            "dimension": dimension,
            "model": model,
            "sample_size": sample_size,
            "projection": projection,
            "projection_dimension": projection_dimension,
            "replicates": len(per_replicate),
            "frames_per_replicate": len(next(iter(per_replicate.values()))),
        }
        for metric in METRICS:
            replicate_values = [
                sum(float(row[metric]) for row in rep_rows) / len(rep_rows)
                for _, rep_rows in sorted(per_replicate.items())
            ]
            frame_values = [float(row[metric]) for row in rows]
            analytic_values = [float(row[f"analytic_{metric}_population"]) for row in rows]
            average = statistics.mean(replicate_values)
            mc_se = statistics.stdev(replicate_values) / math.sqrt(len(replicate_values))
            record[f"{metric}_replicate_mean"] = f"{average:.12g}"
            record[f"{metric}_replicate_mc_se"] = f"{mc_se:.12g}"
            record[f"{metric}_frame_value_mean"] = f"{statistics.mean(frame_values):.12g}"
            record[f"{metric}_frame_value_sd"] = f"{statistics.stdev(frame_values) if len(frame_values) > 1 else 0.0:.12g}"
            record[f"{metric}_analytic_population_mean"] = f"{statistics.mean(analytic_values):.12g}"
            record[f"{metric}_mean_minus_analytic_population"] = f"{average - statistics.mean(analytic_values):.12g}"
        output.append(record)
    return output


def run(args):
    if args.d_min != 2 or args.d_max != 16 or args.draws != 10000 or args.prefix != 5000 or args.replicates != 3 or args.frames != 4:
        raise SystemExit("E07 is frozen at d=2..16, draws=10000, prefix=5000, replicates=3, frames=4")
    if args.max_seconds != 1200 or args.max_rss_gb != 2.0:
        raise SystemExit("E07 compute limits are frozen at 20 minutes and 2 GB")
    verify_population_reference()
    if OUT.exists() and any(OUT.iterdir()):
        raise SystemExit(f"refusing to overwrite existing E07 artifacts: {OUT}")
    OUT.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    max_rss_bytes = int(args.max_rss_gb * 1024 ** 3)
    source_commit = __import__("subprocess").check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()
    protocol_commit = "36efbe2"
    protocol_hash = __import__("subprocess").check_output(
        ["git", "show", f"{protocol_commit}:iterations/I-0002.md"], cwd=ROOT
    )
    protocol_sha256 = hashlib.sha256(protocol_hash).hexdigest()
    manifest = {
        "run_id": "E07-20261205-002",
        "experiment_id": "E07",
        "run_utc": datetime.now(timezone.utc).isoformat(),
        "status": "running",
        "command": "python3 scripts/md_geometry_stability.py --d-min 2 --d-max 16 --draws 10000 --prefix 5000 --replicates 3 --frames 4 --seed 20261206",
        "working_directory": str(ROOT),
        "preregistration_commit": protocol_commit,
        "preregistration_path": "iterations/I-0002.md",
        "preregistration_sha256_at_commit": protocol_sha256,
        "execution_commit": source_commit,
        "code_sha256": sha256(Path(__file__)),
        "software_versions": {"python": sys.version.split()[0], "implementation": platform.python_implementation()},
        "platform": platform.platform(),
        "seed": args.seed,
        "units": "dimensionless",
        "parameters": {"dimensions": [2, 16], "sample_sizes": [args.prefix, args.draws], "replicates": args.replicates, "frames_per_projection_dimension": args.frames, "translated_means": [0.5, 0.75, 1.0]},
        "limits": {"wall_seconds": args.max_seconds, "peak_rss_bytes": max_rss_bytes},
        "outputs": {},
    }
    manifest_path = OUT / "run_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    fields = ["dimension", "model", "model_index", "translated_mu", "sample_size", "replicate", "sample_seed", "projection", "projection_dimension", "frame_index", "frame_seed", "centroid_ratio", "analytic_centroid_ratio_population", "centroid_ratio_minus_analytic_population", "covariance_anisotropy", "analytic_covariance_anisotropy_population", "covariance_anisotropy_minus_analytic_population"]
    metrics_path = OUT / "metrics.csv"
    stream, writer = csv_writer(metrics_path, fields)
    completed_sets = 0
    try:
        for dimension in range(args.d_min, args.d_max + 1):
            for model, model_index, mu in MODELS:
                covariance_diagonal = (
                    [float(i + 1) for i in range(dimension)]
                    if model == "anisotropic" else [1.0] * dimension
                )
                mean = [0.0] * dimension
                if mu is not None:
                    mean[0] = mu
                for replicate in range(args.replicates):
                    sample_seed = args.seed + 100000 * dimension + 1000 * model_index + 10 * replicate
                    rng = random.Random(sample_seed)
                    points = [gaussian_point(rng, dimension, model, mu) for _ in range(args.draws)]
                    projections = [("full", dimension, None, None, "")]
                    for k in (2, 3):
                        if dimension < k:
                            continue
                        coordinate = [[1.0 if i == j else 0.0 for i in range(dimension)] for j in range(k)]
                        projections.append((f"coordinate_{k}d", k, coordinate, None, ""))
                        for frame_index in range(args.frames):
                            frame_seed = args.seed + 2000000 + 100000 * dimension + 1000 * model_index + 100 * replicate + 10 * k + frame_index
                            basis = random_frame(dimension, k, frame_seed)
                            projections.append((f"random_{k}d", k, basis, frame_index, frame_seed))
                    for projection, k, basis, frame_index, frame_seed in projections:
                        sample_results = sample_metrics(points, basis, args.prefix, args.draws)
                        analytic_centroid, analytic_anisotropy = projected_population(mean, covariance_diagonal, basis)
                        for sample_size in (args.prefix, args.draws):
                            centroid, anisotropy = sample_results[sample_size]
                            writer.writerow({
                                "dimension": dimension, "model": model, "model_index": model_index,
                                "translated_mu": "" if mu is None else mu,
                                "sample_size": sample_size, "replicate": replicate + 1,
                                "sample_seed": sample_seed, "projection": projection,
                                "projection_dimension": k,
                                "frame_index": "" if frame_index is None else frame_index,
                                "frame_seed": "" if frame_seed == "" else frame_seed,
                                "centroid_ratio": f"{centroid:.12g}",
                                "analytic_centroid_ratio_population": f"{analytic_centroid:.12g}",
                                "centroid_ratio_minus_analytic_population": f"{centroid - analytic_centroid:.12g}",
                                "covariance_anisotropy": f"{anisotropy:.12g}",
                                "analytic_covariance_anisotropy_population": f"{analytic_anisotropy:.12g}",
                                "covariance_anisotropy_minus_analytic_population": f"{anisotropy - analytic_anisotropy:.12g}",
                            })
                    completed_sets += 1
                    if completed_sets % 5 == 0:
                        stream.flush()
                        elapsed, rss = check_limits(start, args.max_seconds, max_rss_bytes)
                        print(f"checkpoint sets={completed_sets} elapsed_s={elapsed:.1f} peak_rss_bytes={rss}", flush=True)
    except (TimeoutError, MemoryError) as error:
        stream.flush()
        stream.close()
        manifest.update({"status": "stopped_resource_limit", "stop_reason": str(error), "completed_sample_sets": completed_sets, "elapsed_seconds": time.perf_counter() - start, "peak_rss_bytes": peak_rss_bytes()})
        manifest["outputs"]["metrics.csv"] = {"sha256": sha256(metrics_path), "bytes": metrics_path.stat().st_size, "complete": False}
        manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        raise
    stream.flush()
    stream.close()
    summary = summarize_rows(metrics_path)
    summary_path = OUT / "summary.csv"
    summary_fields = list(summary[0])
    with summary_path.open("w", newline="", encoding="utf-8") as summary_stream:
        summary_writer = csv.DictWriter(summary_stream, fieldnames=summary_fields)
        summary_writer.writeheader()
        summary_writer.writerows(summary)
    paired_path = OUT / "paired_sample_differences.csv"
    pair_key_columns = ["dimension", "model", "replicate", "sample_seed", "projection", "projection_dimension", "frame_index", "frame_seed"]
    paired_fields = pair_key_columns + ["centroid_ratio_n5000", "centroid_ratio_n10000", "centroid_ratio_delta_10000_minus_5000", "covariance_anisotropy_n5000", "covariance_anisotropy_n10000", "covariance_anisotropy_delta_10000_minus_5000"]
    paired = {}
    with metrics_path.open(newline="", encoding="utf-8") as metrics_stream:
        for row in csv.DictReader(metrics_stream):
            key = tuple(row[column] for column in pair_key_columns)
            paired.setdefault(key, {})[int(row["sample_size"])] = row
    with paired_path.open("w", newline="", encoding="utf-8") as pair_stream:
        pair_writer = csv.DictWriter(pair_stream, fieldnames=paired_fields)
        pair_writer.writeheader()
        for key, values in sorted(paired.items()):
            low, high = values[args.prefix], values[args.draws]
            record = dict(zip(pair_key_columns, key))
            for metric in METRICS:
                low_value, high_value = float(low[metric]), float(high[metric])
                record[f"{metric}_n5000"] = low_value
                record[f"{metric}_n10000"] = high_value
                record[f"{metric}_delta_10000_minus_5000"] = high_value - low_value
            pair_writer.writerow(record)
    elapsed, rss = check_limits(start, args.max_seconds, max_rss_bytes)
    manifest.update({
        "status": "complete",
        "completed_sample_sets": completed_sets,
        "metric_rows": sum(1 for _ in metrics_path.open(encoding="utf-8")) - 1,
        "summary_rows": len(summary),
        "paired_difference_rows": len(paired),
        "elapsed_seconds": elapsed,
        "peak_rss_bytes": rss,
        "analytic_reference": "Population centroid ratio and covariance anisotropy derived from the exact projected Gaussian mean/covariance. Empirical metrics are finite-sample nonlinear statistics; differences include sampling fluctuation and are not compared to a finite-N expectation.",
        "outputs": {
            name: {"sha256": sha256(OUT / name), "bytes": (OUT / name).stat().st_size, "complete": True}
            for name in ("metrics.csv", "summary.csv", "paired_sample_differences.csv")
        },
    })
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"status": manifest["status"], "output": str(OUT.relative_to(ROOT)), "metric_rows": manifest["metric_rows"], "summary_rows": len(summary), "paired_rows": len(paired), "elapsed_seconds": elapsed, "peak_rss_bytes": rss, "manifest_sha256": sha256(manifest_path)}, sort_keys=True))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--d-min", type=int, default=2)
    parser.add_argument("--d-max", type=int, default=16)
    parser.add_argument("--draws", type=int, default=10000)
    parser.add_argument("--prefix", type=int, default=5000)
    parser.add_argument("--replicates", type=int, default=3)
    parser.add_argument("--frames", type=int, default=4)
    parser.add_argument("--seed", type=int, default=20261206)
    parser.add_argument("--max-seconds", type=int, default=1200)
    parser.add_argument("--max-rss-gb", type=float, default=2.0)
    run(parser.parse_args())


if __name__ == "__main__":
    main()

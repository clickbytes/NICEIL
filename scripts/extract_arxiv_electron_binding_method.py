#!/usr/bin/env python3
"""Conservative, no-write extractor for preregistered I085 TeX source review.

Reads a source tarball or a gzip-compressed single TeX source in memory and
prints only section headings, selected display equations, and narrowly
screened aggregate-method sentences. Any TeX
construct that could hide included data or contaminate extraction is fatal.
This is intentionally not a general TeX parser.
"""

from __future__ import annotations

import argparse
import io
import re
import sys
import tarfile
import zlib
from pathlib import PurePosixPath


DEPENDENCY = re.compile(r"\\(?:input|include|subfile|import|subimport|lstinputlisting|verbatiminput)\b", re.IGNORECASE)
DATA_INPUT = re.compile(
    r"\\(?:csvreader|pgfplotstableread|inputminted|includepdf|" 
    r"DTLloaddb|addplot\s+table)\b",
    re.IGNORECASE,
)
ENV_TOKEN = re.compile(r"\\(begin|end)\s*\{\s*([A-Za-z*]+)\s*\}")
STRIP_ENV = {"table", "table*", "tabular", "tabular*", "ruledtabular", "figure", "figure*", "array", "longtable", "longtable*", "sidewaystable", "deluxetable", "thebibliography"}
OPAQUE_ENV = {"verbatim", "verbatim*", "Verbatim", "lstlisting", "minted", "comment"}
ALLOWED_ENV = STRIP_ENV | OPAQUE_ENV | {
    "document", "equation", "equation*", "align", "align*", "gather", "gather*", "multline", "multline*",
    "eqnarray", "eqnarray*",
    "itemize", "enumerate", "description", "center", "flushleft", "flushright", "quote", "quotation",
    "acknowledgments", "acknowledgements",
    "abstract", "minipage", "proof", "theorem", "lemma", "corollary", "definition", "remark", "cases",
    "split", "aligned", "alignedat", "gathered", "matrix", "pmatrix", "bmatrix", "vmatrix", "Vmatrix",
    "smallmatrix", "subequations", "tikzpicture",
}
STRIP_COMMANDS = re.compile(r"\\(?:bibliography|addbibresource|bibliographystyle|usepackage|documentclass|includegraphics)\*?")
SECTION = re.compile(r"\\(part|chapter|section|subsection|subsubsection|paragraph)\*?\s*(?:\[[^]]*\]\s*)?\{([^{}]*)\}")
TARGET_SECTION = "Results for the total electron binding energies"
DISPLAY_ENV = {"equation", "equation*", "eqnarray", "eqnarray*", "align", "align*", "gather", "gather*", "multline", "multline*"}
DISPLAY_TOKEN = re.compile(r"\\\[|\\\]|\\begin\{([^}]+)\}|\\end\{([^}]+)\}")
MATH_MATCH = re.compile(
    r"total.{0,50}(?:electron|electronic).{0,50}(?:binding|energy)|"
    r"(?:electron|electronic).{0,50}(?:binding|bind).{0,50}(?:total|model)|"
    r"E[_^{ ]{0,8}(?:\\mathrm\{e\}|e|\\text\{(?:bind|binding)\})|"
    r"B[_^{ ]{0,8}(?:e|\\mathrm\{e\})",
    re.IGNORECASE | re.DOTALL,
)

# Only candidate prose describing aggregate fit/error, an interval of Z, or
# reference calculations. Sentence output is further rejected if it resembles
# a row, per-element listing, or pointwise result.
FIT_FACT = re.compile(
    r"\b(?:fit|fitting|accuracy|accurate|error|errors|deviation|deviations|"
    r"rms|rmse|mae|mean|average)\b", re.IGNORECASE
)
RANGE_FACT = re.compile(r"\b(?:valid|validity|range|ranging)\b", re.IGNORECASE)
REFERENCE_FACT = re.compile(r"\b(?:reference\s+(?:data|values|calculations?|calculation)|benchmark(?:s)?)\b", re.IGNORECASE)
POINTWISE = re.compile(
    r"\b(?:for\s+(?:the\s+)?(?:element|atom|ion|Z\s*=)|"
    r"Z\s*=\s*\d|\b[A-Z][a-z]?\s*:\s*[+-]?\d|"
    r"\d+(?:\.\d+)?\s*(?:eV|keV|Hartree|Ha)\b)", re.IGNORECASE
)
AGGREGATE_CUES = re.compile(
    r"\b(?:percent|percentage|%|accuracy|accurate|mean|average|rms|rmse|mae|"
    r"range|between|from\s+Z|Z\s*=\s*\d+\s*(?:to|[-–])|"
    r"reference\s+(?:data|values|calculations|calculation)|"
    r"compared\s+with|compared\s+to|benchmark)\b",
    re.IGNORECASE,
)
MATH_COMMANDS = {
    "frac", "dfrac", "tfrac", "sqrt", "mathrm", "mathbf", "bm", "mathit", "mathsf", "operatorname", "langle", "rangle",
    "text", "left", "right", "big", "Big", "bigl", "bigr", "Bigl", "Bigr", "cdot", "times",
    "pm", "mp", "sum", "prod", "int", "log", "ln", "exp", "sin", "cos", "max", "min",
    "overline", "underline", "vec", "hat", "bar", "tilde", "approx", "sim", "propto",
    "le", "leq", "ge", "geq", "neq", "equiv", "to", "rightarrow", "infty", "partial",
    "Delta", "delta", "alpha", "beta", "gamma", "epsilon", "zeta", "eta", "theta", "vartheta", "iota", "kappa",
    "lambda", "mu", "nu", "xi", "pi", "rho", "varrho", "sigma", "tau", "upsilon", "phi", "varphi", "chi", "psi", "omega", "rm",
    "Gamma", "Theta", "Lambda", "Xi", "Pi", "Sigma", "Upsilon", "Phi", "Psi", "Omega",
    "mathrm", "text", "begin", "end", "label", "nonumber", "notag",
}
MATH_COMMAND_TOKEN = re.compile(r"\\([A-Za-z]+\*?)")
MACRO_DEFINITION = re.compile(
    r"\\(?:newcommand|renewcommand|providecommand|DeclareMathOperator)\s*\*?\s*\{\\([A-Za-z]+)\}|"
    r"\\(?:def|gdef|xdef)\s*\\([A-Za-z]+)"
)
INLINE_MATH = re.compile(r"\$([^$]+)\$|\\\((.*?)\\\)")
ATOMIC_CUE = re.compile(r"\b(?:atom|atomic|element|ion|isotope|nuclide|for\s+[A-Z][a-z]?)\b", re.IGNORECASE)


class UnsafeSource(Exception):
    pass


def uncomment(tex: str) -> str:
    # TeX comments begin at an unescaped percent sign.
    return re.sub(r"(?<!\\)%[^\n]*", "", tex)


def clean_heading(value: str) -> str:
    value = re.sub(r"\\(?:texorpdfstring|text|emph|textit|textbf)\s*\{([^{}]*)\}(?:\{[^{}]*\})?", r"\1", value)
    if "\\" in value or "{" in value or "}" in value:
        raise UnsafeSource("unsupported markup in section heading")
    return " ".join(value.split())


def remove_environments(tex: str, filename: str) -> str:
    """Remove prohibited content environments, validating all env nesting."""
    matches = list(ENV_TOKEN.finditer(tex))
    stack: list[tuple[str, int, int]] = []
    spans: list[tuple[int, int]] = []
    for token in matches:
        kind, name = token.group(1).lower(), token.group(2)
        if name not in ALLOWED_ENV:
            raise UnsafeSource(f"unsupported environment {name!r} in {filename}")
        if kind == "begin":
            if name in OPAQUE_ENV:
                raise UnsafeSource(f"opaque environment in {filename}")
            stack.append((name, token.start(), token.end()))
        else:
            if not stack or stack[-1][0] != name:
                raise UnsafeSource(f"malformed or unbalanced environment in {filename}")
            open_name, start, body_start = stack.pop()
            if open_name in STRIP_ENV:
                spans.append((start, token.end()))
    if stack:
        raise UnsafeSource(f"unclosed environment in {filename}")
    merged: list[tuple[int, int]] = []
    for start, end in sorted(spans):
        if merged and start <= merged[-1][1]:
            previous_start, previous_end = merged[-1]
            merged[-1] = (previous_start, max(previous_end, end))
        else:
            merged.append((start, end))
    for start, end in reversed(merged):
        tex = tex[:start] + " " + tex[end:]
    return tex


def strip_safe_commands(tex: str) -> str:
    """Remove harmless preamble/resource commands and their balanced args."""
    out = []
    i = 0
    while True:
        match = STRIP_COMMANDS.search(tex, i)
        if not match:
            out.append(tex[i:])
            break
        out.append(tex[i:match.start()])
        pos = match.end()
        while pos < len(tex) and tex[pos].isspace():
            pos += 1
        # Optional graphics options and package options.
        while pos < len(tex) and tex[pos] == "[":
            pos = balanced_end(tex, pos, "[", "]")
            while pos < len(tex) and tex[pos].isspace():
                pos += 1
        if pos < len(tex) and tex[pos] == "{":
            pos = balanced_end(tex, pos, "{", "}")
        i = pos
    return "".join(out)


def balanced_end(text: str, start: int, left: str, right: str) -> int:
    depth = 0
    for pos in range(start, len(text)):
        if text[pos] == left and (pos == 0 or text[pos - 1] != "\\"):
            depth += 1
        elif text[pos] == right and (pos == 0 or text[pos - 1] != "\\"):
            depth -= 1
            if depth == 0:
                return pos + 1
    raise UnsafeSource("unbalanced command argument")


def display_blocks(tex: str, filename: str) -> list[str]:
    blocks: list[str] = []
    stack: list[tuple[str, int, int]] = []
    for token in DISPLAY_TOKEN.finditer(tex):
        value = token.group(0)
        if value == r"\[":
            if stack:
                raise UnsafeSource(f"nested display math in {filename}")
            stack.append(("bracket", token.start(), token.end()))
        elif value == r"\]":
            if not stack or stack[-1][0] != "bracket":
                raise UnsafeSource(f"unbalanced display math in {filename}")
            _, start, body_start = stack.pop()
            blocks.append(tex[body_start:token.start()])
        elif token.group(1):
            name = token.group(1)
            if name in DISPLAY_ENV:
                if stack:
                    raise UnsafeSource(f"nested display math in {filename}")
                stack.append((name, token.start(), token.end()))
        elif token.group(2) and token.group(2) in DISPLAY_ENV:
            name = token.group(2)
            if not stack or stack[-1][0] != name:
                raise UnsafeSource(f"malformed display environment in {filename}")
            _, start, body_start = stack.pop()
            blocks.append(tex[body_start:token.start()])
    if stack:
        raise UnsafeSource(f"unclosed display math in {filename}")
    return blocks


def redact_inline_math(sentence: str) -> str:
    """Retain only explicitly aggregated numeric math under preregistered cues."""
    matches = list(INLINE_MATH.finditer(sentence))
    if not matches:
        return sentence
    context = INLINE_MATH.sub(" ", sentence)
    for match in matches:
        expression = match.group(1) if match.group(1) is not None else match.group(2)
        numbers = re.findall(r"\d+(?:\.\d+)?", expression)
        has_z = bool(re.search(r"\\?Z\b", expression, re.IGNORECASE))
        has_bounds = bool(re.search(r"(?:<=|>=|<|>|\\leq?|\\geq?|=|[-–])", expression))
        range_context = bool(RANGE_FACT.search(context) or re.search(r"\baccuracy|accurate\b", context, re.I))
        keep_range = has_z and len(numbers) >= 2 and has_bounds and range_context
        aggregate_context = bool(FIT_FACT.search(context) and re.search(r"\b(?:error|deviation|accuracy|accurate|rms|rmse|mae|mean|average)\b", context, re.I))
        keep_aggregate = (
            aggregate_context and not re.search(r"\bZ\b", context)
            and not ATOMIC_CUE.search(context) and bool(numbers)
        )
        if not (keep_range or keep_aggregate):
            sentence = sentence.replace(match.group(0), " ", 1)
    return sentence


def get_tex_members(path: str) -> list[tuple[str, str]]:
    try:
        with open(path, "rb") as source_file:
            payload = source_file.read()
        if payload.startswith(b"\x1f\x8b"):
            inflater = zlib.decompressobj(wbits=16 + zlib.MAX_WBITS)
            decoded = inflater.decompress(payload) + inflater.flush()
            if not inflater.eof or inflater.unused_data or inflater.unconsumed_tail:
                raise UnsafeSource("gzip input is truncated or contains trailing/concatenated data")
            raw_tex = decoded.decode("utf-8", errors="strict")
            marker = re.compile(r"(?:\s|%[^\n]*(?:\n|$))*\\(?:documentclass\b|begin\s*\{document\})")
            if not marker.match(raw_tex):
                raise UnsafeSource("gzip payload is not a single TeX document source")
            return [("<gzip-source.tex>", raw_tex)]

        with tarfile.open(fileobj=io.BytesIO(payload), mode="r:*") as archive:
            found = []
            for member in archive.getmembers():
                if member.isdir():
                    continue
                if not member.isfile():
                    raise UnsafeSource("archive contains a non-regular member")
                name = PurePosixPath(member.name)
                if name.is_absolute() or ".." in name.parts:
                    raise UnsafeSource("unsafe archive member path")
                if name.suffix.lower() == ".tex":
                    stream = archive.extractfile(member)
                    if stream is None:
                        raise UnsafeSource("cannot read TeX member")
                    found.append((member.name, stream.read().decode("utf-8", errors="strict")))
            if not found:
                raise UnsafeSource("archive contains no .tex members")
            if len(found) != 1:
                raise UnsafeSource("multiple .tex members are ambiguous")
            return found
    except (tarfile.TarError, UnicodeError, OSError, zlib.error, EOFError) as exc:
        raise UnsafeSource(f"cannot safely read archive: {exc}") from exc


def extract(members: list[tuple[str, str]]) -> list[str]:
    outputs: list[str] = []
    for filename, raw in members:
        tex = uncomment(raw)
        if DEPENDENCY.search(tex) or DATA_INPUT.search(tex):
            raise UnsafeSource(f"dependency or data-file command in {filename}")
        defined_macros = {
            name for match in MACRO_DEFINITION.finditer(tex) for name in match.groups() if name
        }
        tex = remove_environments(tex, filename)
        tex = strip_safe_commands(tex)

        sections = list(SECTION.finditer(tex))
        for index, match in enumerate(sections):
            heading = clean_heading(match.group(2))
            if heading != TARGET_SECTION:
                continue
            level = {"part": 0, "chapter": 1, "section": 2, "subsection": 3, "subsubsection": 4, "paragraph": 5}[match.group(1)]
            end = len(tex)
            for later in sections[index + 1:]:
                later_level = {"part": 0, "chapter": 1, "section": 2, "subsection": 3, "subsubsection": 4, "paragraph": 5}[later.group(1)]
                if later_level <= level:
                    end = later.start()
                    break
            region = tex[match.start():end]
            outputs.append(f"[section] {TARGET_SECTION}")
            for body in display_blocks(region, filename):
                if MATH_MATCH.search(body):
                    commands = set(MATH_COMMAND_TOKEN.findall(body))
                    unresolved = sorted(commands & defined_macros)
                    if unresolved:
                        raise UnsafeSource(f"selected display uses defined macro(s) ({filename}): {', '.join(unresolved)}")
                    unknown = sorted(commands - MATH_COMMANDS)
                    if unknown:
                        raise UnsafeSource(f"unknown command(s) in selected display math ({filename}): {', '.join(unknown)}")
                    outputs.append("[display-math]\n\\[\n" + body.strip() + "\n\\]")

        # Conservative prose scan: sentences containing explicit aggregate
        # language only. Strip math and commands first; reject any pointwise cue.
        prose = re.sub(r"\\\[[\s\S]*?\\\]|\\begin\{[^}]+\}[\s\S]*?\\end\{[^}]+\}", " ", tex)
        inline_values: dict[str, str] = {}
        def protect_inline(match: re.Match[str]) -> str:
            token = f"INLINEPLACEHOLDER{len(inline_values)}TOKEN"
            inline_values[token] = match.group(0)
            return token
        prose = INLINE_MATH.sub(protect_inline, prose)
        prose = re.sub(r"(?m)^\s*\\[A-Za-z]+(?:\*?)(?:\[[^]]*\])?\s*", " ", prose)
        prose = re.sub(r"\\[A-Za-z]+\*?", " ", prose)
        prose = re.sub(r"[{}]", " ", prose)
        for sentence in re.split(r"(?<=[.!?])\s+", " ".join(prose.split())):
            for token, value in inline_values.items():
                sentence = sentence.replace(token, value)
            sentence = redact_inline_math(sentence)
            allowed_fact = (
                (FIT_FACT.search(sentence) and re.search(r"\b(?:error|deviation|accuracy|accurate|rms|rmse|mae|mean|average)\b", sentence, re.I))
                or (RANGE_FACT.search(sentence) and re.search(r"\bZ\b", sentence))
                or (REFERENCE_FACT.search(sentence) and re.search(r"\b(?:calculation|calculated|compared|used|against|data|values)\b", sentence, re.I))
            )
            if not allowed_fact or not AGGREGATE_CUES.search(sentence):
                continue
            if POINTWISE.search(sentence) or ATOMIC_CUE.search(sentence) or len(re.findall(r"\d+(?:\.\d+)?", sentence)) > 2 or len(sentence) > 500:
                continue
            # Keep only prose that explicitly names the measured aggregate or
            # the reference/range fact; do not emit generic discussion.
            outputs.append(f"[aggregate-method] {sentence}")
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_archive", help="path to source tarball or gzip-compressed TeX source (read only)")
    args = parser.parse_args()
    try:
        lines = extract(get_tex_members(args.source_archive))
    except UnsafeSource as exc:
        print(f"FAIL CLOSED: {exc}", file=sys.stderr)
        return 2
    if not lines:
        print("FAIL CLOSED: no unambiguous eligible facts found", file=sys.stderr)
        return 2
    # Preserve source order while avoiding exact duplicate snippets.
    seen = set()
    for line in lines:
        if line not in seen:
            print(line)
            seen.add(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

// Independent read-only audit of the preregistered AME covariance ZIP member.
// Usage: go run audit_ame_covariance_independent.go covariance.zip
// Exactly the first five physical lines are treated as the header. Output is
// aggregates and hashes only; no source rows are emitted.
package main

import (
	"archive/zip"
	"bufio"
	"crypto/sha256"
	"encoding/binary"
	"encoding/hex"
	"errors"
	"fmt"
	"hash"
	"io"
	"math"
	"os"
	"strconv"
	"strings"
)

const expectedMember = "covariance.mas26"
const expectedUnit = "nano-amu**2"
const expectedArchiveSHA256 = "be0368c4bcd813916e2c1bb586feb9e285507dabe169a55203d252ea2f723f04"

type record struct {
	line int64
	a, b int64
	v    float64
	raw  []byte
}

func fail(err error) {
	fmt.Fprintln(os.Stderr, "audit error:", err)
	os.Exit(1)
}

func writeCanonical(h hash.Hash, r record) {
	var head [40]byte
	binary.BigEndian.PutUint64(head[0:8], uint64(r.line))
	binary.BigEndian.PutUint64(head[8:16], uint64(r.a))
	binary.BigEndian.PutUint64(head[16:24], uint64(r.b))
	binary.BigEndian.PutUint64(head[24:32], math.Float64bits(r.v))
	binary.BigEndian.PutUint64(head[32:40], uint64(len(r.raw)))
	_, _ = h.Write(head[:])
	_, _ = h.Write(r.raw)
}

func content(raw []byte) []byte {
	if len(raw) > 0 && raw[len(raw)-1] == '\n' {
		raw = raw[:len(raw)-1]
	}
	if len(raw) > 0 && raw[len(raw)-1] == '\r' {
		raw = raw[:len(raw)-1]
	}
	return raw
}

func main() {
	if len(os.Args) != 2 {
		fail(errors.New("usage: audit_ame_covariance_independent.go covariance.zip"))
	}
	archivePath := os.Args[1]
	af, err := os.Open(archivePath)
	if err != nil {
		fail(err)
	}
	archiveHash := sha256.New()
	if _, err = io.Copy(archiveHash, af); err != nil {
		fail(err)
	}
	archiveSHA256 := hex.EncodeToString(archiveHash.Sum(nil))
	if archiveSHA256 != expectedArchiveSHA256 {
		fail(fmt.Errorf("archive SHA-256 does not match preregistered pin: %s", archiveSHA256))
	}
	if _, err = af.Seek(0, io.SeekStart); err != nil {
		fail(err)
	}
	info, err := af.Stat()
	if err != nil {
		fail(err)
	}
	zr, err := zip.NewReader(af, info.Size())
	if err != nil {
		fail(err)
	}
	var member *zip.File
	for _, f := range zr.File {
		if f.Name == expectedMember {
			if member != nil {
				fail(errors.New("duplicate expected ZIP member"))
			}
			member = f
		}
	}
	if member == nil {
		fail(fmt.Errorf("expected member %q not found", expectedMember))
	}
	if len(zr.File) != 1 {
		fail(fmt.Errorf("expected exactly one ZIP member; found %d", len(zr.File)))
	}
	rc, err := member.Open()
	if err != nil {
		fail(err)
	}
	r := bufio.NewReader(rc)
	var header [5][]byte
	for i := 0; i < len(header); i++ {
		line, readErr := r.ReadBytes('\n')
		if readErr != nil && readErr != io.EOF {
			fail(readErr)
		}
		if len(line) == 0 {
			fail(fmt.Errorf("header ended before physical line %d", i+1))
		}
		header[i] = append([]byte(nil), content(line)...)
	}
	if !strings.Contains(string(header[0]), expectedUnit) {
		fail(fmt.Errorf("header unit is not the expected %s", expectedUnit))
	}
	cols := strings.Fields(string(header[4]))
	if len(cols) != 5 || cols[0] != "nuclide" || cols[1] != "1" || cols[2] != "nuclide" || cols[3] != "2" || cols[4] != "Covariance" {
		fail(errors.New("physical header line 5 does not define nuclide 1, nuclide 2, Covariance"))
	}

	canonical := sha256.New()
	pairs := make(map[[2]int64]struct{})
	var parsed, diagonal, lower, upper, duplicatePairs int64
	lineNo := int64(5)
	for {
		line, readErr := r.ReadBytes('\n')
		if readErr != nil && readErr != io.EOF {
			fail(readErr)
		}
		if len(line) == 0 {
			break
		}
		lineNo++
		if len(strings.TrimSpace(string(content(line)))) != 0 {
			fields := strings.Fields(string(content(line)))
			if len(fields) != 3 {
				fail(fmt.Errorf("malformed nonblank data row at physical line %d", lineNo))
			}
			a, e1 := strconv.ParseInt(fields[0], 10, 64)
			b, e2 := strconv.ParseInt(fields[1], 10, 64)
			v, e3 := strconv.ParseFloat(fields[2], 64)
			if e1 != nil || e2 != nil || e3 != nil {
				fail(fmt.Errorf("malformed nonblank data row at physical line %d", lineNo))
			}
			if math.IsNaN(v) || math.IsInf(v, 0) {
				fail(fmt.Errorf("non-finite covariance at physical line %d", lineNo))
			}
			writeCanonical(canonical, record{line: lineNo, a: a, b: b, v: v, raw: content(line)})
			parsed++
			key := [2]int64{a, b}
			if _, ok := pairs[key]; ok {
				duplicatePairs++
			} else {
				pairs[key] = struct{}{}
			}
			if a == b {
				diagonal++
			} else if a > b {
				lower++
			} else {
				upper++
			}
		}
		if readErr == io.EOF {
			break
		}
	}
	if err := rc.Close(); err != nil {
		fail(fmt.Errorf("member read/CRC check failed: %w", err))
	}
	if parsed == 0 {
		fail(errors.New("no covariance rows parsed"))
	}
	// Canonical order is physical source-line order, already preserved above.
	fmt.Printf("archive_sha256=%s\n", archiveSHA256)
	fmt.Printf("expected_member=%s\nunit=%s\nmember_crc32=%08x\n", expectedMember, expectedUnit, member.CRC32)
	fmt.Printf("header_physical_lines=%d\nparsed_rows=%d\nunique_pairs=%d\nduplicate_pair_rows=%d\n", len(header), parsed, len(pairs), duplicatePairs)
	fmt.Printf("diagonal_rows=%d\nlower_triangle_rows=%d\nupper_triangle_rows=%d\n", diagonal, lower, upper)
	fmt.Printf("canonical_sha256=%s\n", hex.EncodeToString(canonical.Sum(nil)))
	if duplicatePairs > 0 {
		fail(fmt.Errorf("duplicate pair rows found: %d", duplicatePairs))
	}
}

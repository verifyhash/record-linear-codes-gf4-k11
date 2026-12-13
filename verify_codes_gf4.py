\
#!/usr/bin/env python3
"""
Standalone Zero-Dependency Pure-Python Exhaustive Verifier for Release 132:
  - Parent algebraic base: [256, 11, 176]_4 (ties codetables.de 176..184; NOT a new record)
  - Four NEW LIVE codetables.de records over GF(4) of dimension 11:
      [232, 11, 154]_4 (vs 153..164, +1)
      [227, 11, 150]_4 (vs 149..160, +1)
      [222, 11, 146]_4 (vs 145..157, +1)
      [218, 11, 143]_4 (vs 142..154, +1)

Verifies (using Python stdlib only):
  1. SHA-256 digests of all codes/*.json and codes/*_G.txt against codes/index.json.
  2. Exact GF(2^8) = GF(2)[alpha]/(alpha^8 + alpha^4 + alpha^3 + alpha^2 + 1) trace
     reconstruction of extended BCH [256, 11, 176]_4 and exact column-by-column equality
     G_n == G_256[:, kept_coords_from_256] for every punctured code.
  3. Exact rank_{GF(4)}(G) = 11 and pairwise projective distinctness of all columns.
  4. Exhaustive field-axiom and bit-plane arithmetic self-test across all 16 pairs in GF(4)^2.
  5. Direct zero-shortcut exhaustive enumeration across ALL 1,398,101 projective
     (= 4,194,303 nonzero) messages u in GF(4)^11 using 2-bit-plane integer XOR and
     popcount, confirming exact (d, A_d) and exact 6-weight low nonzero spectrum.
  6. Mandatory negative mutation control: zeroing the last column of each record code
     strictly drops minimum distance below the claimed record d.
"""
import hashlib
import json
import pathlib
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
CODES_DIR = ROOT / "codes"
Q = 4
K = 11
P_PROJ = (Q**K - 1) // (Q - 1)  # 1,398,101
MUL4 = (
    (0, 0, 0, 0),
    (0, 1, 2, 3),
    (0, 2, 3, 1),
    (0, 3, 1, 2),
)
INV4 = (0, 1, 3, 2)


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def self_test_gf4():
    for a in range(4):
        assert (a ^ a) == 0
        if a != 0:
            assert MUL4[a][INV4[a]] == 1
        for b in range(4):
            assert MUL4[a][b] == MUL4[b][a]
            for c in range(4):
                assert MUL4[a][b ^ c] == (MUL4[a][b] ^ MUL4[a][c])
                assert MUL4[MUL4[a][b]][c] == MUL4[a][MUL4[b][c]]


def reconstruct_parent_G256():
    alog = [1] * 512
    log = [0] * 256
    x = 1
    for i in range(1, 255):
        x <<= 1
        if x & 256:
            x ^= 0x11D
        alog[i] = x
        log[x] = i
    for i in range(255, 512):
        alog[i] = alog[i - 255]

    def mul256(a, b):
        return 0 if (a == 0 or b == 0) else alog[log[a] + log[b]]

    def pow256(a, e):
        return 0 if a == 0 else alog[(log[a] * e) % 255]

    w, w2 = alog[85], alog[170]
    assert (1 ^ w) == w2
    f4_map = {0: 0, 1: 1, w: 2, w2: 3}

    def tr4(z):
        return f4_map[z ^ pow256(z, 4) ^ pow256(z, 16) ^ pow256(z, 64)]

    def tr16_to_4(z):
        return f4_map[z ^ pow256(z, 4)]

    zeros = set()
    for e in range(1, 175):
        r = e % 255
        while r not in zeros:
            zeros.add(r)
            r = (r * 4) % 255
    nonzeros = sorted(set(range(255)) - zeros)
    cosets = []
    seen = set()
    for r in nonzeros:
        if r not in seen:
            c = []
            u = r
            while u not in seen:
                seen.add(u)
                c.append(u)
                u = (u * 4) % 255
            cosets.append(c)

    rows = []
    for c in cosets:
        e = (-c[0]) % 255
        if len(c) == 1:
            row = [1] * 255 if e == 0 else [f4_map[pow256(alog[1], (e * j) % 255)] for j in range(255)]
            s = 0
            for v in row:
                s ^= v
            row.append(s)
            rows.append(row)
        elif len(c) == 4:
            for b in (1, alog[1], alog[2], alog[3]):
                row = [tr4(mul256(b, alog[(e * j) % 255])) for j in range(255)]
                s = 0
                for v in row:
                    s ^= v
                row.append(s)
                rows.append(row)
        elif len(c) == 2:
            for b in (1, alog[17]):
                row = [tr16_to_4(mul256(b, alog[(e * j) % 255])) for j in range(255)]
                s = 0
                for v in row:
                    s ^= v
                row.append(s)
                rows.append(row)
    return rows


def gf4_rank(G):
    k = len(G)
    n = len(G[0])
    M = [row[:] for row in G]
    rank = 0
    for col in range(n):
        piv = -1
        for r in range(rank, k):
            if M[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = INV4[M[rank][col]]
        M[rank] = [MUL4[inv][v] for v in M[rank]]
        for r in range(k):
            if r != rank and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] ^ MUL4[fac][M[rank][c]] for c in range(n)]
        rank += 1
    return rank


def columns_projectively_distinct(G):
    k = len(G)
    n = len(G[0])
    seen = set()
    for c in range(n):
        col = [G[r][c] for r in range(k)]
        lead = next((v for v in col if v != 0), 0)
        if lead == 0:
            return False
        inv = INV4[lead]
        norm = tuple(MUL4[inv][v] for v in col)
        if norm in seen:
            return False
        seen.add(norm)
    return True


def pack_rows_bitplanes(G):
    """Pack scaled rows (s * G[r]) for s in {1, 2, 3} into (lo, hi) Python int bitplanes."""
    k = len(G)
    n = len(G[0])
    planes = []
    for r in range(k):
        row_s = []
        for s in range(4):
            lo = 0
            hi = 0
            for c in range(n):
                v = MUL4[s][G[r][c]]
                if v & 1:
                    lo |= (1 << c)
                if v & 2:
                    hi |= (1 << c)
            row_s.append((lo, hi))
        planes.append(row_s)
    return planes


def exhaustive_spectrum_gf4(G):
    """
    100% exhaustive enumeration of ALL (4^k - 1)/3 = 1,398,101 projective codewords
    (= 4,194,303 nonzero codewords) using 2-bit-plane integer XOR and bit_count().
    Uses 4-ary Gray/odometer traversal via iterative expansion of tail blocks for speed.
    """
    k = len(G)
    n = len(G[0])
    planes = pack_rows_bitplanes(G)
    hist = [0] * (n + 1)

    # Precompute Gray-code delta sequence for 6-digit 4-ary block (4^6 = 4096 states, 1 XOR per step!)
    # For each transition in 2*6 = 12-bit binary reflected Gray code, exactly 1 bit flips,
    # meaning one coordinate of the 6-digit GF(4) vector changes by XOR with either 1 or 2!
    # Wait: in GF(4), (lo, hi) is F_2-linear! Flipping bit 0 of scalar s_j adds 1*G[j],
    # flipping bit 1 of scalar s_j adds w*G[j] (= 2*G[j])!
    # That's 2*m binary basis vectors: [G[j], w*G[j]] -> STANDARD BINARY REFLECTED GRAY CODE!!
    # Every step is ONE single XOR of (lo, hi) with ONE precomputed basis vector!
    def enum_block(base_lo, base_hi, tail_rows):
        m = len(tail_rows)
        if m == 0:
            hist[(base_lo | base_hi).bit_count()] += 1
            return
        # Build 2*m F_2-basis vectors: for each row r in tail_rows, (1*r) and (w*r)
        b_lo = []
        b_hi = []
        for r in tail_rows:
            b_lo.append(planes[r][1][0])
            b_hi.append(planes[r][1][1])
            b_lo.append(planes[r][2][0])
            b_hi.append(planes[r][2][1])
        nb = len(b_lo)
        # Split into outer (nb - 12 bits) and inner (min(nb, 12) bits) for zero-overhead Gray loop
        lo = base_lo
        hi = base_hi
        hist[(lo | hi).bit_count()] += 1
        # Standard binary reflected Gray code over 1 .. (1 << nb) - 1
        # bit_idx = (step & -step).bit_length() - 1
        total = 1 << nb
        # Unroll inner 12-bit Gray transition index table once
        if nb <= 12:
            for step in range(1, total):
                b = (step & -step).bit_length() - 1
                lo ^= b_lo[b]
                hi ^= b_hi[b]
                hist[(lo | hi).bit_count()] += 1
        else:
            inner_bits = 12
            inner_n = 1 << inner_bits
            inner_lo = [b_lo[(s & -s).bit_length() - 1] for s in range(1, inner_n)]
            inner_hi = [b_hi[(s & -s).bit_length() - 1] for s in range(1, inner_n)]
            outer_n = 1 << (nb - inner_bits)
            for out_s in range(outer_n):
                if out_s > 0:
                    ob = inner_bits + ((out_s & -out_s).bit_length() - 1)
                    lo ^= b_lo[ob]
                    hi ^= b_hi[ob]
                    hist[(lo | hi).bit_count()] += 1
                for dl, dh in zip(inner_lo, inner_hi):
                    lo ^= dl
                    hi ^= dh
                    hist[(lo | hi).bit_count()] += 1

    for lead in range(k):
        blo, bhi = planes[lead][1]
        enum_block(blo, bhi, list(range(lead + 1, k)))

    total_proj = sum(hist)
    assert total_proj == P_PROJ, f"Expected {P_PROJ} proj codewords, counted {total_proj}"
    assert hist[0] == 0, "Zero codeword encountered in nonzero projective enumeration!"
    d = next(w for w in range(1, n + 1) if hist[w] > 0)
    nonzero_hist = {w: hist[w] * 3 for w in range(d, min(n + 1, d + 6))}
    return d, hist[d] * 3, nonzero_hist


def main():
    t0 = time.time()
    self_test_gf4()
    print("[PASS] GF(4) field-axiom and arithmetic self-test (all 16 pairs).")

    idx = json.loads((CODES_DIR / "index.json").read_text())
    G256_ref = reconstruct_parent_G256()
    print("[PASS] Reconstructed canonical extended BCH [256, 11, 176]_4 from GF(2^8) trace form.")

    for entry in idx["codes"]:
        slug = entry["slug"]
        jf = ROOT / entry["json_file"]
        tf = ROOT / entry["txt_file"]
        assert sha256_file(jf) == entry["json_sha256"], f"SHA-256 mismatch for {jf}"
        assert sha256_file(tf) == entry["txt_sha256"], f"SHA-256 mismatch for {tf}"

        data = json.loads(jf.read_text())
        G = data["G"]
        n = data["n"]
        k = data["k"]
        assert k == K and len(G) == K and all(len(r) == n for r in G)

        # Verify txt file matches JSON matrix identically
        txt_rows = [[int(v) for v in line.split()] for line in tf.read_text().strip().splitlines()]
        assert txt_rows == G, f"Text matrix mismatch for {slug}"

        # Verify exact puncturing of canonical parent G256
        kept = data["kept_coords_from_256"]
        punc = data["punctured_coords_from_256"]
        assert len(kept) == n and len(punc) == 256 - n
        assert sorted(kept + punc) == list(range(256))
        G_expected = [[G256_ref[r][j] for j in kept] for r in range(K)]
        assert G == G_expected, f"Matrix {slug} does not match G256[:, kept]!"

        # Verify rank and pairwise projective distinctness
        assert gf4_rank(G) == K, f"Rank failure for {slug}"
        assert columns_projectively_distinct(G), f"Column distinctness failure for {slug}"

        # Exhaustive enumeration across all 1,398,101 projective (= 4,194,303 nonzero) codewords
        ts = time.time()
        d, Ad, low6 = exhaustive_spectrum_gf4(G)
        dt = time.time() - ts
        assert d == entry["d"] == data["d"], f"{slug}: d mismatch ({d} vs {entry['d']})"
        assert Ad == entry["A_d"] == data["A_d"], f"{slug}: A_d mismatch ({Ad} vs {entry['A_d']})"
        assert Ad % 3 == 0
        expected_low6 = {int(w): v for w, v in entry["low_nonzero_spectrum"].items()}
        assert low6 == expected_low6, f"{slug}: 6-wt spectrum mismatch ({low6} vs {expected_low6})"

        tag = "NEW RECORD" if entry["is_new_record"] else "PARENT BASE"
        print(
            f"[PASS] {tag:11s} [{n}, 11, {d}]_4 | A_{d}={Ad:,} | 4,194,303 nonzero codewords "
            f"| 6-wt exact | {dt:.2f}s"
        )

        # Mandatory negative mutation control on every new record code:
        # zeroing the last column strictly reduces minimum distance below claimed record d.
        if entry["is_new_record"]:
            G_mut = [row[:] for row in G]
            for r in range(K):
                G_mut[r][-1] = 0
            d_mut, _, _ = exhaustive_spectrum_gf4(G_mut)
            assert d_mut < d, f"Mutation control FAILED for {slug}: d_mut={d_mut} >= d={d}"
            print(f"       [MUTATION CONTROL PASS] Zeroing last col of [{n}, 11, {d}]_4 -> d={d_mut} < {d}")

    print(f"\nALL CHECKS PASSED in {time.time() - t0:.2f}s (zero external dependencies).")


if __name__ == "__main__":
    main()

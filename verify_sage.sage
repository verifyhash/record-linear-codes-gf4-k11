\
# Standalone SageMath verification script for Release 132 (GF(4) [n, 11, d]_4 codes)
# Symbol encoding: 0 -> 0, 1 -> 1, 2 -> w, 3 -> w^2 = w + 1 in GF(4)
# Run: sage verify_sage.sage
import json

F.<w> = GF(4)
sym = [F(0), F(1), w, w**2]

for slug, exp_n, exp_d in [
    ("gf4_n256_k11_d176_parent", 256, 176),
    ("gf4_n232_k11_d154", 232, 154),
    ("gf4_n227_k11_d150", 227, 150),
    ("gf4_n222_k11_d146", 222, 146),
    ("gf4_n218_k11_d143", 218, 143),
]:
    data = json.load(open(f"codes/{slug}.json"))
    G = matrix(F, [[sym[v] for v in row] for row in data["G"]])
    C = LinearCode(G)
    assert C.length() == exp_n and C.dimension() == 11
    d = C.minimum_distance()
    assert d == exp_d, f"{slug}: expected d={exp_d}, got {d}"
    print(f"[SAGE PASS] [{exp_n}, 11, {d}]_4 verified!")

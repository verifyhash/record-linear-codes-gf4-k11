# Four New Record Quaternary Linear Codes over GF(4) of Dimension 11: `[232, 11, 154]_4`, `[227, 11, 150]_4`, `[222, 11, 146]_4`, and `[218, 11, 143]_4`

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25140998.svg)](https://doi.org/10.5281/zenodo.25140998)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Explicit $11 \times n$ generator matrices, compact algebraic trace-code specifications, and standalone exhaustive verifiers for **four new quaternary linear error-correcting codes** over $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2 + \omega + 1)$ of dimension $k = 11$—**`[232, 11, 154]_4`**, **`[227, 11, 150]_4`**, **`[222, 11, 146]_4`**, and **`[218, 11, 143]_4`**—each strictly improving an 18-year-old lower bound in **Markus Grassl's `codetables.de`** (prior entries last modified `2008-05-17`, checked live `2026-12-13`) by **`+1`**.

All four record codes are defined by **pure coordinate puncturing** of the canonical extended narrow-sense quaternary BCH parent code **`[256, 11, 176]_4`** (the overall parity-check extension of cyclic $\mathrm{BCH}(255, 11, 175)_4$; included for full reproducibility and **not** claimed as a new record). Because `[256, 11, 176]_4` is 4-divisible with zero codewords of weight $184$ ($A_{176} = 100,368$, $A_{180} = 443,904$, $A_{184} = 0$, $A_{188} = 990,720$), the minimum distance of each punctured code is governed cleanly by the zero-incidence multiplicities of the low-weight codewords on the explicit punctured index set $P \subset \{0, \dots, 255\}$. Moreover, since `[256, 11, 176]_4` is affine-invariant ($\mathrm{AGL}(1, 256) \le \mathrm{Aut}(C_{256})$), every coordinate position is equivalent under the automorphism group.

Every claimed minimum Hamming distance $d$ and exact nonzero minimum-weight multiplicity $A_d$ (divisible by $q - 1 = 3$) is **100% exhaustively verified** directly on the explicit $11 \times n$ generator matrix across **all** $4^{11} - 1 = 4,194,303$ nonzero codewords ($1,398,101$ projective codewords). None of these four codes is claimed to be globally optimal; every verified distance remains strictly below the corresponding `codetables.de` upper bound.

## 1. Four New Live `codetables.de` Record Quaternary Linear Codes (Checked `2026-12-13`)

| Field | Parameters $[n, k]_q$ | `codetables.de` (`lo..hi`, 2026-12-13) | Prior `codetables.de` Construction | **Our Verified $d$** | Improvement | Exact Nonzero $A_d$ | Codewords Verified | Artifact |
| :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| $\mathbb{F}_4$ | **`[232, 11]_4`** | `153..164` | ExtendCode of punctured extended BCH `[231, 11, 153]_4` (`2008-05-17`) | **`154`** | **`+1`** | `534` | `4,194,303` (all) | [`codes/gf4_n232_k11_d154.json`](codes/gf4_n232_k11_d154.json) |
| $\mathbb{F}_4$ | **`[227, 11]_4`** | `149..160` | ExtendCode of punctured extended BCH `[226, 11, 149]_4` (`2008-05-17`) | **`150`** | **`+1`** | `507` | `4,194,303` (all) | [`codes/gf4_n227_k11_d150.json`](codes/gf4_n227_k11_d150.json) |
| $\mathbb{F}_4$ | **`[222, 11]_4`** | `145..157` | ExtendCode of punctured extended BCH `[221, 11, 145]_4` (`2008-05-17`) | **`146`** | **`+1`** | `387` | `4,194,303` (all) | [`codes/gf4_n222_k11_d146.json`](codes/gf4_n222_k11_d146.json) |
| $\mathbb{F}_4$ | **`[218, 11]_4`** | `142..154` | 3-coord puncturing of `[221, 11, 145]_4` from extended BCH `[256, 11, 176]_4` (`2008-05-17`) | **`143`** | **`+1`** | `405` | `4,194,303` (all) | [`codes/gf4_n218_k11_d143.json`](codes/gf4_n218_k11_d143.json) |

### Exact 6-Weight Low Nonzero Spectra
- **`[232, 11, 154]_4`** (`24` punctured coordinates from $C_{256}$): $A_{154} = 534$, $A_{155} = 2,112$, $A_{156} = 5,361$, $A_{157} = 10,656$, $A_{158} = 18,441$, $A_{159} = 30,444$.
- **`[227, 11, 150]_4`** (`29` punctured coordinates from $C_{256}$): $A_{150} = 507$, $A_{151} = 1,647$, $A_{152} = 3,921$, $A_{153} = 8,874$, $A_{154} = 15,093$, $A_{155} = 25,638$.
- **`[222, 11, 146]_4`** (`34` punctured coordinates from $C_{256}$): $A_{146} = 387$, $A_{147} = 1,353$, $A_{148} = 3,135$, $A_{149} = 6,528$, $A_{150} = 12,300$, $A_{151} = 21,717$.
- **`[218, 11, 143]_4`** (`38` punctured coordinates from $C_{256}$): $A_{143} = 405$, $A_{144} = 1,308$, $A_{145} = 3,111$, $A_{146} = 6,585$, $A_{147} = 11,604$, $A_{148} = 20,331$.

All four codes have full $\mathbb{F}_4$-rank $k = 11$, nonzero weight multiplicities divisible by $q - 1 = 3$, and pairwise projectively distinct columns (dual minimum distance $d(C^\perp) \ge 3$).

### Exact Propagation Audit (No Unclaimed Derived Beats)
- **`[232, 11, 154]_4`:** best 1-coord puncture gives `[231, 11, 153]_4` (ties `codetables.de` `153..163`); 1-coord zero/parity extension gives `[233, 11, 154]_4` (ties `codetables.de` `154..165`); best 1-coord shortening gives `[231, 10, 154]_4` (below `codetables.de` `155..165`).
- **`[227, 11, 150]_4`:** best 1-coord puncture gives `[226, 11, 149]_4` (ties `codetables.de` `149..160`); 1-coord zero/parity extension gives `[228, 11, 150]_4` (ties `codetables.de` `150..161`); best 1-coord shortening gives `[226, 10, 150]_4` (below `codetables.de` `151..162`).
- **`[222, 11, 146]_4`:** best 1-coord puncture gives `[221, 11, 145]_4` (ties `codetables.de` `145..156`); 1-coord zero/parity extension gives `[223, 11, 146]_4` (ties `codetables.de` `146..157`); best 1-coord shortening gives `[221, 10, 146]_4` (below `codetables.de` `147..158`).
- **`[218, 11, 143]_4`:** best 1-coord puncture gives `[217, 11, 142]_4` (ties `codetables.de` `142..153`); 1-coord zero/parity extension gives `[219, 11, 143]_4` (ties `codetables.de` `143..154`); best 1-coord shortening gives `[217, 10, 143]_4` (below `codetables.de` `144..155`).

Hence these **four** parameter sets (`[232, 11, 154]_4`, `[227, 11, 150]_4`, `[222, 11, 146]_4`, `[218, 11, 143]_4`) are the exact four new `codetables.de` records yielded by this release.

## 2. Parent Algebraic Code (Not a New Record — Included for Reproducibility)

| Field | Parameters $[n, k]_q$ | `codetables.de` (`lo..hi`, 2026-12-13) | Prior `codetables.de` Construction | **Verified $d$** | Exact Nonzero $A_d$ | Structural Properties | Artifact |
| :---: | :---: | :---: | :--- | :---: | :---: | :--- | :--- |
| $\mathbb{F}_4$ | **`[256, 11]_4`** | `176..184` | ExtendCode of narrow-sense BCH `[255, 11, 175]_4` (`2002-03-12`) | **`176`** *(tie)* | `100,368` | 4-divisible affine-invariant extended BCH over $\mathbb{F}_{4^4}$; $A_{176} = 100,368$, $A_{180} = 443,904$, $A_{184} = 0$; all 256 columns projectively distinct | [`codes/gf4_n256_k11_d176_parent.json`](codes/gf4_n256_k11_d176_parent.json) |

## 3. Exact Algebraic Construction (Self-Contained Trace Form)

1. **Field Conventions:** Represent $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ (with $\omega^2 + \omega + 1 = 0$) by integers `0 -> 0`, `1 -> 1`, `2 -> w`, `3 -> w^2` (addition is bitwise XOR; multiplication satisfies $2 \cdot 2 = 3$, $2 \cdot 3 = 1$, $3 \cdot 3 = 2$). Construct the extension field $\mathbb{F}_{4^4} = \mathbb{F}_{2^8} = \mathbb{F}_2[\alpha]/(f(\alpha))$ with primitive polynomial
   $$f(x) = x^8 + x^4 + x^3 + x^2 + 1 \in \mathbb{F}_2[x] \quad (\text{hex } \texttt{0x11d}),$$
   identifying $\omega = \alpha^{85}$ and $\omega^2 = \alpha^{170}$ (so $1 + \omega = \omega^2$).

2. **Extended Narrow-Sense BCH Parent $C_{256} = [256, 11, 176]_4$:** For the cyclic narrow-sense BCH code $\mathrm{BCH}(255, 11, 175)_4$ with defining set $\bigcup_{e=1}^{174} C_e$ under multiplication by $4 \pmod{255}$, the complementary non-zero 4-cyclotomic cosets have total cardinality $1 + 4 + 2 + 4 = 11$:
   - $C_0 = \{0\}$ (exponent $e = 0$): constant row $(1, 1, \dots, 1)$ over $j = 0, \dots, 254$;
   - $C_{175} = \{175, 190, 250, 235\}$ (exponent $e = -175 \equiv 80 \pmod{255}$): four rows $\mathrm{Tr}_{\mathbb{F}_{256}/\mathbb{F}_4}(\alpha^t \cdot \alpha^{80 j})$ for $t \in \{0, 1, 2, 3\}$;
   - $C_{187} = \{187, 238\}$ (exponent $e = -187 \equiv 68 \pmod{255}$): two rows $\mathrm{Tr}_{\mathbb{F}_{16}/\mathbb{F}_4}(\alpha^{17 t} \cdot \alpha^{68 j})$ for $t \in \{0, 1\}$;
   - $C_{191} = \{191, 254, 251, 239\}$ (exponent $e = -191 \equiv 64 \pmod{255}$): four rows $\mathrm{Tr}_{\mathbb{F}_{256}/\mathbb{F}_4}(\alpha^t \cdot \alpha^{64 j})$ for $t \in \{0, 1, 2, 3\}$.

   Appending the overall $\mathbb{F}_4$ parity-check coordinate $c_{255} = \sum_{j=0}^{254} c_j$ (column index `255`) produces the canonical $11 \times 256$ generator matrix $G_{256}$ of `[256, 11, 176]_4`.

3. **Explicit Punctured Coordinate Sets $P \subset \{0, \dots, 255\}$:** Each record code is obtained by deleting the columns indexed by $P$ from $G_{256}$:
- **`[232, 11, 154]_4`** ($|P| = 24$): `P = [9, 11, 24, 26, 28, 46, 54, 82, 92, 98, 104, 117, 122, 128, 132, 150, 163, 165, 174, 188, 200, 225, 241, 253]`
- **`[227, 11, 150]_4`** ($|P| = 29$): `P = [0, 3, 5, 21, 37, 39, 47, 55, 61, 77, 87, 91, 112, 120, 128, 156, 171, 175, 183, 185, 186, 198, 200, 214, 233, 236, 241, 247, 248]`
- **`[222, 11, 146]_4`** ($|P| = 34$): `P = [0, 6, 25, 29, 38, 45, 47, 58, 59, 62, 63, 66, 68, 74, 75, 84, 94, 100, 101, 111, 126, 128, 130, 134, 143, 150, 154, 175, 187, 191, 205, 211, 231, 250]`
- **`[218, 11, 143]_4`** ($|P| = 38$): `P = [0, 1, 13, 18, 22, 24, 26, 34, 43, 56, 58, 73, 80, 86, 87, 92, 103, 124, 126, 133, 136, 144, 148, 165, 173, 174, 175, 182, 197, 200, 204, 208, 214, 226, 234, 239, 240, 245]`

## 4. Independent Verification

Verify integrity and all five codes exhaustively across all `4,194,303` nonzero codewords (including field-axiom self-tests, trace reconstruction from $\mathbb{F}_{2^8}$, exact 6-weight spectra, and negative mutation controls):

```bash
# 1. Verify file checksums
sha256sum -c SHA256SUMS

# 2. Zero-dependency pure-Python exhaustive verifier (~3-5s total)
python3 verify_codes_gf4.py

# 3. Standalone C++20 exhaustive verifier (< 0.2s total)
g++ -O3 -std=c++20 verify_codes_gf4.cpp -o verify_codes_gf4 && ./verify_codes_gf4

# 4. Optional CAS cross-checks (Magma / SageMath)
magma verify_magma.m
sage verify_sage.sage
```

## 5. References

1. M. Grassl, *Bounds on the minimum distance of linear codes and quantum codes*, Online database at [https://www.codetables.de](https://www.codetables.de) (quaternary tables `[n, 11]_4` checked live `2026-12-13`).
2. F. J. MacWilliams and N. J. A. Sloane, *The Theory of Error-Correcting Codes*, North-Holland, 1977.
3. W. C. Huffman and V. Pless, *Fundamentals of Error-Correcting Codes*, Cambridge University Press, 2003.

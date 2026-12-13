\
// Standalone Zero-Dependency C++20 Exhaustive Verifier for Release 132:
// Four New Record Quaternary Linear Codes over GF(4) of Dimension 11
// Compile: g++ -O3 -std=c++20 verify_codes_gf4.cpp -o verify_codes_gf4
// Run:     ./verify_codes_gf4
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

static const uint8_t MUL4[4][4] = {{0,0,0,0},{0,1,2,3},{0,2,3,1},{0,3,1,2}};

struct Spec {
    std::string path;
    int n;
    int exp_d;
    uint64_t exp_Ad;
    bool is_record;
};

static std::pair<int, uint64_t> exhaustive_gf4(const std::vector<std::vector<uint8_t>>& G) {
    const int k = (int)G.size();
    const int n = (int)G[0].size();
    // Pack each scaled row into 4 x uint64_t bitplanes (lo[4], hi[4])
    struct BP { uint64_t lo[4]; uint64_t hi[4]; };
    BP rows[11][4] = {};
    for (int r = 0; r < k; ++r) {
        for (int s = 0; s < 4; ++s) {
            for (int c = 0; c < n; ++c) {
                uint8_t v = MUL4[s][G[r][c]];
                if (v & 1) rows[r][s].lo[c >> 6] |= (1ULL << (c & 63));
                if (v & 2) rows[r][s].hi[c >> 6] |= (1ULL << (c & 63));
            }
        }
    }
    std::vector<uint64_t> hist(n + 1, 0);
    for (int lead = 0; lead < k; ++lead) {
        int m = k - 1 - lead;
        uint64_t lo[4], hi[4];
        for (int w = 0; w < 4; ++w) { lo[w] = rows[lead][1].lo[w]; hi[w] = rows[lead][1].hi[w]; }
        int nb = 2 * m;
        BP basis[20];
        for (int j = 0; j < m; ++j) {
            basis[2 * j]     = rows[lead + 1 + j][1];
            basis[2 * j + 1] = rows[lead + 1 + j][2];
        }
        auto count_w = [&]() {
            int wt = __builtin_popcountll(lo[0] | hi[0])
                   + __builtin_popcountll(lo[1] | hi[1])
                   + __builtin_popcountll(lo[2] | hi[2])
                   + __builtin_popcountll(lo[3] | hi[3]);
            hist[wt]++;
        };
        count_w();
        uint32_t total = 1U << nb;
        for (uint32_t step = 1; step < total; ++step) {
            int b = __builtin_ctz(step);
            for (int w = 0; w < 4; ++w) {
                lo[w] ^= basis[b].lo[w];
                hi[w] ^= basis[b].hi[w];
            }
            count_w();
        }
    }
    uint64_t tot = 0;
    int d = -1;
    for (int w = 1; w <= n; ++w) {
        tot += hist[w];
        if (d == -1 && hist[w] > 0) d = w;
    }
    assert(hist[0] == 0);
    assert(tot == 1398101ULL);
    return {d, hist[d] * 3ULL};
}

int main() {
    auto t0 = std::chrono::steady_clock::now();
    std::vector<Spec> specs = {
        {"codes/gf4_n256_k11_d176_parent_G.txt", 256, 176, 100368ULL, false},
        {"codes/gf4_n232_k11_d154_G.txt",        232, 154,    534ULL, true},
        {"codes/gf4_n227_k11_d150_G.txt",        227, 150,    507ULL, true},
        {"codes/gf4_n222_k11_d146_G.txt",        222, 146,    387ULL, true},
        {"codes/gf4_n218_k11_d143_G.txt",        218, 143,    405ULL, true},
    };
    for (const auto& sp : specs) {
        std::ifstream fin(sp.path);
        if (!fin) { std::cerr << "Cannot open " << sp.path << "\n"; return 1; }
        std::vector<std::vector<uint8_t>> G(11, std::vector<uint8_t>(sp.n));
        for (int r = 0; r < 11; ++r)
            for (int c = 0; c < sp.n; ++c) {
                int v; fin >> v; assert(v >= 0 && v < 4); G[r][c] = (uint8_t)v;
            }
        auto [d, Ad] = exhaustive_gf4(G);
        assert(d == sp.exp_d && Ad == sp.exp_Ad);
        std::cout << "[VERIFY PASS] [" << sp.n << ", 11, " << d << "]_4 | A_" << d << "=" << Ad
                  << " (4,194,303 nonzero codewords)\n";
        if (sp.is_record) {
            auto Gmut = G;
            for (int r = 0; r < 11; ++r) Gmut[r][sp.n - 1] = 0;
            auto [dmut, _] = exhaustive_gf4(Gmut);
            assert(dmut < d);
            std::cout << "              [MUTATION CONTROL PASS] zeroing last col -> d=" << dmut << " < " << d << "\n";
        }
    }
    double dt = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cout << "[VERIFY PASS] ALL C++ CHECKS PASSED in " << dt << "s.\n";
    return 0;
}

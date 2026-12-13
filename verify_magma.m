\
// Standalone Magma verification script for Release 132 (GF(4) [n, 11, d]_4 codes)
// Symbol encoding: 0 -> 0, 1 -> 1, 2 -> w, 3 -> w^2 = w + 1 in GF(4)
// Run: magma verify_magma.m
F<w> := GF(4);
sym := [F!0, F!1, w, w^2];

procedure CheckCode(fname, n, exp_d, exp_Ad)
    lines := Split(Read(fname), "\n");
    entries := [];
    for r in [1..11] do
        toks := Split(lines[r], " ");
        for c in [1..n] do
            Append(~entries, sym[StringToInteger(toks[c]) + 1]);
        end for;
    end for;
    G := Matrix(F, 11, n, entries);
    C := LinearCode(G);
    assert Dimension(C) eq 11;
    d := MinimumWeight(C);
    assert d eq exp_d;
    Ad := NumberOfWords(C, d);
    assert Ad eq exp_Ad;
    printf "[MAGMA PASS] [%o, 11, %o]_4 verified (A_%o = %o)!\n", n, d, d, Ad;
end procedure;

CheckCode("codes/gf4_n256_k11_d176_parent_G.txt", 256, 176, 100368);
CheckCode("codes/gf4_n232_k11_d154_G.txt", 232, 154, 534);
CheckCode("codes/gf4_n227_k11_d150_G.txt", 227, 150, 507);
CheckCode("codes/gf4_n222_k11_d146_G.txt", 222, 146, 387);
CheckCode("codes/gf4_n218_k11_d143_G.txt", 218, 143, 405);
quit;

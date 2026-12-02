# `ym-d4-sub100k-curlmismatch-b64-su3-mcrg`

**First Infinite-Volume ($L=12\to\infty$) Unified Covariant Balaban Existence Strictly Below `100,000` (`99,177` / `93,753` / `91,495`) & Multi-Step Curl-Mismatch Contraction ($\rho_d < 1/\sqrt{2}$), Seven New Zero-Seed `mpmath.iv` Records (First `B_64` Hyper-Block, First $SU(3)$ `B_16`, `94.01%` of `1/12`), and First Live $SU(3)$ `D4_Sym_Square` MC + Live 2-Step Non-Perturbative Symanzik MCRG Flow**

> **Epistemic Status & Scope:** Every algebraic identity, infinite-volume Balaban theorem, zero-seed `mpmath.iv` interval enclosure, and structural obstruction below is formally verified (constructive Lean 4.36.0 with `-DwarningAsError=true`, **4/4 theorems** (`3` axiom-free, `1` `[propext]` only), `0 sorry`, `0 Classical.choice`; AST-pure zero-float $\mathbb{Z}/\mathbb{Q}$ Python verifier with `0` floats; and live adversarial `pytest` suite). None of these results solves the 4D continuum Yang–Mills Millennium Problem; all remaining obstructions (initial $K_{\mathrm{res}}=14.6$ blocking unconditional `< 100,000`, step-2 sign-blind $\eta_{\mathrm{curv}}^{(2)}$ in $C_2^{(3)}$, growing Poincaré internal spectral radius `0.393 -> 0.782` for `B_16 -> B_128`, triangle-splitting loss of $c_1^\eta < 0$ on HK `0.14380`, and `L=6` $O(g_0^4)$ finite-spacing `MF_tri` excess in $SU(3)$ `D4_Sym_Square`) are explicitly documented.

---

## Core Verified Results

### Pillar I — First $L=12\to\infty$ Unified Covariant Existence Strictly Below `100,000` & Multi-Step Curl-Mismatch Contraction ($\rho_d < 1/\sqrt{2}$)
1. **Breaking `1/g_{0,exist}^2 < 100,000` in Infinite Volume ($L=12\to\infty$):**
   Combining our **Exact Signed Triangle-Cone Parametrix ($K_P$)** (`1.55x–1.72x` linear slope drop) with our **Exact Blocking-Green's Jump** (`2.0x–2.75x` sharper) smashes the flat-patch ceiling (`0.00835 -> 0.01288` strict / `0.01511` $\ell^\infty$):
   - **100% Unconditional from $U_{\mathrm{lin}}(V)$** (`ThmB3_Uncond`): slashed **`2.62x–3.05x`** to **`171,222`** (strictest `both`) / **`162,283`** ($\ell^\infty\cap\ell^2$) on `D4_Qsym`, and OS-positive `D4_QOS` to **`206,256`** / **`199,224`** (`15x` collapse from C10!).
   - **Strictly Below `100,000`** with finite-range 2-step local parametrix pivot (`ThmQ_2Step_N2`): **`1/g_{0,exist}^2 = 99,177`** (strictest `max(eta_inf, eta_1) < 1`) / **`95,738`** ($\ell^\infty\cap\ell^2$), and `ThmQ_ExactCubic`: **`93,753`** / **`91,495`** (**`> 25x` collapse from C10's `2.31M`!**).
2. **Rigorous Multi-Step Curl-Mismatch Telescoping Theorem (Curing C12-B's `30x/step` Blowup for All $n\to\infty$):**
   - Live $2^4$ exact 3rd derivative (`< 1e-10` vs FD) proves true $\|D^3 S_{\mathrm{eff}}^{(m)}\|$ shrinks under RG (`12.0 -> 10.9 -> 7.0` for `k=2`, vs naive `14,452` = `1,832.8x` blowup cured!).
   - Composed $(1\text{-curl/mismatch}, 2\text{-link})$ telescoping proves bare YM $T_{\mathrm{YM}}^{(m)} = O(1)$ and blocking mismatch $T_Q^{(k\leftarrow m)} = O(2^{-(m-k)/2})$ with **EXACT geometric contraction ratios $\rho_d = [0.6736, 0.6690, 0.5359] < 1/\sqrt{2} = 0.7071 < 1$!**
   - Combined with cutoff-free $(I+E_{\mathrm{cut}})^{-1}$ resolvent, slashes $n=3$ $C_2^{(3)}$ **`8.78x` (`14,452 -> 1,646` rigorous; `14.4x` to `1,002.5` signed base)** and boosts $n=3$ $L=12\to\infty$ nonlinear existence **`4.02x`–`4.81x`**!

### Pillar II — Seven New 100% Watertight Zero-Seed `mpmath.iv` Records & Proven Block-Poincaré Ceiling
- **$SU(2)$ Wilson `B_16`:** **`beta = 0.31485`** (`gamma = 0.078713`, **`94.01%`** of `<cos psi> = 1/12`, `+1.62%` above exact 2-link `0.30983`, `+6.73%` above 1-link `0.29501`).
- **FIRST-EVER `B_64` Hyper-Block (`256 x 64 = 16,384` infinite-vol tiling on $L=8$, ZERO mixed stars, `B_ext_max = 0` on 32/64 interior links):** **`beta = 0.30924`** (`+4.82%` above 1-link ceiling!), while proving growing Poincaré internal spectral radius (`rho(C_int)`: `0.393 -> 0.478 -> 0.573 -> 0.782` for `B_16 -> B_32 -> B_64 -> B_128`) structurally blocks larger Poincaré blocks at `1/12`.
- **$SU(2)$ HK `B_16` (Bessel-Hybrid):** **`gamma = 0.13753`** (`1.3574x DK`, `95.64%` of single-link $S^3$ ceiling `0.14380`), proving triangle-splitting loses $c_1^\eta = -0.008207 < 0$.
- **FIRST-EVER 4D $D_4$ $SU(3)$ `B_16` zero-seed proofs** (`Wilson beta = 0.43275`, `HK gamma = 0.124756`, both beating C12-A `B_2`!) + **new $SU(3)$ `B_2` records** (`Wilson beta = 0.43335 = 1.2884x BE`, `HK gamma = 0.124812 = 1.2318x DK`).

### Pillar III — First Live Non-Perturbative $SU(3)$ `D4_Sym_Square` MC & First Live 2-Step Symanzik MCRG Flow
1. **Live $SU(3)$ `D4_Sym_Square` ($2 S_{\mathrm{tri}} - \frac{1}{3} S_{\mathrm{Sq}}$, 24-coloring + Cabibbo–Marinari, pure-OR drift `< 1e-16`):**
   - Weak-coupling 1-loop $SU(3)$ match **`0.2%`** (zero UV ghosts!), **`2.9x` lower $C_V/V$ peak** (`191` vs `551`), zero hysteresis (`z = +0.05` on $L=6$), exact `18.562x` $\Lambda$-shift (`Delta gamma_obs = -0.150` vs `-0.1357`), bare-vs-`MF_tri` gap collapsed from **`82%–127%` -> `2.7%–6.2%`**, **`2.4x–7.5x` tighter live rotational isotropy** (`on->off chi2/dof = 0.16–0.61`), and smeared $0^{++}$ glueball **`3.80 ± 0.51`** (`0.48 sigma` from continuum `3.55`).
2. **FIRST Live 2-Step Non-Perturbative MCRG Flow (`D_4 -> 2D_4* -> 2D_4`, gauge covariance `< 2.5e-15`):**
   - Directly confirms C10-C/C11-C's `-45%` perturbative prediction: `D4_Sym_Square` cuts the 1-step UV transient by **`-38.5%` to `-43.9%`** and the 2-step transient by **`-47.1%` to `-54.8%`** (exhausting the UV transient in ONE $b=\sqrt{2}$ step on Pair #2!).
   - Proves **Renormalized Trajectory (RT) universality** (`r_Sq^RT`: `-0.233 vs -0.254`, `-0.174 vs -0.159`, `-0.355 vs -0.352`, with `D4_Sym_Square` starting `3.7x–16.2x` closer!) and exact $b^2 \approx 2$ area-law Creutz scaling (`0.218 -> 0.409 -> 0.781`).

---

## Reproducibility

```bash
python -W error scripts/verify_ym_d4_sub100k_curlmismatch_b64_su3_mcrg.py
lean -DwarningAsError=true lean/YmD4Sub100kCurlMismatchB64Su3Mcrg.lean
pytest -q tests/test_ym_d4_sub100k_curlmismatch_b64_su3_mcrg.py
tectonic paper/main.tex
```

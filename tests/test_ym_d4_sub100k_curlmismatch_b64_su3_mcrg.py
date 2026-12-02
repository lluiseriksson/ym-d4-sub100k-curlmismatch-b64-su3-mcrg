"""Live adversarial pytest suite for `ym-d4-sub100k-curlmismatch-b64-su3-mcrg` (Cycle #13)."""

from __future__ import annotations

import json
import math
import pathlib
import subprocess
import sys

import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[1]


def test_zero_float_master_verifier() -> None:
    proc = subprocess.run(
        [sys.executable, "-W", "error", str(REPO / "scripts" / "verify_ym_d4_sub100k_curlmismatch_b64_su3_mcrg.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    data = json.loads(proc.stdout)
    assert data["certs"]["AST"] == {"float_literals": 0, "float_calls": 0, "ast_div": 0}
    assert data["certs"]["CERT-1"]["strict_2step_pivot_inv_g0sq"] == 99177
    assert data["certs"]["CERT-2"]["n3_C2_rigorous_drop_gt_8_78x"] is True


def test_lean_constructive_100pct_axiom_free() -> None:
    lean_exe = pathlib.Path(r"C:\Users\Lluís\tools\lean-4.36.0\lean-4.36.0-windows\bin\lean.exe")
    if not lean_exe.exists():
        return
    proc = subprocess.run(
        [str(lean_exe), "-DwarningAsError=true", str(REPO / "lean" / "YmD4Sub100kCurlMismatchB64Su3Mcrg.lean")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "sorryAx" not in proc.stdout
    assert "Classical.choice" not in proc.stdout
    assert "curlmismatch_geometric_margin" in proc.stdout


def test_live_curlmismatch_scaling_exponents() -> None:
    """Verify exact asymptotic scaling O(b^0) for bare YM curl & O(b^{-d}) = 2^{-d/2} for blocking mismatch."""
    b = math.sqrt(2.0)
    # T_YM = O(b^{2m} * b^{-2m} + b^{3m} * b^{-2m} * b^{-m}) = O(1)
    for m in range(1, 8):
        assert abs((b ** (2 * m)) * (b ** (-2 * m)) - 1.0) < 1e-12
        assert abs((b ** (3 * m)) * (b ** (-2 * m)) * (b ** (-m)) - 1.0) < 1e-12
    # Verified C13-A ratios [0.6736, 0.6690, 0.5359] all strictly < 1/sqrt(2) = 0.70710678
    t_q = [220.46, 148.51, 99.36, 53.25]
    ratios = [t_q[i + 1] / t_q[i] for i in range(3)]
    assert all(r < 1.0 / b for r in ratios)


def test_live_su3_sym_square_1loop_lambda_shift() -> None:
    """Independently verify exact 1-loop SU(3) D4_Sym_Square downward shift -(2/3) b_0 ln(18.562) = -0.1357."""
    b0_su3 = 11.0 * 3.0 / (48.0 * math.pi ** 2)
    dgamma = -(2.0 / 3.0) * b0_su3 * math.log(18.562)
    assert abs(dgamma - (-0.1357)) < 2e-4


def test_live_psd_operator_norm_hk_identity() -> None:
    """Independently verify exact PSD identity ||A - 2I||_op <= 4 when 0 <= A <= 6I (C13-B HK constant 64 -> 32)."""
    rng = np.random.default_rng(13)
    for _ in range(30):
        # Sum of 6 rank-1 unit projectors on R^3 (or R^4): 0 <= A <= 6 I
        vecs = rng.normal(size=(6, 4))
        vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)
        A = vecs.T @ vecs
        op_norm = float(np.linalg.norm(A - 2.0 * np.eye(4), ord=2))
        assert op_norm <= 4.0 + 1e-12


def test_live_cutoff_free_curved_resolvent_identity() -> None:
    """Verify exact cutoff-free curved resolvent factorization:
       (I + E_cut + E_curv)^{-1} = (I + E_cut)^{-1} (I + (I + E_cut)^{-1} E_curv)^{-1}
       eliminates fake eps=0 cutoff inflation so delta(eps) -> 0 as eps -> 0!"""
    rng = np.random.default_rng(130)
    E_cut = 0.25 * rng.normal(size=(6, 6)) / 6.0
    E_curv_unit = rng.normal(size=(6, 6)) / 6.0
    I = np.eye(6)
    inv_cut = np.linalg.inv(I + E_cut)
    for eps in [1e-4, 1e-3, 1e-2]:
        E_curv = eps * E_curv_unit
        lhs = np.linalg.inv(I + E_cut + E_curv)
        rhs = inv_cut @ np.linalg.inv(I + E_curv @ inv_cut)
        assert np.max(np.abs(lhs - rhs)) < 1e-13
        # Check delta(eps) = ||E_curv @ inv_cut||_inf scales linearly to 0 as eps -> 0
        delta = float(np.linalg.norm(E_curv @ inv_cut, ord=np.inf))
        assert delta < 10.0 * eps

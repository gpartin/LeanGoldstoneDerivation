"""Generate exact Bernstein sign certificates; Lean independently checks each identity."""

from pathlib import Path
import sympy as s

d, k = s.symbols("d k")
b = s.Rational(144)
g = s.Rational(2, 361)
ts = s.Rational(1, 19)
w = 15 * (b - 361) ** 4 / 19**8
o = 3 * (361 - b) ** 5 / 19**8
cc = 1 - ts**2 * (o + b) / 2
ss = ts**2 * (o + b) * (1 - ts**2 * (o + b) / 4)
rd = d + (2 + g * o) * k + 2 * b * w
pd = d + (2 + g * o) * k
rm = (cc * d + g * b * k + 2 * o) * rd - o * b * (2 + g * k) ** 2
pm = (cc * d + g * b * k) * pd - o * b * (g * k) ** 2
f = s.expand(rm * pm + ss * d * (4 / ts**2 + d) * rd * pd)

cases = [
    ("left_outer", -1200, 1),
    ("right_outer", -900, -1),
    ("left_inner", -700, -1),
    ("right_inner", -400, 1),
    ("left_acoustic", -3 * k, 1),
    ("right_acoustic", -2 * k, -1),
    ("left_phase", -k / 10, -1),
    ("right_phase", 0, 1),
]

head = '''/-
Copyright (c) 2026 G. D. Partin. All rights reserved.
Released under the MIT license as described in the file LICENSE.
Authors: G. D. Partin
-/
module

public import LeanGoldstoneDerivation.Stability

/-! # Exact sign certificates across the occupied modal symbol interval

The large integers below are rational positivity certificates. They are not
coefficients in the native action or selected physical parameters. For every
case Lean checks the full determinant identity after unfolding V3.7 data.
-/

@[expose] public section
namespace C19Goldstone

open C19Jeans C19Bogoliubov C19Core.CoarseGraining
noncomputable section
'''
parts = [head]
for name, val, sign in cases:
    p = s.Poly(s.cancel(sign * f.subs(d, val)), k)
    n = p.degree()
    a = list(reversed(p.all_coeffs()))
    coeff = [
        s.factor(s.binomial(n, i) / 48**n * sum(
            a[j] * 48**j * s.binomial(i, j) / s.binomial(n, j)
            for j in range(i + 1)
        )) for i in range(n + 1)
    ]
    assert all(c >= 0 for c in coeff)
    den = s.ilcm(*[c.q for c in coeff])
    ints = [int(c * den) for c in coeff]
    assert any(c > 0 for c in ints)
    valstr = str(val).replace("k", "k")
    signed = f"determinant seed k ({valstr})"
    if sign < 0:
        signed = f"-determinant seed k ({valstr})"
    terms = []
    for i, c in enumerate(ints):
        if c == 0:
            continue
        factor = []
        if i:
            factor.append("k" if i == 1 else f"k^{i}")
        if n - i:
            factor.append("(48-k)" if n - i == 1 else f"(48-k)^{n-i}")
        terms.append(f"{c} * " + " * ".join(factor))
    rhs = " +\n      ".join(terms)
    parts.append(f'''
theorem sign_{name} {{k : ℝ}} (hk : 0 < k) (hmax : k < 48) :
    0 < {signed} := by
  have hright : 0 < 48-k := by linarith
  have hc :
      ({den} : ℝ) * ({signed}) =
      {rhs} := by
    norm_num [determinant, radialMinor, phaseMinor, radialDiagonal,
      phaseDiagonal, carrierCos, carrierSinSq, centeredPhaseRateSq,
      restRate, occupation, calibrationWell, matterSpatial, chiSpatial,
      chiRadial, wellSlope, gamma, timeStep, seed]
    ring
  have hp : 0 <
      {rhs} := by
    positivity
  nlinarith
''')
parts.append("\nend\nend C19Goldstone\n")
Path(__file__).with_name("Spectrum.signs.generated.lean").write_text("".join(parts), encoding="utf-8")

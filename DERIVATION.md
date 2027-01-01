# Classical lattice Goldstone program

## Finish line and gate design

The requested result is a classical counterpart of the Goldstone mechanism:
the exact action has a continuous phase symmetry; a nonzero occupied orbit
selects a phase; its phase derivative is a nonzero, zero-relative-frequency
solution of the exact live first variation; and a long-wave branch of that
same linearized system converges to this symmetry direction with frequency
approaching zero. The conclusion is scoped to the specified background and
linearization. No quantum field, photon, electron, or stable localized particle
is inferred.

Required pass gates:

1. Pin the canonical C19Core action, LeanJeans live tangent, and
   LeanBogoliubov exact long-wave roots. Compile `#check` and actual use of
   their statements in this consumer.
2. Prove the global matter-phase first-variation identity for the exact
   native potential, and identify both exact zero-rate live phase tangents.
3. Prove nonzero independent phase tangents of the occupied orbit and their
   exact zero-rate live first-variation recurrence at zero spatial symbol.
4. Prove the finite-pitch acoustic branch is a genuine first variation of
   exact nonlinear histories, its frequency tends to zero, and its normalized
   eigenvector tends to the phase tangent.
5. Audit all assumptions, signs, pin provenance, axioms, and the distinction
   between a classical phase mode and a quantum Goldstone particle.

The first four gates are required for a completed claim. A theorem about the
zero mode alone is a partial result, even if Lean compiles. Do not infer the
eigenvector limit merely from the vanishing determinant or frequency.

## Discovery and compatibility, 2026-12-29

- C19Core `c4cc12f3c6b4e99cc7c6a2ce7bc9d0134d7729b7` defines the
  V3.7 action and native centered update. `MatterCharge.phase_variation` is a
  matter-phase variation identity; `CoarseGraining.vectorForce_rotate` is a
  finite unit-phase force equivariance. Neither by itself proves this goal.
- LeanJeansDerivation `2e951cf3c679f26bfd233023913093be4ff5c7f7`
  provides `Background`, `exact_history`, `RippleRows`,
  `perturbed_history_exact`, and `tangent_step_eq` for the live occupied
  two-field system.
- LeanBogoliubovDerivation `49bc04b5bfc5b7b417d068f0439aea312151efdf`
  provides `seed_background` at squared chi magnitude 144,
  `two_matter_sound_speeds`, and exact `LiveSound` histories. It proves
  positive long-wave slopes on that fixed background, but does not identify
  their eigenvector limit with a symmetry tangent.
- A local Noether checkout contains newer phase-symmetry work beyond the
  C19Workspace pin `fc98dad580327efc749863520940860a82a27bbf`; it is
  only a research lead until independently published and checked.
- `c19.py before NEW` was run. The public snapshot search found no matching
  completed handoff; a refresh failed because `github.com` did not resolve.
  This is a coverage gap, not proof of novelty.

Action and type compatibility: the provider chain uses native complex
Psi/chi, the pinned V3.7 area-plus-flat-well action, a rotating occupied
matter orbit with live chi, native centered steps of 1/19, and first
variations of exact histories. The coarse-grained phase speed is in native
clock/ruler units. One witness cannot be silently replaced by another.

## Status

The scoped classical phase-mode certificate is complete in Lean. The full
library build and `lake env lean Audit.lean` pass. The audited theorems depend
only on Lean's standard `propext`, `Classical.choice`, and `Quot.sound` axioms.
There are no `sorry` or `admit` proofs.

`ZeroModes.lean` gives the global matter-phase potential variation, two
nonzero zero-symbol tangent solutions, and their exact-history derivatives.
`Kernel.lean` excludes an accidental radial static kernel. `LongWave.lean`
connects the two acoustic roots to frequency tending to zero.
`ModeLimit.lean` proves that a regularized finite-pitch eigenvector still
solves the live modal rows and tends to a phase-only vector with nonzero
matter component. `Goldstone.lean` ties that mode to derivatives of exact
nonlinear V3.7 histories and packages the two branch certificates.

The occupied orbit is prepared, not dynamically selected. The proof concerns
the classical first variation on that orbit, not a quantum field or particle.
The pitch limit enlarges the native periodic lattice; it is not spatial
refinement at fixed physical scale. The global phase theorem is an
infinitesimal potential identity; finite Lagrangian phase invariance is
available in separate Noether research but is not imported at the current
verified pin. No LeanPool submission is claimed. The current proof has fewer
than 1,000 substantive Lean lines, so it does not meet that submission gate.

## Strengthening investigation, 2026-12-29

Finish line requested: (1) disturbance stability of the same occupied orbit,
(2) its selection by exact dynamics, and (3) convergence at one fixed scale
measured by an internal clock and ruler. These are independent gates; a
passing Lean build of a narrower diagnostic does not mark a gate passed.

Discovery: `c19.py before LeanGoldstoneDerivation` and the refreshed public
snapshot were checked. The exact pins remain C19Core `c4cc12f`, Jeans
`2e951cf`, and Bogoliubov `49bc04b`. Closest reusable declarations are
`C19Jeans.positive_root_iff`, `C19Jeans.exact_history`,
`C19Bogoliubov.seed_well_slope`, `C19Bogoliubov.acoustic_phase_speed`, and
`C19Bogoliubov.bogoliubov_live_limit`. The last theorem changes the occupied
background with resolution and therefore cannot be substituted for the fixed
seed. C19Core has an operational ruler on a state with a reference wave; the
present Jeans state has only a rotating matter component and static chi.

Gate 1: prove a uniform disturbance bound for all spatial and temporal
components of the exact linearized update, then test nonlinear orbital
stability separately. A no-positive-real-root certificate is useful but
insufficient. The parameter `d` in the Jeans determinant has units of inverse
native time squared: the centered stable interval is `[-4/timeStep^2,0]`,
not `[-4,0]`. Numerical root screening is not a proof.

Gate 2: ask whether nearby exact initial histories converge to the seed
orbit. First test the one-parameter family of nearby occupied exact histories.
If different chi densities persist, unique local attraction is false and
any selection theorem must restrict the conserved sector or specify an
environmental mechanism. Do not insert damping into V3.7.

Gate 3: derive the clock and ruler from the same exact occupied history and
hold their measured separation and observation time fixed as resolution grows.
A division by native pitch alone is a coordinate rescaling, not an internal
fixed-scale result. The near-critical Bogoliubov limit is a separate prepared
family and cannot silently be called the seed's continuum limit.

Red-team preflight: required gates are the three above; disallowed mechanisms
are an externally fitted restoring force, a new damping term, an imposed
quantum particle, and a ruler not present in the evolved state. Planned live
mechanisms are exact V3.7 histories, their full first variation, and native
wave phase readouts. Claim boundary: formalize any obstruction as a scoped
theorem and keep each failed gate explicitly open.

### Strengthening results and gate status

**Disturbance stability — partially passed.** `Spectrum.lean` uses exact
rational sign certificates for eight determinant endpoints, then the
intermediate value theorem to locate four separated temporal roots for every
positive spatial symbol below 48. `Quartic.lean` proves that the determinant
is degree at most four, so those roots exhaust its real spectrum. Every real
root lies strictly between -1444 and 0 and has a unit-magnitude multiplier
for the exact 1/19 centered step. This is a complete *linear spectral*
certificate for the specified four-real-component polarized tangent. It does
not establish a bound for arbitrary initial perturbations, the k=0 Jordan
structure, all native vector sectors, or nonlinear orbital stability.

**Dynamic selection — failed for one unique seed, with a Lean counterexample.**
`Selection.lean` proves every neighborhood of seed χ density 144 contains a
different exact occupied V3.7 orbit. Its χ density remains distinct at every
tick. Consequently unrestricted convergence to that one seed is impossible.
The action supports a family of exact occupied preparations. Selection within
a specified conserved sector or an infinite radiative setting remains open;
neither was added to this proof.

**Fixed measured scale — not established.** `MeasuredScale.lean` proves the
occupied seed has no independent matter reference component for the existing
operational ruler. Relative to the nonzero occupied carrier clock, the mode
frequency tends to zero, while the periodic cycle spans n+3 native cells and
diverges. This verifies a long-wave/growing-box limit, not a fixed measured
distance with spatial refinement. The Bogoliubov fixed-scale theorem changes
the background with refinement and therefore cannot close this gate for the
same seed. A common live background with an internal ruler and a new uniform
convergence theorem would be required.

**Claim boundary.** The three requested strengths are not jointly proved.
No new action term, fitted coefficient, damping, or external ruler was used.
The `research/generate_sign_certificates.py` script reproduces the rational
endpoint certificates into a separate research file; it does not rewrite the
proof module. Lean checks the identities directly in `Spectrum.lean`.

## Downstream LeanPool acceptance and owner parity

LeanPool #1813 merged at `1eabf8fc23090233056123384c2d39c25e39664f` on January 1, 2027 UTC, from the signed submitted port and owner pin `e57581e88807c57e4f5d9735671dd72531716955`. The accepted port made explicit the two branch proof goals and four quartic root proof goals. Its two exact-history zero-mode derivative theorems omit an unnecessary `Fintype Site` assumption: the pinned Jeans provider's `exact_history_derivative` does not require finite sites. The separate exact native update theorems retain their finite-site hypotheses. These compatible changes do not alter the action, prepared background, physics claim, historical v1.1 manuscript, or pinned dependencies.

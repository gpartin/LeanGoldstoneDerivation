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

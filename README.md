# A periodic orbit of the Newtonian three-body problem with masses (1, 1, 11/10)

This repository reports a numerically found, collision-free periodic orbit of the planar
Newtonian three-body problem with unequal masses m = (1, 1, 11/10) = (1, 1, 1.1), G = 1.
The orbit is planar, lying in the x–z plane, with non-zero angular momentum.

## The orbit

All bodies start on the line z = 0 except body 3:

| body | mass | position (x, 0, z) | velocity (vx, 0, vz) |
|---|---|---|---|
| 1 | 1 | (-1, 0, 0) | (vx, 0, vz) |
| 2 | 1 | ( 1, 0, 0) | (vx, 0, -vz) |
| 3 | 11/10 | (0, 0, z0) | (-2 vx / m3, 0, 0) |

with

    z0 = 0.01152014055573394
    vx = 0.27174451733486232
    vz = -0.14340185763548205
    T  = 2.855996038107071          (fundamental period; T/2 and T/3 are not periods)

Conventions: G = 1, centre of mass at rest, total momentum zero.

After the period T all three bodies return to their initial positions and velocities.

## Numerical verification (numpy/scipy)

    python3 verify.py

reports the closure residual of the orbit over one period and the maximum absolute
difference between the final and initial states (~1e-12 at DOP853, rtol=1e-13, atol=1e-15).
Invariants: energy E = -2.471181067321809, angular momentum L_y = -0.29306479 (non-zero).
Minimum separation of two bodies along the orbit is about 0.00504 (no collision).

## How the orbit was found

Mass continuation, Newton shooting and polishing (least squares on the 12-dimensional
closure map), written in Python (see `search/`). A seed came from the 3D catalogue of
Li and Liao (arXiv:2508.08568, `sjtu-liao/three-body`), which contains 10,059 orbits for
masses (1, 1, 0.1 n), n = 1..20. Continuing the m3-slice of a catalogue orbit from
m3 = 1.0 upwards, the orbit flattens: at m3 = 1.1 the out-of-plane velocity vanishes,
and one lands on the planar orbit reported here. Continuing further gives a one-parameter
family for 1.05 <= m3 <= 2.0 with closure residuals ~1e-10.

## Novelty / deduplication

Checked against the public catalogues available in December 2026 / January 2027:

* Li–Liao 3D catalogue (10,059 orbits, m3 = 0.1n, n = 1..20): at m3 = 1.1 none of the 788
  entries has vanishing out-of-plane velocity (min |v_y| = 1.19e-4). Our orbit is planar
  (v_y = 0 identically), so it is not in this table.
* Li–Liao planar unequal-mass catalogue (m3 ∈ {0.5, 0.75, 2, 4, 5, 8, 10}): m3 = 1.1 absent.
* Li–Liao non-hierarchical catalogue (m3 = 1, m1 ∈ [0.800, 0.835], m2 ∈ [0.724, 1.146]):
  mass (1,1,1.1) absent.
* Šuvakov equal-mass planar catalogue (1,578,139 orbits): all masses equal, not applicable.

See `dedup/dedup_check.py` for the comparison script.

## Status

* Numerical orbit and deduplication: done (this commit).
* Lean 4 formal existence proof (computer-assisted, interval arithmetic): started under `lean/`.
  `lean/ThreeBodyOrbit/Defs.lean` defines Newton's equations for masses (1, 1, 11/10) and the
  predicate `IsPeriodicSolution`; a GitHub Actions workflow (`lean.yml`) builds it with Mathlib.
  The existence theorem for the orbit itself is not proved yet.

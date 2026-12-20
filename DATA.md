# Data guide

File names below refer to the contents of [Verification_R1_v3.zip](Verification_R1_v3.zip). Numbering follows revision R1 v6. The fixed-energy sweep and nonorientable subset are now Tables S4 and S5 (formerly S5 and S8). Open-boundary diagnostics are now Table S8 (formerly S4). The verification archive and numerical results are unchanged. In file patterns, N is 64, 128, 256, 512 or 768. Distances and gaps are in model energy units.

## Five finite examples

| File | Contents | Paper |
| --- | --- | --- |
| parity.csv | Seeds, exact decimal onsite energies and target distances, parity counts, indices, cover sizes and minimum recorded margins | Tables I, II, S1, S3 |
| geometryN.npz | Archived binary positions (r), periodic cell (cell), zero-based inversion partner map (inversion) | Sec. II and Appendix C |
| inputsN.json | Inversion-paired coordinates and box in common integer units, positive denominator, periodic bonds, enclosures and model bounds | Appendix C |
| certifiedN.csv | One row per terminal square, including its address and local test | Appendix C and Sec. S3 |
| N_n00.json, N_n10.json, N_n01.json, N_n11.json | Odd-sector inertia and minimum diagonal dominance after congruence at the four twists | Table II |
| joint_audit.json | Summary of the original audit, including upstream provenance hashes | Tables I and II |
| SHA256.txt | Hashes of the other 52 archived files | Sec. S8 |

The four parity suffixes are the two twist coordinates in units of pi, in the displayed order. Divide the integer coordinates and box length by the denominator to obtain exact paired inputs. Use the full decimal values from parity.csv rather than rounded table entries.

At level k the center is pi times (2 ix + 1, 2 iy + 1) divided by 2^k and the half-width is pi divided by 2^k. The columns sigma, error, ll, cross and denominator correspond to g, e, a, b and s in Appendix C. Rank zero denotes the direct test. The margin is slack in a sufficient inequality. It is distinct from the target one-sided spectral distance delta, which gives a full gap bound of twice delta. The recorded seconds are machine dependent.

The kernel proposes numerical bases with NumPy and checks bounds using Arb and Acb at 112-bit working precision. The archive contains check.py, kernel.py and sweep_indices.py. The external verify.py driver executes these archived scripts. The pinned dependencies match the tested environment.

## Additional numerical data

| Files | Interpretation |
| --- | --- |
| ledger.csv, matching.csv | Independent cohort of 8,431 pairs. Primary, refined and fixed-energy outcomes use H for hit, M for miss and U for unresolved. Matching diagnostics include first-shell values and distribution distances. See Table IV, Table S6 and Appendix A. |
| windows.csv, stats.json | Additional zero-energy checks and paired statistics for the original and independent cohorts. The additional test relaxes the positive target. Keep it separate from the fixed-energy comparison. |
| B_verified.json, B_geometry_snapshot.json | Four control floors in Fig. 4(b) and Tables S4 and S5. The stored spectral distances are one-sided. Double them to obtain full gaps. Geometry entries give first-shell values followed by control mean, DHU mean and distribution distance for each descriptor. The rejected start 831003 at 0.20 is outside the sweep denominator. |
| g2.csv, g0.csv | Headerless DHU and control data for Fig. 8. Columns are seed, lower and upper full-gap bounds. Each distribution conditions on the corresponding refined hits. |
| trace.csv, endpoint.csv, spectral.csv | Deformation and response diagnostics for Fig. 7, Appendix B and Table S7. In endpoint masks, bits 1, 2 and 4 restore spectral response, the physical graph and the final twist. spectral.csv contains the physical path at t = 0.05 and fixed graph at t = 1. |

For the structural sweep the archived w2_orientable field is intentionally empty for nonorientable bundles. Run sweep_indices.py via the sweep command to evaluate the second class using the determinant-line construction in Sec. S6. Numerical nodes are excluded. The remaining paired data are selected results, not an interval proof for every ensemble member.

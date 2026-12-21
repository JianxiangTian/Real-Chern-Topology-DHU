# Data guide

This guide maps the files in [Verification_R1_v3.zip](Verification_R1_v3.zip) to the article and its supplementary material. The [verification commands](README.md#verify-the-five-networks) run from the repository root. For direct inspection, open the CSV and JSON files inside the archive.

## Five finite networks

In the filenames below, replace `{N}` with `64`, `128`, `256`, `512` or `768`. For example, `geometry512.npz`, `inputs512.json` and `certified512.csv` describe the same network.

| File | Contents | Reference |
| --- | --- | --- |
| [parity.csv](source/parity.csv) | One row per network with its seed, onsite energy, spectral-distance target, occupied odd-parity counts, indices, cover size and minimum margin | Tables I, II, S1 and S3 |
| `geometry{N}.npz` | Binary coordinates `r`, periodic cell `cell` and zero-based inversion partner map `inversion` | Sec. II and Appendix C |
| `inputs{N}.json` | Exact inversion-paired coordinates, box length, bonds, hopping enclosures and norm bounds | Appendix C |
| `certified{N}.csv` | Dyadic address, verification bounds and margin for each terminal square | Table S1 and Sec. S3 |
| `{N}_n00.json`, `{N}_n10.json`, `{N}_n01.json`, `{N}_n11.json` | Occupied odd-parity count and minimum diagonal dominance after congruence at each invariant twist | Table II and Sec. S4 |
| `joint_audit.json` | Working precision, coverage totals, parity checks and provenance hashes | Appendix C |
| `SHA256.txt` | File checksums used by `verify.py` | Sec. S8 |

Use the exact decimal strings `epsilon` and `delta` in `parity.csv` for calculations. The full gap exceeds $2\delta$ at every twist. The sufficient onsite interval in Table S3 extends by $\delta/2$ on each side of the central energy. The counts `n00`, `n10`, `n01` and `n11` follow the twist order $(0,0)$, $(\pi,0)$, $(0,\pi)$ and $(\pi,\pi)$.

In `inputs{N}.json`, divide `coordinates` and `box` by the common integer `denominator` to obtain positions and box length in electronic units.

### Reading a terminal square

In `certified{N}.csv`, a row with `level` $k$ and indices `ix`, `iy` represents a square centered at $\pi(2i_x+1,2i_y+1)/2^k$ with half-width $\pi/2^k$. The columns `sigma`, `error`, `ll`, `cross` and `denominator` correspond to $g$, $e$, $a$, $b$ and $s$ in Appendix C. Here `denominator` is the lower bound in Eq. (C2). A zero `rank` selects the direct test. A positive `rank` gives the number of singular pairs retained in the Schur test.

The `margin` column measures the slack in the sufficient inequality. The spectral-distance target is `delta` in `parity.csv`. For the limiting square in Sec. S3.3, select zero-based row 12 of `certified512.csv` (cell ID 2594).

## Paired networks

The matched comparisons use 64 centers per network. The first cohort contains 929 accepted pairs and the independent cohort contains 8,431. Each pair shares a starting geometry. DHU denotes the disordered hyperuniform target. The control has a positive low-wave-number floor.

### Selecting the records for each test

`ledger.csv` contains one row per `seed` and `stage` in the independent cohort. Select the stage before counting pairs. The `DHU` and `control` columns use `H` for hit, `M` for miss and `U` for unresolved.

| Analysis | How to select the records | DHU hits | Control hits | Joint hits |
| --- | --- | ---: | ---: | ---: |
| Midpoint search, Table IV and Table S6 | Select `stage=refined` in `ledger.csv`. The limit is 131,072 evaluations per candidate. | 742 | 716 | 194 |
| Fixed onsite energy, Table S6 | Select `stage=fixed` in `ledger.csv`. Both networks use $\epsilon=0.3263$. | 35 | 36 | 4 |
| Zero-energy test, Table S6 | Combine the midpoint outcomes with the window tests in `windows.csv`. The independent-cohort summary is `stats.json` → `new`. | 759 | 723 | 197 |

Both hit totals include joint hits. For Table IV, group the `refined` rows by DHU outcome and then by control outcome. Table S6 uses the same row order and lists the three control counts in each cell as hit / miss / unresolved. The `primary` records identify the 32,768-evaluation stage of the midpoint search.

For Fig. 4(a), use the first-cohort midpoint counts in Table III and the fixed-energy counts in Sec. S6.1 alongside the corresponding independent-cohort rows above. The midpoint search allows each network to select its own onsite energy. The fixed-energy test uses one value across both cohorts.

### Reconstructing the zero-energy outcomes

The zero-energy test in Sec. S6.4 checks for a positive gap of any size at unresolved **midpoints**. Keep the fixed-energy outcomes separate. In `windows.csv`, `arm=2` denotes DHU and `arm=0` denotes the control. These codes also apply to `stats.json`.

To reconstruct the last column of Table S6, start with the `refined` rows. For each unresolved member, match `seed` and `arm` to the rows in `windows.csv`. Count the member once as a hit if any of its windows has status `gapped_RCI`. Count a member with only nodal windows as a miss. The 32 windows correspond to 31 networks across both cohorts.

In `stats.json`, the keys `old` and `new` identify the first and independent cohorts, respectively. The `groups` entries give hit counts by arm. The `paired` entries give discordant counts and exact McNemar probabilities. Multiply the endpoints in `paired_difference_at_least95_CI` by 100 to express the difference in percentage points.

## Structure and gap data

| Files | How to read them | Reference |
| --- | --- | --- |
| `matching.csv` | Join to the independent cohort by `seed`. The first-shell means are `S_control` and `S_DHU`. The other columns give distances between degree, bond-length and bond-angle distributions. Angles are in degrees. | Appendix A.1 |
| `B_geometry_snapshot.json` | Each seed and floor record begins with the first-shell means for the control and DHU. The next three triplets describe degree, bond length and bond angle. Each triplet contains the control mean, DHU mean and distribution distance. | Appendix A.3 |
| `B_verified.json` | Read `rows` by starting seed, floor `c` and `arm`. The fields `lower` and `upper` bound the one-sided spectral distance. Multiply both by 2 for the full gap or by 2,000 for the plotted and tabulated units of $10^{-3}$. | Fig. 4(b), Tables S4 and S5 |
| `g2.csv`, `g0.csv` | Headerless files for the 742 DHU hits and 716 control hits, respectively. Columns give seed, lower full-gap bound and upper full-gap bound at the first successful midpoint. Multiply the bounds by 1,000 for the horizontal axis. | Fig. 8 |

The four-floor sweep at $\epsilon=0.3263$ uses starts 831000 through 831003. The structural test excludes `831003_0.2`, leaving 15 accepted pairs. Plot entries with `outcome=node` as node markers. For the 22 gapped networks, `python verify.py sweep` evaluates both indices from `nminus` using the determinant-line construction in Sec. S6.1.

## Local spectral response

The deformation data in Sec. V E follow 52 independent pairs from the control to its DHU partner at a shared onsite energy within each pair.

| File | Calculation | Reference |
| --- | --- | --- |
| `trace.csv` | At each path fraction `t`, count pairs in which `lin` and `actual` have the same sign. The 416 rows cover eight path fractions per pair. | Fig. 7(a) |
| `endpoint.csv` | Compare the sign of `lin` with `frozen`, `fixed`, `actual` and `final` in turn. The numbers of sign errors are 6, 24, 25 and 29. | Fig. 7(b) and Appendix B |
| `spectral.csv` | Read the spectral decomposition on the physical graph at `t=0.05` and on the fixed graph at `t=1`. | Eq. (14) and Appendix B.2 |

For Table S7, the prefixes `common`, `local` and `doublet` in `endpoint.csv` identify the reference states in Sec. S6.6. Mask bits 1, 2 and 4 restore the spectrum, physical graph and final twist, respectively. For each prefix, average the columns ending in `_sign_base`, `_sign_state`, `_sign_edge` and `_sign_twist` over the 52 pairs and multiply by 100 to obtain the four entries in percentage points.

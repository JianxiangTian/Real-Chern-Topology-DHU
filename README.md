# Real Chern topology in disordered hyperuniform networks

Verification materials for **Gapped real Chern topology in disordered hyperuniform networks without a parent lattice**  
Jianxiang Tian and Yuan Liu

This repository accompanies the five finite networks in Tables I and II. It contains the coordinates, the 112-bit ball-arithmetic verification code, the bounds for each of 27,002 terminal squares, and the odd-parity records at 20 inversion-invariant twists. It also contains selected data for the paired numerical comparisons.

[Download the verification archive](Verification_R1_v3.zip) · [Inspect the summary](source/parity.csv) · [Read the numerical kernel](source/kernel.py) · [Browse the file guide](DATA.md)

## Verify the results

Download the entire repository and extract it. In a terminal, enter the folder containing `verify.py`. Leave the inner ZIP intact. The filename is the one cited in the manuscript. Use Python 3.12 in a fresh environment. On Windows, activate the environment with the command shown in the comment instead of the Unix command.

```sh
python -m venv .venv
source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python verify.py quick
```

The quick check verifies the archive and file hashes, checks the readable source copies against the archive, tests coverage with disjoint interiors, evaluates the sufficient inequalities using **stored** enclosures and checks the parity summaries. It does not recompute singular decompositions or reconstruct the parity matrices. The expected five result lines are

```text
64 1822 [65, 63, 65, 65] PASS
128 3766 [128, 128, 130, 128] PASS
256 8416 [257, 255, 257, 257] PASS
512 6580 [513, 513, 513, 511] PASS
768 6418 [768, 768, 766, 768] PASS
```

The last line should read `quick: PASS`. Each example has first indices (0, 0) and second index 1. Each uses its own onsite energy. The finite examples do not establish a uniform gap in the thermodynamic limit.

### Recompute from coordinates

```sh
python verify.py cell --size 64 --row 0
python verify.py parity --size 64
```

The first command rebuilds the matrix estimates for the first data row of `certified64.csv` (cell ID 525). The second recomputes the four odd-sector counts. Both also run the summary checks. Row numbers start at zero and differ from cell IDs. Small differences in the successful subspace rank or verified margin are possible across numerical libraries. The margin must be strictly positive.

To recompute **all cells at one size**, run `python verify.py all --size 64`. Repeat with 128, 256, 512 and 768 for the other sizes. Run `parity` separately for each size. Full recomputation can take substantial time and memory. The default quick check never starts it. The driver uses temporary files and writes results to the terminal. Redirect output to a file to retain a log. Run with assertions enabled, without `-O` or `PYTHONOPTIMIZE`.

### Check the structural sweep

```sh
python verify.py sweep
```

This reads the stored odd counts for the 22 gapped cases in Tables S4 and S5. Six have a nonzero first index, including three with second index 1. None of the 22 meets the orientable real Chern criterion. Eight numerical nodes have no assigned bundle indices. This check uses only the Python standard library.

## Scope and provenance

The input archive is the fixed verification dataset referenced in the data availability statement. Its SHA-256 is `7bf59f6040888dc0e2e2a75585f39fb38911ace7327d9bc4fffd28080a6e154b`. The driver checks this digest before extraction. The [source directory](source/) mirrors the archived scripts and summary for browsing. Run the driver from the repository root because these copies alone omit the data. Alternatively, extract the inner ZIP into a separate folder and follow its README.txt.

The statistical datasets support numerical comparisons under the stated search protocol. The interval proof applies to the five selected examples only. The repository does not regenerate all ensembles, Wilson loops, or figures. See [DATA.md](DATA.md) for the mapping to the paper.

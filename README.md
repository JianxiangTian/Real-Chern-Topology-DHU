# Real Chern topology in disordered hyperuniform networks

Verification code and data for **Gapped real Chern topology in disordered hyperuniform networks without a parent lattice**

Jianxiang Tian and Yuan Liu

The five networks in Tables I and II have 64, 128, 256, 512 and 768 centers. At the onsite energy selected for each network, the occupied and unoccupied states remain separated over the entire boundary-twist torus. All five networks have $w_1=(0,0)$ and $w_2=1$.

[Verification archive](Verification_R1_v3.zip) · [Results for the five networks](source/parity.csv) · [Numerical kernel](source/kernel.py) · [Guide to the data and tables](DATA.md)

## Verify the five networks

Download and extract the repository, then open a terminal in the directory containing `verify.py`. Keep `Verification_R1_v3.zip` intact. The driver extracts it into a temporary directory and checks its contents before running the requested calculation.

Use Python 3.12 with assertions enabled. The [requirements file](requirements.txt) specifies NumPy 2.3.5 and python-flint 0.9.0.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe verify.py quick
```

**Linux and macOS**

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python verify.py quick
```

In the commands below, `python` denotes the interpreter in this environment.

### Check the stored bounds

The `quick` command checks file hashes and compares the three scripts in [source](source/) with their archived copies. It verifies that the 27,002 terminal squares cover the five twist tori with disjoint interiors, evaluates the gap inequalities from the stored enclosures and checks the parity records at all 20 inversion-invariant twists.

Each output row gives the number of centers, the number of terminal squares and the four occupied odd-parity counts in Table II order.

```text
64 1822 [65, 63, 65, 65] PASS
128 3766 [128, 128, 130, 128] PASS
256 8416 [257, 255, 257, 257] PASS
512 6580 [513, 513, 513, 511] PASS
768 6418 [768, 768, 766, 768] PASS
quick: PASS
```

### Recompute from coordinates

The kernel uses NumPy to propose numerical bases and 112-bit ball arithmetic to verify the bounds in Appendix C. The following commands reproduce individual parts of the calculation.

| Command | Calculation |
| --- | --- |
| `python verify.py cell --size 64 --row 0` | Rebuild the first square in `certified64.csv` (cell 525). |
| `python verify.py cell --size 512 --row 12` | Rebuild cell 2594, which has the smallest archived margin in Table S1. |
| `python verify.py parity --size 64` | Recompute the four occupied odd-parity counts for the 64-center network. |
| `python verify.py all --size 64` | Recompute the gap bounds on all 1,822 terminal squares for that network. |

Row indices start at zero after the CSV header. The `id` column identifies the cell. For cell 2594 the archived margin is approximately $1.07339\times10^{-6}$. Numerical libraries can select different retained ranks. A successful check requires a strictly positive margin.

Run `all` and `parity` separately for each network size. Full recomputation can take substantial time and memory. The driver writes results to the terminal.

## Check the structural sweep

```sh
python verify.py sweep
```

This command uses the Python standard library to evaluate the Stiefel–Whitney indices from the stored odd-parity counts in Tables S4 and S5. Of the 22 gapped networks, 16 have $w_1=(0,0)$ and $w_2=0$. The six nonorientable networks divide equally between $w_2=0$ and $w_2=1$. The command prints `sweep: PASS` after checking these counts.

## Find the paired comparisons

The ensemble calculations in Sec. V use double precision. For the 8,431 independent pairs, Table IV uses the `refined` rows of `ledger.csv`. Table S6 compares those outcomes with the fixed-energy and zero-energy tests. The [data guide](DATA.md#paired-networks) explains how to select the records, reproduce the paired counts and read the data for Figs. 4, 7 and 8.

## Archive integrity

The SHA-256 digest of `Verification_R1_v3.zip` is `7bf59f6040888dc0e2e2a75585f39fb38911ace7327d9bc4fffd28080a6e154b`. The driver verifies this digest and the 52 entries in `SHA256.txt`.

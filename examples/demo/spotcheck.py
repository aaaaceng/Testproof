"""Mutation spot-check demo: prove hollow tests, then prove the fix.

Applies 5 hand-picked mutants to a scratch copy of pricing.py, runs the
hollow test and the fixed test against each mutant, and reports mutants
killed before vs after. The real pricing.py is never touched.

Run:  python3 spotcheck.py
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
SOURCE = (HERE / "pricing.py").read_text()

MUTANTS = [
    ("return price unchanged",
     "return round(price * (1 - percent / 100), 2)", "return float(price)"),
    ("percent / 10 instead of / 100",
     "percent / 100", "percent / 10"),
    ("delete percent > 100 validation",
     "percent > 100", "percent > 1000"),
    ("delete negative-price validation",
     "price < 0", "price < -999999"),
    ("round to 0 decimals instead of 2",
     ", 2)", ", 0)"),
]


def run_tests(workdir: Path, test_file: str) -> bool:
    """True if the test file passes in workdir."""
    shutil.copy(HERE / test_file, workdir / test_file)
    proc = subprocess.run(
        [sys.executable, "-m", "unittest", test_file[:-3], "-q"],
        cwd=workdir, capture_output=True, text=True,
    )
    return proc.returncode == 0


def main() -> int:
    results = []
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        # Baseline: both test files green on unmodified code.
        (work / "pricing.py").write_text(SOURCE)
        for test_file in ("test_pricing_hollow.py", "test_pricing_fixed.py"):
            assert run_tests(work, test_file), f"baseline red: {test_file}"
        print("baseline: hollow and fixed tests both green on real code\n")

        for name, old, new in MUTANTS:
            assert old in SOURCE, f"mutant anchor missing: {name}"
            (work / "pricing.py").write_text(SOURCE.replace(old, new, 1))
            hollow_green = run_tests(work, "test_pricing_hollow.py")
            fixed_green = run_tests(work, "test_pricing_fixed.py")
            results.append((name, hollow_green, fixed_green))
            print(f"mutant: {name}")
            print(f"  hollow test: {'SURVIVED (still green)' if hollow_green else 'killed'}")
            print(f"  fixed test:  {'SURVIVED (still green)' if fixed_green else 'killed'}")

    before = sum(1 for _, hollow, _ in results if not hollow)
    after = sum(1 for _, _, fixed in results if not fixed)
    print(f"\nmutants killed: {before}/{len(results)} (hollow) -> {after}/{len(results)} (fixed)")
    return 0 if after == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())

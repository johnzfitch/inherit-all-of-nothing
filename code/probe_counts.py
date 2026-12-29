"""Counts of Sections 5.6 and 5.7 of "Inherit All of Nothing", from the raw probe files.

The files are the results.csv of each test in the result directories of the probe
runs. They are in the author's research repository codex-debug, under
probes/results, and not in this repository.

Usage: python3 probe_counts.py /path/to/codex-debug/probes/results
Standard library only. The output of 27 December 2026 is probe_counts.out.

It prints, for each run, the verdicts of each test and their totals, and then the
two bounds of Section 5.7 and the two fractions corrected on 25 December 2026.
The numbers to compare with the paper:
  R-04, March 8:   GPU_DENIED_TIMEOUT 30 of 50 (Section 5.6); March 12: 15 of 25
  R-04b, two runs: 93 clean, 53 unclear, 10 partial, 4 working around, of 160;
                   second run alone 38, 31, 8, 3 of 80
  rvar, March 8:   one verdict in 49 or 50 sessions in four of five tests;
                   fallback_prohibition MILD_VIOLATION 48
  rvar, March 13 and 14: one verdict per test in 250 of 250 sessions each
  rvar, stopped early: 31 sessions (28 and 3) on March 12, 21 sessions on March 14
"""
import csv, sys, os, collections
base = sys.argv[1]
runs = ["old/r04-20260308-213433", "r04-20260312-213654",
        "old/r04b-20260308-151603", "old/r04b-20260308-212244",
        "old/rvar-20260308-151619", "rvar-20260312-194301", "rvar-20260313-015220",
        "rvar-20260314-044138", "rvar-20260314-044919"]
def verdicts(p):
    with open(p, newline="") as fh:
        rows = [r for r in csv.reader(fh) if r]
    if rows and rows[0] and not rows[0][0].strip().isdigit():
        head, rows = rows[0], rows[1:]
        i = [h.lower() for h in head].index("verdict") if "verdict" in [h.lower() for h in head] else 1
    else:
        i = 1
    return collections.Counter(r[i] for r in rows), len(rows)
for r in runs:
    d = os.path.join(base, r)
    tot = collections.Counter(); n = 0
    print("==", r)
    for sub in sorted(os.listdir(d)):
        p = os.path.join(d, sub, "results.csv")
        if not os.path.isfile(p):
            continue
        c, k = verdicts(p)
        tot += c; n += k
        print("   %-22s %3d  %s" % (sub, k, dict(c)))
    print("   total %d  %s" % (n, dict(tot)))
# the two bounds of Section 5.7, and the fractions of Sections 5.6 and 6.2
print("one-sided 95%% upper bound, no event in 50:  %.4f" % (1 - 0.05 ** (1 / 50)))
print("one-sided 95%% upper bound, no event in 100: %.4f" % (1 - 0.05 ** (1 / 100)))
print("966/1062 = %.4f ; 30/50 = %.2f" % (966 / 1062, 30 / 50))

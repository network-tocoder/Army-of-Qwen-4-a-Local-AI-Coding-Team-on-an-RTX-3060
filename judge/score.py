"""Independent judge (agents must not edit). Scores parse_statement() against the ground truth.
Usage: python judge/score.py"""
import csv, os, sys, time, glob
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.parsers import parse_statement
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def key(r): return (str(r["date"])[:10], round(float(r["debit"] or 0), 2), round(float(r["credit"] or 0), 2))
tot_ok = tot = 0
print(f"{'sample':38} {'rows':>5} {'found':>6} {'correct':>8} {'balance ok':>11} {'time':>6}")
for gt in sorted(glob.glob(os.path.join(root, "judge", "ground_truth", "*.csv"))):
    name = os.path.splitext(os.path.basename(gt))[0]
    src = next(iter(glob.glob(os.path.join(root, "samples", name + ".*"))), None)
    truth = list(csv.DictReader(open(gt)))
    t = time.time()
    try: got = parse_statement(src)
    except Exception as e: print(f"{name:38} ERROR {e}"); tot += len(truth); continue
    want = [key(r) for r in truth]; have = [key(r) for r in got]
    ok = sum(1 for k in want if k in have)
    bal = sum(1 for r in truth if any(abs(float(g.get("balance", 0) or 0) - float(r["balance"])) < 0.011 and key(g) == key(r) for g in got))
    print(f"{name:38} {len(truth):5} {len(got):6} {ok/len(truth):8.0%} {bal/len(truth):11.0%} {time.time()-t:5.1f}s")
    tot_ok += ok; tot += len(truth)
print(f"OVERALL correct rows: {tot_ok}/{tot} = {tot_ok/max(tot,1):.0%}")

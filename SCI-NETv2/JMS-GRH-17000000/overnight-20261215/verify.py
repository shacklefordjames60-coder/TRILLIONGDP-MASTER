import csv, json, pathlib, subprocess, sys
root=pathlib.Path(__file__).resolve().parent
start, anchor, block=40_000_000_000,1_711_955_433,100_000_000
data=(root/'blocks.csv').read_bytes()
rows=list(csv.reader(data[:data.rfind(b'\n')+1].decode().splitlines()))
n=int(sys.argv[1]) if len(sys.argv)>1 else len(rows)
if n<1 or n>len(rows): raise SystemExit('requested checkpoint not available')
prev=start
count=anchor
for row in rows[:n]:
    a,b,c=map(int,row)
    if a!=prev or b-a!=block or not 0<=c<=block:
        raise SystemExit('invalid block sequence')
    prev,count=b,count+c
def pi(x): return int(subprocess.check_output([root/'scan','count',str(x)],text=True))
a,b=pi(start),pi(prev)
if (a,b)!=(anchor,count): raise SystemExit(f'endpoint mismatch: {a}, {b}, expected {anchor}, {count}')
print(json.dumps(dict(start_exclusive=start,end_inclusive=prev,blocks=n,block_size=block,anchor_pi=anchor,interval_prime_count=count-anchor,end_pi=count,quotient_agrees_at_both_endpoints=True)))

from pathlib import Path
import json
from collections import Counter
counts=Counter()
for row in json.loads(Path(__file__).with_name('B_verified.json').read_text())['rows']:
    if row['outcome']=='node':continue
    n=row['nminus']
    assert sum(n)%2==0
    w1=[(n[0]+n[i])%2 for i in (1,2)]
    assert row['w1']==w1
    w2=sum((a+a%2)//2 for a in n)%2
    assert w2==sum(a//2 for a in n)%2
    if not any(w1):assert row['w2_orientable']==w2
    counts[any(w1),w2]+=1
    print(row['tag'],w1,w2)
assert counts=={(False,0):16,(True,0):3,(True,1):3}

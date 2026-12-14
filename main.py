from bisect import*
from glob import*
c,= glob('/input/*')
for n in list(open(c))[2::2]:
    a = []
    for n in n.split(): a[bisect(a, int(n) - 1) : bisect(a, int(n) - 1) + 1] = int(n),
    print(len(a), file=open('out'.join(c.split('in')), 'a'))
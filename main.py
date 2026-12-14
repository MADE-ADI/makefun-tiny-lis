import bisect, glob
for s in glob.glob('/input/*'):
    for t in list(open(s))[2::2]:
        p = []
        for t in t.split(): p[bisect.bisect(p, int(t) - 1) : bisect.bisect(p, int(t) - 1) + 1] = int(t),
        print(len(p), file=open('out'.join(s.split('in')), 'a'))
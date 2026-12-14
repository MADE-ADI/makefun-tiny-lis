from bisect import*
from glob import*
c, = glob('/input/*')
for n in list(open(c))[2::2]:
 b = []
 for n in n.split():b[bisect(b,int(n)-1):bisect(b,int(n)-1)+1]=int(n),
 print(len(b), file=open('out'.join(c.split('in')),'a'))
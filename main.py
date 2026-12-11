import bisect,glob
f=glob.glob('/input/*')[0];w=open('/output/'+f[7:-2]+'out','w')
for s in[*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):j=bisect.bisect(d,x-1);d[j:j+1]=x,
 print(len(d),file=w)

import bisect,os
i=os.listdir('/input')[0]
l=map(int,open('/input/'+i).read().split())
f=open('/output/'+i[:-2]+'out','w')
for _ in[0]*next(l):
 t=[]
 for i in map(next,[l]*next(l)):_=bisect.bisect_left(t,i);t[_:_+1]=[i]
 print(len(t),file=f)
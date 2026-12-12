import bisect,os
i,=os.listdir('/input')
l=map(int,open('/input/'+i).read().split())
f=open('/output/'+i[:-3]+'.out','w')
for _ in[0]*next(l):
 t=[]
 for _ in[0]*next(l):_=bisect.bisect_left(t,i:=next(l));t[_:_+1]=i,
 print(len(t),file=f)
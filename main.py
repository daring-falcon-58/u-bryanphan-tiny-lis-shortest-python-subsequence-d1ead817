import bisect,os
a=os.getenv('MAKEFUN_INPUT_DIR')or'/input';i=os.listdir(a)[0];v=[*map(int,open(a+'/'+i).read().split())];f=open(a[:-5]+'output/'+i[:-2]+'out','w');p=1
while v[p:]:
 d=[]
 for x in v[p+1:][:v[p]]:j=bisect.bisect_left(d,x);d[j:j+1]=x,
 p+=v[p]+1;print(len(d),file=f)
import os
g=os.environ.get
a=g('MAKEFUN_INPUT_DIR','/input');b=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(a)[0];it=iter(open(a+'/'+f).read().split());o=[]
for _ in range(int(next(it))):
 r,c=int(next(it)),int(next(it))+1;m='#'.join(next(it)for _ in range(r))
 e=m.index('E');v={m.index('S')};w=set(v);d=0
 while w and e not in v:
  w={q for p in w for q in(p-1,p+1,p-c,p+c)if 0<=q<len(m)and m[q]!='#'}-v
  v|=w;d+=1
 o+=str(d if e in v else-1),
os.makedirs(b,exist_ok=1)
open(b+'/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')

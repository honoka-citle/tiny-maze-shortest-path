import os
G=os.getenv;I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output')
f,=os.listdir(I);t=open(I+'/'+f).read().split();i=1;A=''
while t[i:]:
 R=int(t[i]);i+=2;w=len(t[i])+2;h='#'*(w+1);g=h+'##'.join(t[i:i+R])+h;i+=R
 x=g.index;F={x('S')};e=x('E');V=F;D=0
 while F and e not in F:
  V|=F;F={p+d for p in F for d in(1,-1,w,-w)if g[p+d]!='#'}-V;D+=1
 A+=f'{D*(e in F)or-1}\n'
os.makedirs(O,exist_ok=1)
open(O+'/'+f[:-3]+'.out','w').write(A)

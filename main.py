import os;e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input')
f,=os.listdir(i)
a=open(i+'/'+f).read().split();p=1;o=''
while p<len(a):
 r,c=map(int,a[p:p+2]);w=c+1
 g='#'*w+'#'.join(a[p+2:p+r+2])+'#'*w;p+=r+2
 t=g.find('E');v=q={g.find('S')};d=0
 while q and t not in q:
  q={x+z for x in q for z in(-1,1,-w,w)if g[x+z]!='#'}-v;v|=q;d+=1
 o+=f'{d if t in q else-1}\n'
open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)

import os
z=os.listdir(os.environ.get('MAKEFUN_INPUT_DIR','/input'))[0]
t=open(os.environ.get('MAKEFUN_INPUT_DIR','/input')+'/'+z).read().split()[-1:0:-1];o=''
while t:
 R=int(t.pop());w=int(t.pop())+1;s='#'*w+'#'.join(t.pop()for _ in[0]*R)+'#'*w;e=s.index('E');f=v={s.index('S')};d=0
 while e not in f and f:d+=1;f={y for x in f for y in(x-1,x+1,x-w,x+w)if s[y]>'#'}-v;v|=f
 o+=str(d if e in f else-1)+'\n'
open(os.environ.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+z[:-2]+'out','w').write(o)
import os;E=os.getenv;n,=os.listdir(i:=E('MAKEFUN_INPUT_DIR'));o=open(E('MAKEFUN_OUTPUT_DIR')+'/'+n[:-2]+'out','w');t=open(i+'/'+n).read().split()[1:][::-1];u=t.pop
while t:
 R=int(u());w=int(u())+1;g='#'.join(u()for _ in[0]*R)+'#'*w;s=q={g.index('S')};e=g.index('E');d=0
 while q and e not in q:q={p+v for p in q for v in(1,-1,w,-w)if g[p+v]!='#'}-s;s|=q;d+=1
 print(d*(e in q)or-1,file=o)

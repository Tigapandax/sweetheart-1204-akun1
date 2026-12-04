import os,re
W=lambda s:re.findall(r'\w+',s)
S=lambda s:{w.lower()for w in W(s)if w[2:]}
nm=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
f,=os.listdir('/input')
N,o,H,G=eval(open('/input/'+f,'rb').read()).values()
rc=[];p=''
for h in H:
 if h>'d'and S(G)&S(u:=h[6:]):rc+=nm(u)
 if h<'d':p=h[11:]
m='game hype nap visit vent yay hug safe'.split()[(ord(o[-2])+ord(o[1])+len(o)*4)%8]
r=m+', '+N+'!'+(' i recall '+' '.join(dict.fromkeys(rc))if rc else'')
if W(p.lower())==W(r.lower()):r+=' '+m
j=' '.join(dict.fromkeys(nm(G)));rm=[j]if 0<len(j)<101 else j.split()
open(f'/output/{f[:-2]}out','wb').write(('{"reply":"%s","remember":[%s]}'%(r,','.join('"%s"'%e for e in rm))).encode())

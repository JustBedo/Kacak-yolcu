# Oyuncu modellerinin kareleri:  python3 test/govde.py cikti.jpg [harita] [x,y,z]   önden, yandan, yakından, çömelik
import sys,subprocess
cik=sys.argv[1];har=(sys.argv[2:]+['tashan'])[0];X,Y,Z=map(float,(sys.argv[3] if len(sys.argv)>3 else '32,0,44').split(','))
def s(l,z,h,p,f): return f"(()=>{{kisiler({l});return cek({X},{Y+h},{Z+z},0,{p},960,720,{f})}})()"
def k(tk,dx,yaw,s,ek=''): return f"{{tk:'{tk}',x:{X+dx},y:{Y},z:{Z},yaw:{yaw},s:'{s}',{ek}}}"
P=3.14159
l=[s('['+k('A',-.75,P+.4,'kurt')+','+k('S',.75,P-.35,'pars')+']',2.5,1.4,-.13,65),s('['+k('A',-.75,.4,'serce')+','+k('S',.75,-.7,'kumru','vx:2,vz:-4')+']',2.5,1.4,-.13,65),s('['+k('A',-.38,P+.35,'serce')+','+k('S',.38,P-.25,'kumru')+']',1.25,1.62,-.08,60),s('['+k('A',-.75,1.9,'ari','cuk:1')+','+k('S',.75,-1.6,'kartal','vx:3.5')+']',2.5,1.3,-.13,65)]
subprocess.run(['python3','test/gor.py',har,cik,*l],check=True)

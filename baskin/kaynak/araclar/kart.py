import subprocess,sys
K={'tashan':'33.4,3.2,23.8,0.02,0.06','liman':'44.6,1.75,11.6,-1.42,0.12','metro':'26.5,6.8,22.0,-0.95,-0.2','cati':'37.4,2.0,24.6,0.86,0.04'}
from PIL import Image
for a in (sys.argv[1:] or K):
    subprocess.run(['python3','test/gor.py',a,f'cikti/k_{a}.jpg',K[a]+',74'],check=True);Image.open(f'cikti/k_{a}.jpg').resize((800,450),Image.LANCZOS).save(f'varlik/k_{a}.webp',quality=84,method=6)

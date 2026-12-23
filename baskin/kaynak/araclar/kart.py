import subprocess,sys
K={'tashan':'33.4,3.2,23.8,0.02,0.06','liman':'44.6,1.75,11.6,-1.42,0.12','metro':'26.5,6.8,22.0,-0.95,-0.2','cati':'37.4,2.0,24.6,0.86,0.04','kapadokya':'30,2.0,41,-0.42,0.10','gokdelen':'2,3.9,18,1.32,-0.42','yayla':'36,1.8,40,0.05,0.03','santral':'41,5.3,11,3.35,-0.22','hamam':'14.3,1.8,15,-1.57,0.2','kale':'1.7,1.9,10,-1.57,0.07'}
from PIL import Image
for a in (sys.argv[1:] or K):
    subprocess.run(['python3','test/gor.py',a,f'cikti/k_{a}.jpg',K[a]+',74'],check=True);Image.open(f'cikti/k_{a}.jpg').resize((800,450),Image.LANCZOS).save(f'varlik/k_{a}.webp',quality=84,method=6)

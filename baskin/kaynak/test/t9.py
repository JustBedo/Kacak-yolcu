# Ekran boyları: menü, lobi, ayarlar, tuşlar, telefon uyarısı
exec(open('test/oyna.py').read())
from PIL import Image
import io
def cek(g): return Image.open(io.BytesIO(g.screenshot())).convert('RGB')
im=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=ARG)
    for w,h in((1920,1080),(1280,620)):
        a=sayfa(b,'A',w=w,h=h);time.sleep(.5);im.append(cek(a));a.click('#bTus');time.sleep(.2);im.append(cek(a));a.click('#bTuK');a.click('#bAyar');time.sleep(.2);im.append(cek(a));a.click('#bAyK');a.fill('#ad','Bedo');a.evaluate("B.agli=true");a.click('#bTek');a.wait_for_selector('#lobi:not([hidden])');time.sleep(.8);im.append(cek(a));a.context.close()
    c=b.new_context(**p.devices['iPhone 13']);g=c.new_page();g.goto(URL+'#ABC234');time.sleep(3);tel=cek(g);print('tel',g.evaluate("B.ek"),tel.size);b.close()
W=800;s=Image.new('RGB',(W*2,2400));y=0
for i in range(0,8,2):
    r=[x.resize((W,int(x.height*W/x.width)),Image.LANCZOS) for x in im[i:i+2]];s.paste(r[0],(0,y));s.paste(r[1],(W,y));y+=r[0].height
s.crop((0,0,W*2,y)).save('cikti/s9.jpg',quality=88);tel.resize((390,int(tel.height*390/tel.width))).save('cikti/s9t.jpg');print('hatalar',HATA)

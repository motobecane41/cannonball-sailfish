from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
def font(n):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
def assets(name):
    im=Image.new('RGB',(960,96));d=ImageDraw.Draw(im)
    for i,t in enumerate(['◀','▶','▲','▼','OK','II','+1','GO','×','↵']):
        d.text((48+i*96,46),t,font=font(31 if len(t)>1 else 42),anchor='mm',fill='white')
    im.save('pad.bmp')
    for n in (86,108,128,172):
        p=Path('icons')/f'{n}x{n}';p.mkdir(parents=True,exist_ok=True)
        im=Image.new('RGBA',(344,344));d=ImageDraw.Draw(im)
        d.rounded_rectangle((0,0,343,343),72,'#151931')
        if name=='cannonball':
            im=Image.open('icons/Outrun.png').convert('RGBA')
        else:
            for j,row in enumerate(['1000001','0111110','1101011','1111111','0101010','1000001']):
                for i,c in enumerate(row):
                    if c=='1':d.rectangle((61+i*32,42+j*30,90+i*32,69+j*30),fill='#61faba')
            d.text((172,266),'INVADERS',font=font(42),anchor='mm',fill='white')
        im.resize((n,n),Image.Resampling.LANCZOS).save(p/(name+'.png'))
if __name__=='__main__':assets(Path.cwd().name.removesuffix('-sailfish'))
im=Image.new('RGB',(1200,600),'#10162a');d=ImageDraw.Draw(im)
for y,t,n,c in [(100,'CANNONBALL',76,'#ffb04d'),(220,'ROM absentes ou incomplètes',42,'white'),(302,'Ajoute tes fichiers OutRun Revision B décompressés dans',30,'white'),(364,'~/.local/share/org.cannonball/cannonball/roms/',34,'#64eeef'),(432,'Liste attendue dans /usr/share/cannonball/roms.txt',26,'white'),(530,'Toucher pour fermer',27,'#f893ad')]:
    d.text((600,y),t,font=font(n),anchor='mm',fill=c)
im.save('aide.bmp')

import sys; sys.path.insert(0,'/home/claude/ci')
from playwright.sync_api import sync_playwright
OL='#606637';OE='#3F4424';CR='#F4EDE0';TE='#B65A34';W='#fff'
F=''.join(f"@font-face{{font-family:'{a}';src:url(fonts/{b});font-weight:{w};font-style:{s}}}" for a,b,w,s in[
('M','montserrat-latin-700-normal.woff2',700,'normal'),('M','montserrat-latin-800-normal.woff2',800,'normal'),('M','montserrat-latin-900-normal.woff2',900,'normal'),('P','playfair-display-latin-700-italic.woff2',700,'italic')])
def t(x,z,c,w=700,lh=1.22,s=''): return f'<div style="font:{w} {z}px/{lh} M;color:{c};{s}">{x}</div>'
B=[('Livros para venda','#123B66','Livros &amp; Patinhas','Projeto do Páginas Solidárias. 100% da renda vai para ONGs e protetores de animais em situação de abandono.'),
('Livros em bom estado',OL,'Bibliotecas comunitárias','Como a Biblioteca BECEI, em Paraisópolis, nossa parceira.'),
('Livros infantis','#A9701B','Hospital Infantil<br>Darcy Vargas','Lá montamos o Cantinho da Leitura Páginas Solidárias.'),
('Livros em inglês','#B23A2E','Cultura Inglesa<br>de Paraisópolis','Projeto 100% social.'),
('Livros em coreano','#6B4A72','Associação Cristã<br>do Brás',''),
('Danificados e apostilas usadas','#2F7351','Reciclagem responsável','Com a Tramah Sustentabilidade, viram papel novo.')]
X=[50,560];CW=470;Y0=395;H=[244,212,182];G=18
h='';ln='';y=Y0
for r in range(3):
    for c in range(2):
        k,cor,d,e=B[r*2+c];x=X[c]
        h+=f'<div style="position:absolute;left:{x}px;top:{y}px;width:{CW}px;height:{H[r]}px;background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 4px 14px rgba(63,68,36,.13)"><div style="background:{cor};padding:11px 22px">{t(k,26,W,800)}</div><div style="padding:14px 22px 0">{t(d,31,cor,900,1.12)}{t(e,24.5,OE,700,1.27,"margin-top:8px")}</div></div>'
    ln+=f'<div style="position:absolute;left:516px;width:48px;top:{y+24}px;height:5px;background:{OL}"></div>'
    y+=H[r]+G
ya=y
trunk=f'<div style="position:absolute;left:537px;width:6px;top:350px;height:{ya-350+10}px;background:{OL}"></div>'
pil=''.join(f'<span style="border:3px solid rgba(255,255,255,.55);border-radius:99px;padding:9px 20px;font:800 25px M;color:#fff;white-space:nowrap">{p}</span>' for p in('Educação','Solidariedade','Sustentabilidade','Causa animal'))
H_=f'''<meta charset=utf-8><style>{F}*{{margin:0;box-sizing:border-box}}</style><div id=o style="position:relative;width:1080px;height:1350px;background:{CR};overflow:hidden">
<div style="position:absolute;left:50px;right:50px;top:24px;text-align:center">{t("O que é o",42,OL,800,1.1)}{t("Páginas Solidárias?",78,OE,900,1.08,"letter-spacing:-2px")}{t("Um projeto social que recebe livros doados,<br>higieniza e dá um destino para cada um.",30,TE,700,1.25,"margin-top:8px;text-wrap:balance")}</div>
{trunk}{ln}
<div style="position:absolute;left:190px;width:700px;top:259px;height:110px;background:{OL};border-radius:22px;display:flex;align-items:center;justify-content:center;gap:24px"><img src="icone-branco.png" style="height:76px">{t("Para onde vai cada livro?",37,W,900,1.15,"white-space:nowrap")}</div>
{h}
<div style="position:absolute;left:50px;width:980px;top:{ya}px;height:96px;background:{TE};border-radius:18px;display:flex;align-items:center;gap:26px;padding:0 26px">{t("E também<br>fazemos ações",29,W,900,1.12,"white-space:nowrap")}<div style="width:3px;height:58px;background:rgba(255,255,255,.5)"></div>{t("No Hospital da Mulher, levamos livros de colorir e passatempos para quem está em tratamento.",25,W,700,1.25)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:152px;background:{OE};text-align:center;padding-top:16px"><div style="font:italic 700 45px/1.2 P;color:#F3C9A8;white-space:nowrap">Onde tem página, tem Páginas Solidárias.</div><div style="display:flex;justify-content:center;gap:14px;margin-top:13px">{pil}</div></div></div>'''
print(ya+96,1350-152)
open('orgB.html','w').write(H_)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);g.goto('file:///home/claude/org/orgB.html');g.evaluate('document.fonts.ready');g.wait_for_timeout(400);g.locator('#o').screenshot(path='orgB2x.png')
import cv2
i=cv2.imread('orgB2x.png');cv2.imwrite('ORG-B.jpg',cv2.resize(i,(1080,1350),interpolation=cv2.INTER_AREA),[1,95])

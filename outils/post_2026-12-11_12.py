import os,sys
from playwright.sync_api import sync_playwright
from PIL import Image
F='/home/claude/clearinsure-media/outils/node_modules/@fontsource-variable/dm-sans/files'
OUT='/home/claude/clearinsure-media/media'
CSS=f"""@font-face{{font-family:'DM Sans';font-weight:100 1000;src:url(file://{F}/dm-sans-latin-wght-normal.woff2);unicode-range:U+0000-00FF,U+0152-0153,U+2000-206F,U+20AC,U+2212}}
@font-face{{font-family:'DM Sans';font-weight:100 1000;src:url(file://{F}/dm-sans-latin-ext-wght-normal.woff2);unicode-range:U+0100-02BA,U+1E00-1EFF}}
*{{box-sizing:border-box}}body{{margin:0;background:#0a111f}}
.v{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:'DM Sans',sans-serif;color:#f6f7f9;background:#0a111f}}
.sc{{position:absolute;inset:0;padding:180px 80px 150px;display:flex;flex-direction:column;justify-content:center;gap:44px}}
.pill{{align-self:flex-start;color:#0a111f;font-weight:800;font-size:34px;letter-spacing:2px;padding:14px 30px;border-radius:999px}}
.big{{font-weight:800;font-size:116px;line-height:1.02;letter-spacing:-0.03em}}
.h{{font-weight:800;font-size:84px;line-height:1.06;letter-spacing:-0.02em}}
.p{{font-size:44px;line-height:1.3;color:#c9d3dc}}
.row{{display:flex;align-items:center;gap:28px;background:#16213a;border:2px solid #24324f;border-radius:30px;padding:24px 36px}}
.row .ic{{font-size:66px;flex:none}} .row .t{{font-weight:800;font-size:50px;line-height:1.12}} .row .s{{font-size:38px;color:#9aa6b2;margin-top:6px;line-height:1.25}}
.foot{{position:absolute;left:80px;right:80px;bottom:56px;font-size:24px;line-height:1.45;color:#8a96a3}}
.logo{{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:18px}}
.free{{position:absolute;right:80px;top:82px;background:#12a982;color:#fff;font-weight:800;font-size:28px;padding:12px 24px;border-radius:999px;white-space:nowrap}}
.pg{{position:absolute;right:80px;bottom:52px;font-weight:800;color:#7fa2ff;font-size:30px}}
.f.sc{{gap:30px;padding-top:200px;padding-bottom:140px}} .f .row{{padding:20px 32px}} .f .t{{font-size:46px}} .f .s{{font-size:35px}}
.cta{{align-self:flex-start;background:linear-gradient(90deg,#2f6bff,#19c99a);color:#fff;font-weight:800;font-size:38px;padding:20px 36px;border-radius:999px}}
"""
LOGO='''<div class="logo"><svg width="80" height="80" viewBox="0 0 64 64"><path d="M32 4 L55 12.5 V30 C55 45 45.5 55.5 32 60 C18.5 55.5 9 45 9 30 V12.5 Z" fill="none" stroke="#2f6bff" stroke-width="5.5" stroke-linejoin="round"/><path d="M21.5 18.5 H35 L42.5 26 V46 H21.5 Z" fill="none" stroke="#19c99a" stroke-width="4.5" stroke-linejoin="round"/><path d="M27 33.5 L30.8 37.3 L37.5 30" fill="none" stroke="#19c99a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg><span style="font-weight:800;font-size:56px;letter-spacing:-0.02em"><span style="color:#7fa2ff">Clear</span><span style="color:#12a982">Insure</span></span></div><div class="free">100&#8239;% gratuit</div>'''
LEG='Information générale, pas un conseil en assurance.'
def page(inner,halo,foot,pg='',cls=''):
    return f'<div class="v" style="background:radial-gradient(1100px 800px at 85% 15%,{halo},#0a111f 70%)">{LOGO}<div class="sc {cls}">{inner}</div><div class="foot">{foot}</div>{f"<div class=pg>{pg}</div>" if pg else ""}</div>'
NB=lambda s:s.replace(' ?','&#8239;?').replace(' :','&#160;:').replace(' !','&#8239;!').replace('100 %','100&#8239;%')

# ---------- Vendredi 11/12 : post objets de valeur ----------
S1='Source : service-public.gouv.fr (F769) ; Médiateur de l’assurance.<br>'+LEG
ven=[page(NB('''<div class="pill" style="background:#ffb23f">🔎 DANS TON CONTRAT</div>
<div class="big" style="font-size:96px">Tes bijoux sont assurés… <span style="color:#ffb23f">jusqu’à combien ?</span></div>
<div class="row"><div class="ic">💍</div><div><div class="t">Souvent un plafond à part</div><div class="s">Ton capital mobilier ne vaut pas pour tout.</div></div></div>
<div class="row" style="border-color:#ff5a5f"><div class="ic">⚠️</div><div><div class="t" style="color:#ff8a8d">Aucun montant prévu pour eux ?</div><div class="s">Ils pourraient ne pas être couverts.</div></div></div>
<div class="row" style="border-color:#12a982"><div class="ic">✅</div><div><div class="t" style="color:#3fe0b0">Ton réflexe</div><div class="s">Vérifie leur plafond. Garde factures et photos.</div></div></div>'''),'#3a2a0a',S1,'',cls='f')]

# ---------- Samedi 12/12 : carrousel vrai ou faux ----------
S2='Source : service-public.gouv.fr (F31321, F1349) ; ANIL.<br>'+LEG
sam=[
page(NB('''<div class="pill" style="background:#7fa2ff;margin-top:40px">🤔 VRAI OU FAUX ?</div>
<div class="big" style="font-size:124px">L’assurance habitation est <span style="color:#7fa2ff">obligatoire</span> pour tout le monde.</div>
<div class="p" style="font-size:52px">Réponds dans ta tête, puis fais défiler.</div>
<div class="cta">Fais défiler →</div>'''),'#10264a',LEG,'1/5'),
page(NB('''<div class="pill" style="background:#ff8a8d">🔑 TU ES LOCATAIRE</div>
<div class="big" style="color:#ff8a8d;font-size:136px">OBLIGATOIRE</div>
<div class="h">Au minimum : les risques locatifs.</div>
<div class="row"><div class="ic">🔥</div><div class="t" style="font-size:46px">Incendie, explosion, dégât des eaux causés au logement.</div></div>'''),'#3a1020',S2,'2/5'),
page(NB('''<div class="pill" style="background:#ffb23f">🏢 PROPRIÉTAIRE EN COPROPRIÉTÉ</div>
<div class="big" style="color:#ffb23f;font-size:130px">Au moins la responsabilité civile.</div>
<div class="row"><div class="ic">🏠</div><div class="t" style="font-size:50px">Même si c’est ton appart et que tu y habites.</div></div>'''),'#3a2a0a',S2,'3/5'),
page(NB('''<div class="pill" style="background:#3fe0b0">🏡 PROPRIÉTAIRE OCCUPANT, HORS COPRO</div>
<div class="big" style="color:#3fe0b0;font-size:150px">Pas obligatoire</div>
<div class="h">… mais vivement recommandée.</div>
<div class="row"><div class="ic">💧</div><div class="t" style="font-size:48px">Le dégât des eaux, lui, ne demande pas si tu es proprio 😅</div></div>'''),'#0a3a2c',S2,'4/5'),
page(NB('''<div class="pill" style="background:#7fa2ff">✅ VERDICT</div>
<div class="big"><span style="color:#ff8a8d">FAUX</span>… mais presque tout le monde a intérêt à être assuré.</div>
<div class="row" style="border-color:#12a982"><div class="ic">📲</div><div><div class="t">Bientôt, l’appli ClearInsure</div><div class="s">100 % gratuit. Ça ne te coûte rien : ça t’aide à mieux te protéger.</div></div></div>
<div class="cta">Abonne-toi 🔔 · Like · Partage</div>'''),'#10264a',S2,'5/5'),
]
jobs=[('2026-12-11','11-12-Post-objets-de-valeur',ven),('2026-12-12','12-12-Carrousel-vrai-ou-faux-assurance-obligatoire',sam)]
tmp=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
    for d,name,ps in jobs:
        os.makedirs(f'{OUT}/{d}',exist_ok=True)
        for k,h in enumerate(ps,1):
            open(f'{tmp}/s.html','w',encoding='utf-8').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{h}</body></html>')
            pg.goto(f'file://{tmp}/s.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
            pg.screenshot(path=f'{tmp}/t.png',clip={'x':0,'y':0,'width':1080,'height':1350})
            fn=f'{OUT}/{d}/{name}.jpg' if len(ps)==1 else f'{OUT}/{d}/{name}-{k:02d}.jpg'
            Image.open(f'{tmp}/t.png').convert('RGB').save(fn,'JPEG',quality=92); print(fn)
    b.close()

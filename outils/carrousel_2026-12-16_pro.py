# Carrousel PRO vrai ou faux (16/12) + story vrai ou faux lunettes, au STANDARD. Reprend le gabarit de post_2026-12-11_12.py.
import os,sys
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'post_2026-12-11_12.py'),encoding='utf-8').read()
exec(src.split('# ---------- Vendredi')[0])
R,G,B,O='#ff8a8d','#3fe0b0','#7fa2ff','#ffb23f'
CSS+=""".sc{padding-top:190px;padding-bottom:160px;gap:38px}.q{font-weight:800;font-size:74px;line-height:1.1;letter-spacing:-0.02em}
.stamp{align-self:flex-start;border:12px solid;font-weight:900;font-size:190px;line-height:.95;letter-spacing:-0.03em;padding:14px 44px 20px;border-radius:32px;transform:rotate(-4deg);margin:14px 0}
.row .t{font-size:48px}.row .s{font-size:40px;color:#b4bfca}.foot{padding-right:110px}
"""
def st(t,c): return f'<div class="stamp" style="color:{c};border-color:{c}">{t}</div>'
def row(ic,t,s='',bc='#24324f'): return f'<div class="row" style="border-color:{bc}"><div class="ic">{ic}</div><div><div class="t">{t}</div>'+(f'<div class="s">{s}</div>' if s else '')+'</div></div>'
def pill(t,c): return f'<div class="pill" style="background:{c}">{t}</div>'
SP='Source : entreprendre.service-public.gouv.fr (F23667, 07/07/2026).<br>'+LEG
S3='Sources : Matmut Pro ; entreprendre.service-public.gouv.fr (F23667).<br>'+LEG
S4='Sources : Code des assurances, art. L241-1 et L243-2 ; INC, 22/12/2025.<br>'+LEG
N='#'
ps=[
page(NB(pill('💼 PRO · VRAI OU FAUX ?',B)+f'''<div class="big" style="font-size:150px">Tu es à ton compte ?</div>
<div class="h" style="font-size:88px"><span style="color:{R}">4 phrases</span> sur ton assurance. Combien de pièges ?</div>
<div class="p" style="font-size:48px">Note tes réponses avant de défiler.</div><div class="cta">Fais défiler →</div>'''),'#10264a',LEG,'1/6'),
page(NB(pill('1 · RC PRO',R)+'<div class="q">« La RC pro est obligatoire pour tous les&nbsp;pros. »</div>'+st('FAUX',R)+row('👩‍⚕️','Elle l’est pour certaines activités','Exemples : avocat, infirmier.')),'#3a1020',SP,'2/6'),
page(NB(pill('2 · DÉGÂT DES EAUX',R)+'<div class="q">« Mon ordi a pris l’eau&nbsp;? <br>Ma RC pro rembourse.&nbsp;»</div>'+st('FAUX',R)+row('💦','Elle paie les dégâts que tu causes aux&nbsp;autres','Ton matériel : vois plutôt la multirisque&nbsp;pro.')),'#3a1020',S3,'3/6'),
page(NB(pill('3 · BÂTIMENT',G)+'<div class="q">« La décennale est obligatoire pour certains&nbsp;travaux. »</div>'+st('VRAI',G)+row('🧾','Ton attestation se joint à tes devis et factures','C’est la loi.','#12a982')),'#0a3a2c',S4,'4/6'),
page(NB(pill('4 · MICRO-ENTREPRENEUR',R)+'<div class="q">« En micro, zéro assurance&nbsp;obligatoire. »</div>'+st('FAUX',R)+row('🚗','Ton véhicule pro : à&nbsp;assurer','')+row('🏪','Local pro loué : à&nbsp;assurer')),'#3a1020',SP,'5/6'),
page(NB(pill('✅ TON SCORE SUR 4 ?',B)+f'''<div class="big" style="font-size:86px">Tu ne sais pas<br>ce que couvre<br><span style="color:{B}">ton&nbsp;contrat&nbsp;pro&#8239;?</span></div>
<div class="row" style="border-color:#12a982"><div class="ic">📲</div><div><div class="t">Bientôt, l’appli ClearInsure</div><div class="s">Tu ajoutes ton contrat, tu vois en clair ce qui est couvert.</div></div></div>
<div><div class="big" style="font-size:84px;color:{G}">100 % gratuit</div><div class="p" style="margin-top:14px;font-size:40px">Pour aider les assurés. Ça ne te coûte rien : ça t’aide à mieux te protéger.</div></div>
<div class="cta">Abonne-toi 🔔 · Like ❤️ · Partage</div>'''),'#10264a',LEG,'6/6'),
]
def story(box): return f'''<div class="v" style="height:1920px;background:radial-gradient(1200px 1000px at 80% 20%,#10264a,#0a111f 70%)"><style>.logo{{top:150px}}.free{{top:160px}}</style>{LOGO}
<div class="sc" style="padding:290px 80px 280px;justify-content:space-between;gap:30px">
{pill('👓 VRAI OU FAUX&#8239;? · SANTÉ',B)}
<div><div class="h" style="font-size:88px">«&#160;Avec une mutuelle, je peux avoir des lunettes&#160;à</div><div class="big" style="font-size:270px;color:{B};line-height:1.05">0&#160;€&#160;<span style="font-size:88px;color:#f6f7f9">»</span></div></div>
<div style="height:440px;flex:none;border-radius:36px;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:700;color:#3b4a66;{'border:4px dashed #24324f' if box else ''}">{'(ton sticker quiz ici)' if box else ''}</div>
<div><div class="h" style="font-size:62px">Réponse en story demain 👀</div><div class="p" style="font-size:40px;margin-top:12px">Active la cloche 🔔 pour ne pas la rater.</div></div></div>
<div class="foot" style="bottom:200px">{LEG}</div></div>'''
D=f'{OUT}/2026-12-16'; os.makedirs(D,exist_ok=True); tmp=sys.argv[1]
jobs=[(h,1350,f'{D}/16-12-Carrousel-pro-vrai-ou-faux-{k:02d}.jpg') for k,h in enumerate(ps,1)]
jobs+=[(story(0),1920,f'{D}/16-12-Story-vrai-ou-faux-lunettes.jpg'),(story(1),1920,f'{tmp}/story_apercu.jpg')]
with sync_playwright() as p:
    b=p.chromium.launch()
    for h,H,fn in jobs:
        pg=b.new_page(viewport={'width':1080,'height':H},device_scale_factor=1)
        open(f'{tmp}/s.html','w',encoding='utf-8').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{h}</body></html>')
        pg.goto(f'file://{tmp}/s.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{tmp}/t.png'); pg.close()
        Image.open(f'{tmp}/t.png').convert('RGB').save(fn,'JPEG',quality=92); print(fn)
    b.close()

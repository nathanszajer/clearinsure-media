# Carrousel EMPRUNTEUR perte d'emploi (21/12), au STANDARD. Gabarit de post_2026-12-11_12.py + helpers du carrousel pro.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
S='Source&nbsp;: service-public.gouv.fr, fiche F21129 (vérifiée le 9 octobre 2026).<br>'+LEG
CSS+='.sc{gap:32px}.ab{display:flex;align-items:center;gap:30px;background:#16213a;border:3px solid;border-radius:30px;padding:24px 38px;font-weight:800;font-size:56px}.ab b{font-size:84px;line-height:1}'
ps=[
page(NB(pill('🏠 PRÊT IMMOBILIER',B)+f'''<div class="big" style="font-size:136px">Tu perds<br>ton emploi.</div>
<div class="h" style="font-size:92px;color:{R}">Qui paie ton&nbsp;crédit ?</div>
<div class="ab" style="border-color:{B}"><b style="color:{B}">A</b>Ton assurance de prêt</div><div class="ab" style="border-color:{R}"><b style="color:{R}">B</b>Toi</div>
<div class="cta">Fais défiler →</div>'''),'#3a1020',LEG,'1/6'),
page(NB(pill('🔎 LA GARANTIE À CHERCHER',B)+f'''<div class="h" style="font-size:84px">Tout dépend d’une&nbsp;garantie :</div>
<div class="big" style="font-size:150px;color:{B}">«&nbsp;perte<br>d’emploi&nbsp;»</div>'''+row('⚠️','Elle est facultative','Elle n’est peut-être pas dans ton&nbsp;contrat.','#ff8a8d')),'#10264a',S,'2/6'),
page(NB(pill('🚫 LES PIÈGES',R)+f'''<div class="h" style="font-size:74px">La garantie vise en général le&nbsp;<span style="color:{G}">licenciement</span> d’un salarié en&nbsp;CDI.</div>
<div class="p" style="font-size:48px;font-weight:700;color:{R}">Peuvent être exclus :</div>'''+row('✍️','La démission')+row('🤝','La rupture conventionnelle')+row('📄','Le licenciement pour&nbsp;faute')),'#3a1020',S,'3/6'),
page(NB(pill('⏱️ LE PIÈGE DES DÉLAIS',R)+f'''<div class="h" style="font-size:84px">2 périodes où tu&nbsp;peux toucher</div><div class="big" style="font-size:210px;color:{R};line-height:.95">0&nbsp;€</div>'''
+row('🖊️','La carence','Les premiers mois après la signature du&nbsp;contrat.')+row('📆','La franchise','Juste après la perte de ton&nbsp;emploi.')),'#3a1020',S,'4/6'),
page(NB(pill('🧮 EXEMPLE',O)+f'''<div class="h" style="font-size:76px">Mensualité : 900&nbsp;€.<br>Garantie à 60&nbsp;%.</div>
<div><div class="p" style="font-size:48px">L’assurance paie</div><div class="big" style="font-size:130px;color:{G}">540&nbsp;€</div></div>
<div><div class="p" style="font-size:48px">Il te reste, chaque mois</div><div class="big" style="font-size:200px;color:{R};line-height:.95">360&nbsp;€</div></div>
<div class="p" style="font-size:40px">La durée peut aussi être limitée.</div>'''),'#3a2408','Exemple : les montants changent d’un contrat à l’autre.<br>'+S.replace('<br>',' ').replace(LEG,'')+'<br>'+LEG,'5/6'),
page(NB(pill('✅ TON RÉFLEXE',G)+f'''<div class="big" style="font-size:80px">Tu ne sais pas si <span style="color:{B}">ton&nbsp;contrat</span> te&nbsp;couvre ?</div>
<div class="p" style="font-size:42px">Cherche « perte d’emploi » dans ton&nbsp;contrat.</div>'''
+row('📲','Bientôt, l’appli ClearInsure','Tu ajoutes ton contrat, tu vois en clair ce qui est&nbsp;couvert.','#12a982')
+f'''<div><div class="big" style="font-size:84px;color:{G}">100 % gratuit</div><div class="p" style="margin-top:14px;font-size:40px">Pour aider les assurés. Ça ne te coûte rien :<br>ça t’aide à mieux te&nbsp;protéger.</div></div>
<div class="cta">Abonne-toi 🔔 · Like ❤️ · Partage</div>'''),'#0a3a2c',LEG,'6/6'),
]
D=f'{OUT}/2026-12-21'; os.makedirs(D,exist_ok=True); tmp=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,h in enumerate(ps,1):
        pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
        open(f'{tmp}/s.html','w',encoding='utf-8').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{h}</body></html>')
        pg.goto(f'file://{tmp}/s.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        print(k,pg.evaluate("(()=>{const c=[...document.querySelector('.sc').children].map(e=>e.getBoundingClientRect());return [c[0].top,c.at(-1).bottom,document.querySelector('.foot').getBoundingClientRect().top]})()"))
        pg.screenshot(path=f'{tmp}/t.png'); pg.close()
        Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/21-12-Carrousel-perte-emploi-pret-{k:02d}.jpg','JPEG',quality=92)
    b.close()

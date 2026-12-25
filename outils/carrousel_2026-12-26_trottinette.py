# Carrousel « Vrai ou faux » trottinette électrique (sam. 26/12), au STANDARD. Même gabarit que carrousel_2026-12-21_perte_emploi.py.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
SA='Source&nbsp;: service-public.gouv.fr, fiche F2697 (vérifiée le 13/11/2025).<br>'+LEG
SB='Source&nbsp;: service-public.gouv.fr, fiche F308 (vérifiée le 11/08/2026).<br>'+LEG
ps=[
page(NB(pill('🎅 SOUS LE SAPIN',O)+f'''<div class="big" style="font-size:118px">Une trottinette électrique à&nbsp;Noël 🛴</div>
<div class="pill" style="background:{B};font-size:44px">🤔 VRAI OU FAUX ?</div>
<div class="h" style="font-size:80px">Ton assurance habitation la couvre <span style="color:{B}">forcément</span>.</div>
<div class="cta">Fais défiler →</div>'''),'#3a2408',LEG,'1/4'),
page(NB('<div style="height:10px"></div>'+st('FAUX',R)+f'''<div class="h" style="font-size:78px">Ton assurance habitation ne la couvre <span style="color:{R}">pas toujours</span>.</div>'''.replace('font-size:78px','font-size:72px')
+row('⚖️','Assurance obligatoire','Une responsabilité civile, même à 25&nbsp;km/h&nbsp;max.')
+row('🧩','Pas prévue au contrat ?','Il faut une extension ou une assurance spécifique.',R)),'#3a1020',SA,'2/4',cls='f'),
page(NB(pill('🚦 LES RÈGLES',B)+f'''<div class="h" style="font-size:84px">Avant le 1<sup>er</sup>&nbsp;trajet :</div>'''
+row('🎂','14 ans minimum')+row('💨','25 km/h maximum')+row('🚫','Pas sur le trottoir','Sauf autorisation du&nbsp;maire.')
+row('👤','Une seule personne','Sinon, amende de 135&nbsp;€.',R)),'#10264a',SB,'3/4'),
page(NB(pill('✅ TON RÉFLEXE',G)+f'''<div class="big" style="font-size:72px">Cherche «&nbsp;<span style="color:{B}">EDPM</span>&nbsp;» ou «&nbsp;<span style="color:{B}">trottinette</span>&nbsp;» dans ton&nbsp;contrat.</div>
<div class="p" style="font-size:42px">Rien ? Demande à ton assureur avant de&nbsp;rouler.</div>'''
+row('📲','Bientôt, l’appli ClearInsure','Tu ajoutes ton contrat, tu vois en clair ce qui est&nbsp;couvert.','#12a982')
+f'''<div><div class="big" style="font-size:84px;color:{G}">100 % gratuit</div><div class="p" style="margin-top:14px;font-size:40px">Pour aider les assurés. Ça ne te coûte rien :<br>ça t’aide à mieux te&nbsp;protéger.</div></div>
<div class="cta">Abonne-toi 🔔 · Like ❤️ · Partage</div>'''),'#0a3a2c',LEG,'4/4',cls='f'),
]
D=f'{OUT}/2026-12-26'; os.makedirs(D,exist_ok=True); tmp=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,h in enumerate(ps,1):
        pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
        open(f'{tmp}/s.html','w',encoding='utf-8').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{h}</body></html>')
        pg.goto(f'file://{tmp}/s.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        print(k,pg.evaluate("(()=>{const c=[...document.querySelector('.sc').children].map(e=>e.getBoundingClientRect());return [c[0].top,c.at(-1).bottom,document.querySelector('.foot').getBoundingClientRect().top]})()"))
        pg.screenshot(path=f'{tmp}/t.png'); pg.close()
        Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/26-12-Carrousel-vrai-ou-faux-trottinette-{k:02d}.jpg','JPEG',quality=92)
    b.close()

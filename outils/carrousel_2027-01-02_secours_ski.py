# Carrousel « Chute au ski : les secours peuvent t'être facturés » (sam. 02/01/2027), au STANDARD, sur le modèle du carrousel cambriolage du 26/12. Émotion : frisson + solution.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
SL='Source&nbsp;: Code général des collectivités territoriales, art. L2331-4 et R2321-6 ; réponse ministérielle, JO Sénat du 05/06/2025.<br>'+LEG
N=5
ps=[
page(NB(pill('⛷️ VACANCES AU SKI',B)+f'''<div class="big" style="font-size:118px">Tu chutes sur la&nbsp;piste.</div>
<div class="h" style="font-size:80px">Les pisteurs te redescendent en&nbsp;traîneau&nbsp;🛷</div>
<div class="big" style="font-size:100px;color:{R}">Et après, tu reçois la&nbsp;facture&nbsp;?</div>
<div class="cta">Fais défiler →</div>'''),'#10264a',LEG,f'1/{N}'),
page(NB(pill('⚠️ CE QUE DIT LA LOI',R)+st('PAYANT',R)+f'''<div class="h" style="font-size:70px">Sur les pistes, les secours peuvent t’être&nbsp;facturés.</div>'''
+row('🏔️','Ski alpin et ski de fond','Les 2 activités prévues par la&nbsp;loi.',R)
+row('🏛️','C’est la commune qui décide','Elle doit l’afficher au&nbsp;public.',R)),'#3a1020',SL,f'2/{N}',cls='f'),
page(NB(pill('🔎 AVANT DE CHAUSSER TES SKIS',O)+f'''<div class="big" style="font-size:104px">Qui paierait ta facture&nbsp;<span style="color:{O}">à&nbsp;toi</span>&nbsp;?</div>'''
+row('💳','Ta carte bancaire ?','Certaines incluent une assurance. Pas&nbsp;toutes.')
+row('🎫','L’assurance proposée avec ton&nbsp;forfait ?','En option : vérifie si tu l’as&nbsp;prise.')
+row('📄','Ton contrat à toi ?','Assistance, accidents… Ça dépend des&nbsp;garanties.')),'#3a2408',LEG,f'3/{N}',cls='f'),
page(NB(pill('✅ LE BON RÉFLEXE',G)+f'''<div class="big" style="font-size:150px;color:{G};line-height:.95">Vérifie avant de&nbsp;partir.</div>'''
+row('📖','Lis les conditions','Ce qui est couvert, les plafonds, la&nbsp;franchise.')
+row('🧾','Garde la facture des&nbsp;secours','Tu en auras besoin pour te faire&nbsp;rembourser.',G)),'#0a3a2c',LEG,f'4/{N}',cls='f'),
page(NB(pill('✅ LA SOLUTION',G)+f'''<div class="big" style="font-size:80px">Sache <span style="color:{G}">avant la piste</span> ce que ton contrat&nbsp;couvre.</div>'''
+row('📲','Bientôt, l’appli ClearInsure','Tu ajoutes ton contrat : tu vois en clair ce qu’il&nbsp;couvre.','#12a982')
+row('🤝','Un doute ?','Un professionnel t’accompagne.','#12a982')
+f'''<div><div class="big" style="font-size:84px;color:{G}">100 % gratuit</div><div class="p" style="margin-top:14px;font-size:40px">Pour aider les assurés. Ça ne te coûte rien :<br>ça t’aide à mieux te&nbsp;protéger.</div></div>
<div class="cta" style="font-size:34px">Envoie-le à ton pote qui part au ski&nbsp;⛷️</div>'''),'#0a3a2c',LEG,f'5/{N}',cls='f'),
]
D=f'{OUT}/2027-01-02'; os.makedirs(D,exist_ok=True); tmp=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,h in enumerate(ps,1):
        pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
        open(f'{tmp}/s.html','w',encoding='utf-8').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{h}</body></html>')
        pg.goto(f'file://{tmp}/s.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        print(k,pg.evaluate("(()=>{const c=[...document.querySelector('.sc').children].map(e=>e.getBoundingClientRect());return [c[0].top,c.at(-1).bottom,document.querySelector('.foot').getBoundingClientRect().top]})()"))
        pg.screenshot(path=f'{tmp}/t.png'); pg.close()
        Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/02-01-Carrousel-secours-ski-{k:02d}.jpg','JPEG',quality=92)
    b.close()

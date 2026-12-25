# Carrousel « Cambriolage des fêtes » (sam. 26/12), au STANDARD. Émotion : frisson + solution.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
SA='Source&nbsp;: service-public.gouv.fr, A15031 (mise à jour le 13/07/2026).<br>'+LEG
SR='Source&nbsp;: gendarmerie (08/08/2023) ; service-public.gouv.fr, A15031.<br>'+LEG
SO='Source&nbsp;: service-public.gouv.fr, F34634 et A15031.<br>'+LEG
ps=[
page(NB(pill('🎄 PENDANT LES FÊTES',O)+f'''<div class="big" style="font-size:120px">Tu postes ton sapin&nbsp;📸</div>
<div class="h" style="font-size:96px">… et tu pars 3&nbsp;jours.</div>
<div class="big" style="font-size:100px;color:{R}">Quelqu’un regarde peut&#8209;être.</div>
<div class="cta">Les 3 réflexes → fais défiler</div>'''),'#3a1020',LEG,'1/5'),
page(NB(pill('📱 1 · TES RÉSEAUX',B)+f'''<div class="big" style="font-size:130px;color:{B}">Poste au&nbsp;retour.</div>'''
+row('📅','Pas de dates d’absence','Ni sur les réseaux, ni sur ta messagerie&nbsp;vocale.',R)
+row('🏠','Pas ton adresse')
+row('🔒','Compte en privé','Règle tes paramètres de confidentialité.')),'#10264a',SR,'2/5',cls='f'),
page(NB(pill('👮 2 · GRATUIT',G)+f'''<div><div class="big" style="font-size:170px;color:{G};line-height:.9">OTV</div><div class="h" style="font-size:60px;margin-top:12px">Opération Tranquillité Vacances</div></div>'''
+row('🚓','Des patrouilles passent','Aux abords de chez toi pendant ton&nbsp;absence.')
+row('📞','Tu es prévenu','En cas d’anomalie (dégradation, cambriolage…).')
+row('🗓️','Toute l’année','En ligne ou sur place (police, gendarmerie).',G)),'#0a3a2c',SO,'3/5',cls='f'),
page(NB(pill('🎁 3 · TES CADEAUX',O)+f'''<div class="big" style="font-size:108px;color:{O}">Photographie&#8209;les.</div>'''
+row('💍','Bijoux et objets de valeur','Photographiés, puis rangés en lieu&nbsp;sûr.')
+row('📬','Ta boîte aux lettres','Fais-la relever par une personne de&nbsp;confiance.')
+row('🙃','La clé sous le paillasson ?','Non. Ni sous le pot de&nbsp;fleurs.',R)),'#3a2408',SA,'4/5',cls='f'),
page(NB(pill('✅ ET TON CONTRAT ?',G)+f'''<div class="big" style="font-size:78px">Tes cadeaux sont-ils bien assurés en cas de&nbsp;<span style="color:{R}">vol</span> ?</div>'''
+row('📲','Bientôt, l’appli ClearInsure','Tu ajoutes ton contrat, tu vois en clair ce qui est&nbsp;couvert.','#12a982')
+f'''<div><div class="big" style="font-size:84px;color:{G}">100 % gratuit</div><div class="p" style="margin-top:14px;font-size:40px">Pour aider les assurés. Ça ne te coûte rien :<br>ça t’aide à mieux te&nbsp;protéger.</div></div>
<div class="cta" style="font-size:34px">Envoie-le à ceux qui partent pour le Nouvel&nbsp;An 🥂</div>'''),'#0a3a2c',LEG,'5/5',cls='f'),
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
        Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/26-12-Carrousel-cambriolage-fetes-{k:02d}.jpg','JPEG',quality=92)
    b.close()

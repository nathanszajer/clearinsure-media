# Carrousel « Cambriolage pendant ton absence de fin d'année » (sam. 26/12), au STANDARD. Version 2, demandée par NS (plus centrée sur l'absence). Émotion : frisson + solution.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
SA='Source&nbsp;: service-public.gouv.fr, A15031 (mise à jour le 13/07/2026).<br>'+LEG
SV='Source&nbsp;: service-public.gouv.fr, F769 (vérifiée le 10/09/2025).<br>'+LEG
SR='Source&nbsp;: gendarmerie (08/08/2023) ; service-public.gouv.fr, A15031.<br>'+LEG
SX='Source&nbsp;: service-public.gouv.fr, A15031 et F769.<br>'+LEG
N=8
ps=[
page(NB(pill('🥂 NOUVEL AN',O)+f'''<div class="big" style="font-size:118px">Tu pars pour les&nbsp;fêtes.</div>
<div class="h" style="font-size:86px">Ta maison reste seule.</div>
<div class="big" style="font-size:96px;color:{R}">Et si on te cambriolait pendant ce&nbsp;temps ?</div>
<div class="cta">Les bons réflexes → fais défiler</div>'''),'#3a1020',LEG,f'1/{N}'),
page(NB(pill('😱 LE PIÈGE',R)+st('REFUSÉ',R)+f'''<div class="h" style="font-size:66px">Le vol peut être exclu de ton&nbsp;assurance si&nbsp;:</div>'''
+row('🚪','Ta porte n’était pas fermée à&nbsp;clé','C’est une « négligence manifeste ».',R)
+row('🔐','Volets, alarme, porte blindée…','Exigés par ton contrat, mais pas&nbsp;utilisés.',R)),'#3a1020',SV,f'2/{N}',cls='f'),
page(NB(pill('🔒 AVANT DE FERMER LA PORTE',B)+f'''<div class="big" style="font-size:130px;color:{B}">Tout est verrouillé&nbsp;?</div>'''
+row('🪟','Portes, fenêtres et volets','Bien verrouillés.')
+row('🔑','Serrures et verrous','Vérifie leur état avant de&nbsp;partir.')
+row('💶','Pas de grosses sommes d’argent','Chez toi pendant ton&nbsp;absence.',R)),'#10264a',SA,f'3/{N}',cls='f'),
page(NB(pill('👀 FAIS CROIRE QUE TU ES LÀ',O)+f'''<div class="big" style="font-size:110px;color:{O}">Une maison qui a l’air&nbsp;vivante.</div>'''
+row('🪟','Un voisin ouvre et ferme tes&nbsp;volets')
+row('📬','Ton courrier relevé','Par une personne de&nbsp;confiance.')
+row('🙃','La clé sous le paillasson ?','Non. Ni sous le pot de&nbsp;fleurs.',R)),'#3a2408',SA,f'4/{N}',cls='f'),
page(NB(pill('📱 SILENCE RADIO',B)+f'''<div class="big" style="font-size:150px;color:{B}">Poste au&nbsp;retour.</div>'''
+row('📅','Pas de dates d’absence','Ni sur les réseaux, ni sur ta messagerie&nbsp;vocale.',R)
+row('🏠','Pas ton adresse')
+row('🔒','Compte en privé','Règle tes paramètres de confidentialité.')),'#10264a',SR,f'5/{N}',cls='f'),
page(NB(pill('👮 GRATUIT',G)+f'''<div><div class="big" style="font-size:170px;color:{G};line-height:.9">OTV</div><div class="h" style="font-size:60px;margin-top:12px">Opération Tranquillité Vacances</div></div>'''
+row('🚓','Des patrouilles près de chez toi','De jour comme de nuit, même le&nbsp;week-end.')
+row('📞','Tu es prévenu','En cas d’anomalie (dégradation, cambriolage…).')
+row('⏳','Encore le temps avant le 31','Jusqu’à 3 jours avant le départ (police), la veille (gendarmerie).',G)),'#0a3a2c',SA,f'6/{N}',cls='f'),
page(NB(pill('🚨 SI ÇA ARRIVE',R)+f'''<div class="big" style="font-size:110px">Tes preuves, <span style="color:{R}">avant</span> de&nbsp;partir.</div>'''
+row('📸','Photographie tes objets de valeur','Puis range-les en lieu&nbsp;sûr.')
+row('👮','Porte plainte','Police ou gendarmerie doivent l’enregistrer.')
+row('⏱️','Déclare vite à ton assureur','Ton contrat te laisse au moins 2&nbsp;jours ouvrés.',R)),'#3a1020',SX,f'7/{N}',cls='f'),
page(NB(pill('✅ ET TON CONTRAT ?',G)+f'''<div class="big" style="font-size:76px">Qu’est-ce que ton contrat <span style="color:{R}">exige</span> pour te couvrir en cas de&nbsp;vol ?</div>'''
+row('📲','Bientôt, l’appli ClearInsure','Tu ajoutes ton contrat, tu vois en clair ce qui est&nbsp;couvert.','#12a982')
+f'''<div><div class="big" style="font-size:84px;color:{G}">100 % gratuit</div><div class="p" style="margin-top:14px;font-size:40px">Pour aider les assurés. Ça ne te coûte rien :<br>ça t’aide à mieux te&nbsp;protéger.</div></div>
<div class="cta" style="font-size:34px">Envoie-le à ceux qui partent pour le Nouvel&nbsp;An 🥂</div>'''),'#0a3a2c',LEG,f'8/{N}',cls='f'),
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
        Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/26-12-Carrousel-cambriolage-absence-fetes-{k:02d}.jpg','JPEG',quality=92)
    b.close()

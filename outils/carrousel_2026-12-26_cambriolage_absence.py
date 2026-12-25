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
CSS+='.p7.sc{gap:44px}.p7 .row{padding:34px 40px}.p7 .row .ic{font-size:80px}.p7 .row .t{font-size:62px}.p7 .row .s{font-size:46px}'
ps=[
page(NB(pill('🥂 RETOUR DU NOUVEL AN',O)+f'''<div class="big" style="font-size:112px">Tu rentres. Ta porte est&nbsp;<span style="color:{R}">forcée</span>.</div>
<div class="h" style="font-size:78px">Télé, bijoux, cadeaux : tout a&nbsp;disparu.</div>
<div class="big" style="font-size:92px;color:{R}">Et si ton assurance refusait de&nbsp;payer ?</div>
<div class="cta">Fais défiler →</div>'''),'#3a1020',LEG,f'1/{N}'),
page(NB(pill('😱 LE PIÈGE',R)+st('REFUSÉ',R)+f'''<div class="h" style="font-size:66px">Le vol peut être exclu de ton&nbsp;assurance si&nbsp;:</div>'''
+row('🚪','Ta porte n’était pas fermée à&nbsp;clé','C’est une « négligence manifeste ».',R)
+row('🔐','Volets, alarme, porte blindée…','Exigés par ton contrat, mais pas&nbsp;utilisés.',R)),'#3a1020',SV,f'2/{N}',cls='f'),
page(NB(pill('🤔 LA VRAIE QUESTION',R)+f'''<div class="big" style="font-size:100px">Ton contrat exige quoi, <span style="color:{R}">exactement</span>&nbsp;?</div>'''
+row('🚪','Une porte blindée ?')+row('🚨','Une alarme ?')+row('🪟','Des volets fermés ?')
+f'''<div class="h" style="font-size:58px;color:{R}">Tout est écrit dans ton contrat. Tu l’as&nbsp;lu ?</div>'''),'#3a1020',SV,f'3/{N}',cls='f'),
page(NB(pill('🔒 AVANT DE FERMER LA PORTE',B)+f'''<div class="big" style="font-size:130px;color:{B}">Tout est verrouillé&nbsp;?</div>'''
+row('🔑','Portes, fenêtres, volets','Bien verrouillés. Serrures vérifiées.')
+row('📸','Photographie tes objets de&nbsp;valeur','Puis range-les en lieu&nbsp;sûr.')
+row('💶','Pas de grosses sommes d’argent','Chez toi pendant ton&nbsp;absence.',R)),'#10264a',SA,f'4/{N}',cls='f'),
page(NB(pill('👀 FAIS CROIRE QUE TU ES LÀ',O)+f'''<div class="big" style="font-size:110px;color:{O}">Une maison qui a l’air&nbsp;vivante.</div>'''
+row('🪟','Un voisin ouvre et ferme tes&nbsp;volets')
+row('📬','Ton courrier relevé','Par une personne de&nbsp;confiance.')
+row('🙃','La clé sous le paillasson ?','Non. Ni sous le pot de&nbsp;fleurs.',R)),'#3a2408',SA,f'5/{N}',cls='f'),
page(NB(pill('👮 GRATUIT',G)+f'''<div><div class="big" style="font-size:170px;color:{G};line-height:.9">OTV</div><div class="h" style="font-size:60px;margin-top:12px">Opération Tranquillité Vacances</div></div>'''
+row('🚓','Des patrouilles près de chez toi','De jour comme de nuit, même le&nbsp;week-end.')
+row('📞','Tu es prévenu','En cas d’anomalie (dégradation, cambriolage…).')
+row('⏳','Encore le temps avant le 31','Jusqu’à 3 jours avant le départ (police), la veille (gendarmerie).',G)),'#0a3a2c',SA,f'6/{N}',cls='f'),
page(NB(pill('🚨 AU RETOUR, TU ES CAMBRIOLÉ ?',R)+f'''<div class="big" style="font-size:200px;color:{R};line-height:.95">Agis&nbsp;vite.</div>'''
+row('1️⃣','Porte plainte','Police ou gendarmerie doivent l’enregistrer.')
+row('2️⃣','Déclare le vol à ton assureur','Ton contrat te laisse au moins 2&nbsp;jours ouvrés.',R)),'#3a1020',SV,f'7/{N}',cls='f p7'),
page(NB(pill('✅ LA SOLUTION',G)+f'''<div class="big" style="font-size:78px">Sache <span style="color:{G}">avant de partir</span> ce que ton contrat&nbsp;exige.</div>'''
+row('📲','Bientôt, l’appli ClearInsure','Tu ajoutes ton contrat : tu vois en clair ce qu’il exige et ce qu’il&nbsp;couvre.','#12a982')
+row('🤝','Un doute ?','Un professionnel t’accompagne.','#12a982')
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

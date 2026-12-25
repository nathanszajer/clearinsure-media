# Carrousel « Un verre de trop au réveillon : qui paie ? » (sam. 26/12), au STANDARD. Émotion : frisson + solution.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
SA='Source&nbsp;: service-public.gouv.fr, fiche F2630.<br>'+LEG
SB='Source&nbsp;: service-public.gouv.fr, fiche F2881 (vérifiée le 27/08/2026).<br>'+LEG
CSS+='.ab{display:flex;align-items:center;gap:30px;background:#16213a;border:3px solid;border-radius:30px;padding:24px 38px;font-weight:800;font-size:56px}.ab b{font-size:84px;line-height:1}'
ps=[
page(NB(pill('🥂 APRÈS LE RÉVEILLON',O)+f'''<div class="big" style="font-size:112px">Un verre de trop. Un&nbsp;accident.</div>
<div class="h" style="font-size:88px;color:{R}">Qui paie ta&nbsp;voiture ?</div>
<div class="ab" style="border-color:{B}"><b style="color:{B}">A</b>Ton assurance</div><div class="ab" style="border-color:{R}"><b style="color:{R}">B</b>Toi</div>
<div class="cta">Fais défiler →</div>'''),'#3a1020',LEG,'1/5'),
page(NB(st('TOI',R)+f'''<div class="h" style="font-size:70px">Avec de l’alcool, ton assurance ne rembourse pas les réparations de ta&nbsp;voiture.</div>'''
+row('🤕','Tes blessures ?','Rien au titre de la garantie conducteur.',R)
+row('🚑','Les victimes, elles,','sont indemnisées par ta responsabilité&nbsp;civile.')),'#3a1020',SA,'2/5',cls='f'),
page(NB(pill('😱 ET APRÈS',R)+f'''<div class="h" style="font-size:80px">Ta cotisation peut être majorée de</div>
<div class="big" style="font-size:240px;color:{R};line-height:.9">150&nbsp;%</div>
<div class="p" style="font-size:42px">Si l’alcool est la seule infraction. Jusqu’à 400&nbsp;% en cas d’infractions multiples.</div>'''
+row('✂️','Ton contrat peut être résilié','Par l’assureur, avec un préavis d’1&nbsp;mois.',R)),'#3a1020',SA,'3/5',cls='f'),
page(NB(pill('🚦 LA LIMITE',B)+f'''<div><div class="big" style="font-size:230px;color:{B};line-height:.9">0,5&nbsp;g/l</div><div class="p" style="font-size:46px;margin-top:14px">de sang. Et 0,2&nbsp;g/l en permis probatoire.</div></div>'''
+row('🚓','Dès 0,5 g/l','En général 135&nbsp;€ d’amende et 6 points en&nbsp;moins.')
+row('⚖️','Dès 0,8 g/l','C’est un délit.',R)),'#10264a',SB,'4/5',cls='f'),
page(NB(pill('✅ LE BON PLAN',G)+f'''<div class="big" style="font-size:84px">Ce soir, tu&nbsp;rentres comment ?</div>'''
+row('🙋','Un capitaine de soirée','',G)
+row('🚕','Taxi, VTC ou transports')+row('🛏️','Tu dors sur place')
+row('📲','Bientôt, l’appli ClearInsure','Ton contrat en clair. 100 % gratuit.','#12a982')
+'''<div class="cta" style="font-size:32px">Envoie-le à celui qui dit «&nbsp;ça va, je peux conduire&nbsp;» 🍾</div>'''),'#0a3a2c',LEG,'5/5',cls='f'),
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
        Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/26-12-Carrousel-reveillon-alcool-qui-paie-{k:02d}.jpg','JPEG',quality=92)
    b.close()

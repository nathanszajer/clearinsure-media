# Carrousel « Vrai ou faux : les cadeaux de Noël » (sam. 26/12), au STANDARD. Gabarit de carrousel_2026-12-21_perte_emploi.py.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
SI='Source&nbsp;: INC (Institut national de la consommation), « Cadeaux de Noël », 26/11/2026.<br>'+LEG
SG='Source&nbsp;: service-public.gouv.fr, F11094 (vérifiée le 17/08/2026) et F11093.<br>'+LEG
ps=[
page(NB(pill('🎄 LE 26 DÉCEMBRE',O)+f'''<div class="big" style="font-size:140px">Le cadeau ne te plaît&nbsp;pas 😬</div>
<div class="h" style="font-size:82px"><span style="color:{B}">3 vrai ou faux</span> que tout le monde se&nbsp;pose.</div>
<div class="p" style="font-size:50px">Ton score sur 3 ? Dis-le en&nbsp;commentaire.</div>
<div class="cta">Fais défiler →</div>'''),'#3a2408',LEG,'1/5'),
page(NB(pill('1/3 · EN MAGASIN',B)+f'''<div class="q">Le magasin doit reprendre ton&nbsp;cadeau.</div>'''+st('FAUX',R)
+row('🏬','Acheté en boutique','Aucun droit de rétractation.',R)+row('🧾','Échange ou remboursement','Un geste de l’enseigne, à ses conditions.')),'#3a1020',SI,'2/5',cls='f'),
page(NB(pill('2/3 · EN LIGNE',B)+f'''<div class="q">Acheté sur internet : on peut changer&nbsp;d’avis.</div>'''+st('VRAI',G)
+row('📦','14 jours','Après la réception du colis.',G)+row('⚠️','Sauf exceptions','CD ou DVD ouvert, objet personnalisé…',R)),'#0a3a2c',SI,'3/5',cls='f'),
page(NB(pill('3/3 · EN PANNE',B)+f'''<div class="q" style="font-size:66px">Sans extension de garantie, la panne est pour&nbsp;toi.</div>'''+st('FAUX',R).replace('class="stamp"','class="stamp" style="font-size:120px;border-width:9px;padding:8px 34px 12px;margin:4px 0"',1).replace('" style="color','; color',1)
+f'''<div><div class="big" style="font-size:130px;color:{G};line-height:.95">2 ans</div><div class="p" style="font-size:44px;margin-top:10px">de garantie légale, gratuite, due par le vendeur (produit&nbsp;neuf).</div></div>'''
+row('💸','L’extension payante','Facultative : elle s’ajoute à la garantie&nbsp;légale.')),'#10264a',SG,'4/5',cls='f'),
page(NB(pill('✅ TON RÉFLEXE',G)+f'''<div class="big" style="font-size:74px">Avant de payer une garantie en plus, vérifie ce que tu as <span style="color:{B}">déjà</span>.</div>'''
+row('📲','Bientôt, l’appli ClearInsure','Tu ajoutes ton contrat, tu vois en clair ce qui est&nbsp;couvert.','#12a982')
+f'''<div><div class="big" style="font-size:84px;color:{G}">100 % gratuit</div><div class="p" style="margin-top:14px;font-size:40px">Pour aider les assurés. Ça ne te coûte rien :<br>ça t’aide à mieux te&nbsp;protéger.</div></div>
<div class="cta">Envoie-le au Père Noël de ta famille 🎅</div>'''),'#0a3a2c',LEG,'5/5',cls='f'),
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
        Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/26-12-Carrousel-vrai-ou-faux-cadeaux-noel-{k:02d}.jpg','JPEG',quality=92)
    b.close()

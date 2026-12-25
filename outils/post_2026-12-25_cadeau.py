# Post Noël (25/12) : cadeau en panne, garantie légale 2 ans. Au STANDARD.
import os,sys
d=os.path.dirname(os.path.abspath(__file__))
exec(open(d+'/post_2026-12-11_12.py',encoding='utf-8').read().split('# ---------- Vendredi')[0])
exec(open(d+'/carrousel_2026-12-16_pro.py',encoding='utf-8').read().split('exec(src')[1].split('\n',1)[1].split('SP=')[0])
S='Source&nbsp;: service-public.gouv.fr, fiches F11094 (vérifiée le 17/08/2026) et F11093.<br>'+LEG
h=page(NB(pill('🎁 CADEAU DE NOËL',O)+f'''<div class="h" style="font-size:86px">Il tombe en panne&nbsp;?</div>
<div><div class="big" style="font-size:230px;color:{G};line-height:.9">2 ANS</div><div class="p" style="font-size:46px;margin-top:10px;color:#f6f7f9;font-weight:700">de garantie légale. Gratuite. Chez le&nbsp;vendeur.</div></div>'''
+row('🔧','Réparation ou remplacement','Sans frais pour toi.')
+row('🧾','Garde le ticket ou la facture','Il faut un justificatif d’achat.')
+row('⚠️','L’extension payante ?','Facultative. Elle ne remplace pas la garantie&nbsp;légale.',R)),'#0a3a2c',S,cls='f')
D=f'{OUT}/2026-12-25'; tmp=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350},device_scale_factor=1)
    open(f'{tmp}/s.html','w',encoding='utf-8').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{h}</body></html>')
    pg.goto(f'file://{tmp}/s.html'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    print(pg.evaluate("(()=>{const c=[...document.querySelector('.sc').children].map(e=>e.getBoundingClientRect());return [c[0].top,c.at(-1).bottom,document.querySelector('.foot').getBoundingClientRect().top]})()"))
    pg.screenshot(path=f'{tmp}/t.png'); b.close()
    Image.open(f'{tmp}/t.png').convert('RGB').save(f'{D}/25-12-Post-cadeau-panne-garantie.jpg','JPEG',quality=92)

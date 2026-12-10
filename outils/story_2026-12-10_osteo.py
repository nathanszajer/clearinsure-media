# Story sondage SANTÉ · ostéo (10/12) refaite au STANDARD (pastille 100 % gratuit, gros caractères, place pour le sticker).
import os
from playwright.sync_api import sync_playwright
src=open('reel_2026-12-08_inondation.py').read(); exec(src.split("SRC_ARR=")[0].split("def E(")[0].replace("from scipy.signal import butter,sosfilt",""))
CSS+="""#free{position:absolute;right:80px;top:92px;z-index:9;background:#12a982;color:#fff;font-weight:800;font-size:28px;padding:12px 24px;border-radius:999px;white-space:nowrap}
.sc{background:radial-gradient(1200px 900px at 80% 20%,#10264a,#0a111f 70%);padding:200px 80px 260px;justify-content:flex-start;gap:36px}"""
html=f'''<div id="v">{LOGO}<div id="free">100&#8239;% gratuit</div><div class="sc">
<div style="height:120px"></div>
<div class="pill" style="background:#7fa2ff;color:#0a111f">📊 SONDAGE · SANTÉ</div>
<div class="big" style="font-size:120px">Ta séance d’<span style="color:#7fa2ff">ostéo</span>, qui te la rembourse&#8239;?</div>
<div style="height:470px;border:4px dashed #24324f;border-radius:36px;display:flex;align-items:center;justify-content:center;color:#3b4a66;font-size:34px;font-weight:700">(sticker sondage ici)</div>
<div class="h" style="font-size:64px">Réponse en story demain 👀</div>
<div class="p" style="font-size:40px">Active la cloche 🔔 pour ne pas la rater.</div>
<div class="foot" style="bottom:200px">{LEG}</div></div></div>'''
open('story.html','w').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{html}</body></html>')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
    pg.goto('file://'+os.path.abspath('story.html'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300)
    pg.screenshot(path='story_preview.png')
    pg.evaluate("(()=>{const d=document.querySelector('[style*=dashed]');d.style.border='none';d.textContent=''})()")
    pg.screenshot(path='story.png');b.close()
from PIL import Image
Image.open('story.png').convert('RGB').save('../media/2026-12-10/10-12-Story-sondage-osteo.jpg',quality=92)

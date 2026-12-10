# Reel 10/12 — ANIMAUX · Le piège du plafond (refait au STANDARD à partir de la vidéo « Situation » du 08/12).
# Usage : depuis outils/ : python3 reel_2026-12-10_animaux.py -> fr/*.png + a.wav (même pipeline que reel_2026-12-08_inondation.py)
import os,sys,wave,numpy as np
src=open('reel_2026-12-08_inondation.py').read()
exec(src.split("SRC_ARR=")[0])   # imports, CSS, LOGO, LEG, E, FREE, sons de base (lib_tail)
SRC='Exemple chiffré · Sources&#8239;: INC, «&#160;Assurance santé chien-chat&#160;» · IPID Matmut Assur’4Pattes'
S=[]
S.append((0,3.7,'radial-gradient(1200px 900px at 80% 20%,#0d2a52,#0a111f 70%)',f'''
{E(0.1,'<div class="pill" style="background:#7fa2ff;color:#0a111f">🐶 ASSURANCE CHIEN &amp; CHAT</div>')}
{E(0.45,'<div class="big">Chaussette.</div>','slam')}
{E(1.05,'<div class="big" style="color:#ff6b5e">Avalée.</div>','slam')}
{E(1.65,'<div class="big" style="font-size:130px">Opération.</div>','slam')}
{E(2.35,'<div class="h" style="align-self:flex-start;background:#19c99a;color:#0a111f;padding:16px 30px;border-radius:22px;margin-top:20px;font-size:72px;white-space:nowrap">Ton assurance paie tout&#8239;?</div>','pop')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((3.7,8.0,'radial-gradient(1200px 900px at 20% 30%,#3a1220,#0a111f 70%)',f'''
{E(3.9,'<div class="pill" style="background:#f2b233;color:#0a111f">🧮 EXEMPLE · LA FACTURE DU VÉTO</div>')}
{E(4.2,'<div style="display:flex;align-items:baseline;gap:24px"><span id="cnt" style="font-weight:900;font-size:300px;line-height:0.85;color:#ff6b5e;letter-spacing:-0.04em">0</span><span class="h" style="font-size:150px;color:#ff6b5e">€</span></div>','pop')}
{E(5.3,'<div class="row"><div class="ic">🐕</div><div><div class="t">Ton chien va bien.</div><div class="s">Ton compte en banque, un peu moins.</div></div></div>','left')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((8.0,12.6,'radial-gradient(1200px 900px at 80% 70%,#2a1430,#0a111f 70%)',f'''
{E(8.2,'<div class="pill" style="background:#7fa2ff;color:#0a111f">🔎 DANS TON CONTRAT</div>')}
{E(8.5,'<div class="row"><div class="ic">✅</div><div><div class="t">Remboursé à 80&#8239;%</div><div class="s">80&#8239;% de 1&#160;500&#8239;€ = 1&#160;200&#8239;€</div></div></div>','left')}
{E(9.3,'<div class="h" style="font-size:76px">Sauf que ta formule plafonne à…</div>')}
{E(10.0,'<div style="align-self:flex-start"><div style="border:12px solid #ff4d4d;color:#ff4d4d;font-weight:900;font-size:104px;line-height:1;white-space:nowrap;letter-spacing:-0.03em;padding:20px 40px;border-radius:24px;transform:rotate(-6deg);margin:30px 0">1&#160;000&#8239;€ / AN</div></div>','stamp')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((12.6,17.2,'radial-gradient(1200px 900px at 20% 70%,#3a1220,#0a111f 70%)',f'''
{E(12.8,'<div class="pill" style="background:#dc473c">😱 CE QUI TE RESTE À PAYER</div>')}
{E(13.1,'<div style="display:flex;align-items:baseline;gap:24px"><span id="cnt2" style="font-weight:900;font-size:340px;line-height:0.85;color:#ff6b5e;letter-spacing:-0.04em">0</span><span class="h" style="font-size:160px;color:#ff6b5e">€</span></div>','pop')}
{E(14.1,'<div class="chip" style="background:#e3f7f1;color:#0b7d60;font-size:54px">au lieu de 300&#8239;€ avec un plafond de 2&#160;000&#8239;€</div>','pop')}
{E(15.1,'<div class="p">Et si ton plafond a déjà servi cette année, il te reste encore plus.</div>')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((17.2,21.7,'radial-gradient(1200px 900px at 70% 30%,#0f3d3a,#0a111f 70%)',f'''
{E(17.4,'<div class="pill" style="background:#19c99a;color:#0a111f">✅ AVANT DE CHOISIR</div>')}
{E(17.7,'<div class="h" style="font-size:84px">Compare 4 lignes, pas seulement le prix&#8239;:</div>')}
{E(18.4,'<div class="row"><div class="ic">🔝</div><div class="t">Le plafond annuel</div></div>','left')}
{E(18.9,'<div class="row"><div class="ic">💯</div><div class="t">Le taux de remboursement</div></div>','left')}
{E(19.4,'<div class="row"><div class="ic">⏳</div><div class="t">Les délais de carence</div></div>','left')}
{E(19.9,'<div class="row"><div class="ic">🚫</div><div class="t">Les exclusions</div></div>','left')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((21.7,27.0,'radial-gradient(1200px 900px at 50% 40%,#0f3d3a,#0a111f 70%);gap:28px',f'''
{E(21.9,'<div class="h" style="font-size:78px">Tu ne sais pas<br>ce que dit <span style="color:#19c99a">ton</span><br>contrat&#8239;?</div>')}
{E(22.5,'<div class="pill" style="background:#2f6bff">BIENTÔT · L’APPLI CLEARINSURE</div>','pop')}
{E(22.9,'<div class="row"><div class="ic">1️⃣</div><div class="t">Tu ajoutes ton contrat</div></div>','left')}
{E(23.4,'<div class="row"><div class="ic">2️⃣</div><div class="t">Tu vois ce qui est couvert</div></div>','left')}
{E(23.9,'<div class="row"><div class="ic">3️⃣</div><div class="t">Un pro si besoin</div></div>','left')}
{E(24.5,'<div style="background:#12a982;border-radius:26px;padding:26px 34px;text-align:center"><div style="font-weight:800;font-size:64px">100&#8239;% gratuit</div><div style="font-size:32px;margin-top:8px;line-height:1.35">Pour aider les assurés. Ça ne te coûte rien&#8239;:<br>ça t’aide à mieux te protéger.</div></div>','pop')}
<div class="foot">{LEG}</div>'''))
DUR=27.0
rest=src.split("DUR=27.0",1)[1]
# compteurs : 1 500 € (écran 2) et 500 € (écran 4)
rest=rest.replace("const c=document.getElementById('cnt');const kc=Math.max(0,Math.min(1,(T-4.2)/0.8));c.textContent=String(Math.max(1,Math.round(1+7*ez(kc))));",
 "const fmt=n=>String(n).replace(/\\\\B(?=(\\\\d{3})+(?!\\\\d))/g,'\\\\u00a0');const c=document.getElementById('cnt');const kc=Math.max(0,Math.min(1,(T-4.2)/0.9));c.textContent=fmt(Math.round(1500*ez(kc)/10)*10);")
rest=rest.replace("const c2=document.getElementById('cnt2');const k2=Math.max(0,Math.min(1,(T-17.9)/0.9));c2.textContent=String(Math.max(1,Math.round(1+29*ez(k2))));",
 "const c2=document.getElementById('cnt2');const k2=Math.max(0,Math.min(1,(T-13.1)/0.9));c2.textContent=String(Math.round(500*ez(k2)/10)*10);")
rest=rest.replace("[[0.45],[1.05],[1.65],[8.8],[13.4]]","[[0.45],[1.05],[1.65],[10.0],[13.1]]")
# sons calés sur ce Reel
a,b=rest.split("for t in [0.45,1.05,1.65,8.8,13.4]: tac(t,0.9)",1)
b=b.split("bell(y,24.4,1318.5,0.3);bell(y,24.52,1975.5,0.25)",1)[1]
rest=a+"""for t in [0.45,1.05,1.65,10.0]: tac(t,0.9)
for t in [2.35,4.2,13.1,22.5,24.5]: tac(t,0.45)
for t in [5.3,8.5,9.3,14.1,15.1,18.4,18.9,19.4,19.9,22.9,23.4,23.9]: tac(t,0.3)
for k in range(9): tick(4.2+k*0.1,0.22)
for k in range(9): tick(13.1+k*0.1,0.25)
bell(y,24.5,1318.5,0.3);bell(y,24.62,1975.5,0.25)"""+b
assert "cnt2" in rest and "1500" in rest and "13.1)/0.9" in rest
exec(rest)

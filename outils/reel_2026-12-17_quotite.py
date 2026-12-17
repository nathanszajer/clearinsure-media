# Reel 17/12 — EMPRUNTEUR · Prêt à deux : la quotité (refait au STANDARD à partir de l'« Interview » du canevas).
# Usage : depuis outils/ : python3 reel_2026-12-17_quotite.py -> fr/*.png + a.wav (même pipeline que reel_2026-12-08_inondation.py)
src=open('reel_2026-12-08_inondation.py').read()
exec(src.split("SRC_ARR=")[0])
SRC='Sources&#8239;: La finance pour tous (IEFP), 25/03/2026<br>Que&#160;Choisir, 01/07/2026'
EX='Exemple&#8239;: les montants varient selon ton prêt et ton contrat.<br>'
S=[]
S.append((0,3.9,'radial-gradient(1200px 900px at 80% 20%,#0d2a52,#0a111f 70%)',f'''
{E(0.1,'<div class="pill" style="background:#7fa2ff;color:#0a111f">🏠 PRÊT IMMOBILIER À DEUX</div>')}
{E(0.45,'<div class="big">Assurés</div>','slam')}
{E(1.05,'<div style="font-weight:900;font-size:290px;line-height:0.9;letter-spacing:-0.04em;color:#7fa2ff">50/50.</div>','slam')}
{E(1.65,'<div class="big" style="color:#ff6b5e;font-size:140px">L’un décède.</div>','slam')}
{E(2.35,'<div class="h" style="align-self:flex-start;background:#19c99a;color:#0a111f;padding:16px 30px;border-radius:22px;margin-top:20px;font-size:76px;white-space:nowrap">Le prêt est remboursé&#8239;?</div>','pop')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((3.9,8.3,'radial-gradient(1200px 900px at 20% 30%,#2a1430,#0a111f 70%)',f'''
{E(4.1,'<div class="pill" style="background:#f2b233;color:#0a111f">⚠️ PAS EN ENTIER</div>')}
{E(4.4,'<div class="h">À 50&#8239;% chacun, l’assureur paie…</div>')}
{E(5.3,'<div style="align-self:flex-start"><div style="width:fit-content;border:12px solid #ff4d4d;color:#ff4d4d;font-weight:900;font-size:150px;line-height:1;white-space:nowrap;letter-spacing:-0.03em;padding:20px 40px;border-radius:24px;transform:rotate(-6deg);margin:40px 0">LA MOITIÉ</div></div>','stamp')}
{E(6.3,'<div class="h" style="font-size:84px">de ce qui reste dû.</div>')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((8.3,13.3,'radial-gradient(1200px 900px at 80% 70%,#3a1220,#0a111f 70%)',f'''
{E(8.5,'<div class="pill" style="background:#f2b233;color:#0a111f">🧮 EXEMPLE</div>')}
{E(8.8,'<div class="row"><div class="ic">🏠</div><div><div class="s" style="margin:0 0 6px">Il reste à rembourser</div><div class="t" style="font-size:72px">180&#160;000&#8239;€</div></div></div>','left')}
{E(9.7,'<div class="row"><div class="ic">🛡️</div><div><div class="s" style="margin:0 0 6px">L’assureur paie 50&#8239;%</div><div class="t" style="font-size:72px;color:#19c99a">90&#160;000&#8239;€</div></div></div>','left')}
{E(10.6,'<div class="h" style="font-size:66px;margin-top:20px">Et l’autre doit encore&#8239;:</div>')}
{E(10.9,'<div style="white-space:nowrap;font-weight:900;font-size:192px;line-height:0.9;color:#ff6b5e;letter-spacing:-0.04em"><span id="cnt">0</span>&#8239;€</div>','pop')}
<div class="foot">{EX}{SRC}<br>{LEG}</div>'''))
S.append((13.3,18.3,'radial-gradient(1200px 900px at 20% 70%,#10264a,#0a111f 70%)',f'''
{E(13.5,'<div class="pill" style="background:#2f6bff">📊 SI L’UN DÉCÈDE</div>')}
{E(13.8,'<div style="background:#33161f;border:3px solid #ff6b5e;border-radius:32px;padding:38px 44px"><div style="font-weight:800;font-size:60px">50/50</div><div style="font-weight:900;font-size:120px;line-height:1.1;color:#ff6b5e;letter-spacing:-0.03em">90&#160;000&#8239;€</div><div class="p">encore à rembourser</div></div>','left')}
{E(14.8,'<div style="background:#0e3530;border:3px solid #19c99a;border-radius:32px;padding:38px 44px"><div style="font-weight:800;font-size:60px">100/100</div><div style="font-weight:900;font-size:120px;line-height:1.1;color:#19c99a;letter-spacing:-0.03em"><span id="cnt2" style="display:none"></span>0&#8239;€</div><div class="p">encore à rembourser</div></div>','left')}
{E(16.0,'<div class="p" style="font-size:48px;color:#f6f7f9">Mais l’assurance en 100/100 coûte<br><b style="color:#f2b233">2&#160;fois plus cher</b> qu’en 50/50.</div>')}
<div class="foot">{EX}{SRC}<br>{LEG}</div>'''))
S.append((18.3,22.9,'radial-gradient(1200px 900px at 70% 30%,#0f3d3a,#0a111f 70%)',f'''
{E(18.5,'<div class="pill" style="background:#19c99a;color:#0a111f">🔎 DANS TON CONTRAT DE PRÊT</div>')}
{E(18.8,'<div class="h">Cherche le mot</div>')}
{E(19.3,'<div class="chip" style="background:#e8efff;color:#2a5ef5;font-size:118px;padding:30px 48px">« Quotité »</div>','pop')}
{E(20.2,'<div class="p" style="font-size:54px;color:#f6f7f9">C’est la part du prêt assurée<br>pour chacun de vous.</div>')}
{E(21.0,'<div class="h" style="font-size:70px">Seul(e), tu pourrais payer <span style="color:#19c99a;white-space:nowrap">le reste&#8239;?</span></div>')}
<div class="foot">{SRC}<br>{LEG}</div>'''))
S.append((22.9,28.0,'radial-gradient(1200px 900px at 50% 40%,#0f3d3a,#0a111f 70%);gap:28px',f'''
{E(23.1,'<div class="h" style="font-size:78px">Tu ne sais pas<br>ce que dit <span style="color:#19c99a">ton</span><br>contrat&#8239;?</div>')}
{E(23.7,'<div class="pill" style="background:#2f6bff">BIENTÔT · L’APPLI CLEARINSURE</div>','pop')}
{E(24.1,'<div class="row"><div class="ic">1️⃣</div><div class="t">Tu ajoutes ton contrat</div></div>','left')}
{E(24.6,'<div class="row"><div class="ic">2️⃣</div><div class="t">Tu vois ce qui est couvert</div></div>','left')}
{E(25.1,'<div class="row"><div class="ic">3️⃣</div><div class="t">Un pro si besoin</div></div>','left')}
{E(25.7,'<div style="background:#12a982;border-radius:26px;padding:26px 34px;text-align:center"><div style="font-weight:800;font-size:64px">100&#8239;% gratuit</div><div style="font-size:32px;margin-top:8px;line-height:1.35">Pour aider les assurés. Ça ne te coûte rien&#8239;:<br>ça t’aide à mieux te protéger.</div></div>','pop')}
<div class="foot">{LEG}</div>'''))
DUR=28.0
rest=src.split("DUR=27.0",1)[1]
def rep(a,b):
    global rest
    assert a in rest,a[:60]; rest=rest.replace(a,b)
rep("const kc=Math.max(0,Math.min(1,(T-4.2)/0.8));c.textContent=String(Math.max(1,Math.round(1+7*ez(kc))));",
    "const kc=Math.max(0,Math.min(1,(T-10.9)/0.9));const nv=Math.round(90*ez(kc));c.textContent=nv?nv+'\\u00a0000':'0';")
rep("[8.8],[13.4]]","[5.3],[10.9]]")
a,b=rest.split("for t in [0.45,1.05,1.65,8.8,13.4]: tac(t,0.9)",1)
b=b.split("bell(y,24.4,1318.5,0.3);bell(y,24.52,1975.5,0.25)",1)[1]
rest=a+"""for t in [0.45,1.05,1.65,5.3]: tac(t,0.9)
for t in [2.35,10.9,19.3,23.7,25.7]: tac(t,0.45)
for t in [4.4,6.3,8.8,9.7,13.8,14.8,16.0,20.2,21.0,24.1,24.6,25.1]: tac(t,0.3)
for k in range(9): tick(10.9+k*0.1,0.25)
bell(y,14.9,1318.5,0.18);bell(y,25.7,1318.5,0.3);bell(y,25.82,1975.5,0.25)"""+b
exec(rest)

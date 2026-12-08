# MODÈLE REEL DYNAMIQUE (validé « fort » par NS le 27/11) — Reel 27/11 vitrine/vol/vandalisme.
# Usage : depuis outils/ (avec node_modules/@fontsource-variable/dm-sans@5.1.0), adapter S (écrans), DUR et les temps des sons ;
# python3 reel_dynamique.py -> fr/*.png + a.wav ; puis ffmpeg (images+son) et concat avec ../assets/fin-instagram-abonne-cloche-like-partage.mp4 (fin rapide sans Merci, avec son).
import os,subprocess,wave,numpy as np
from scipy.signal import butter,sosfilt
from playwright.sync_api import sync_playwright
F=os.path.abspath('node_modules/@fontsource-variable/dm-sans/files')
exec(open('lib_tail.py').read().split('def build')[0])
CSS=f"""@font-face{{font-family:'DM Sans';font-weight:100 1000;src:url(file://{F}/dm-sans-latin-wght-normal.woff2);unicode-range:U+0000-00FF,U+0152-0153,U+2000-206F,U+20AC,U+2212}}
@font-face{{font-family:'DM Sans';font-weight:100 1000;src:url(file://{F}/dm-sans-latin-ext-wght-normal.woff2);unicode-range:U+0100-02BA,U+1E00-1EFF}}
*{{box-sizing:border-box}}body{{margin:0;background:#0a111f}}
#v{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'DM Sans',sans-serif;color:#f6f7f9;background:#0a111f}}
.sc{{position:absolute;inset:0;padding:220px 80px 380px;display:flex;flex-direction:column;justify-content:center;gap:40px}}
.e{{opacity:0}}
.pill{{align-self:flex-start;color:#fff;font-weight:800;font-size:36px;letter-spacing:2px;padding:16px 32px;border-radius:999px}}
.big{{font-weight:800;font-size:150px;line-height:1.02;letter-spacing:-0.03em}}
.h{{font-weight:800;font-size:96px;line-height:1.08;letter-spacing:-0.02em}}
.p{{font-size:44px;line-height:1.35;color:#c9d3dc}}
.row{{display:flex;align-items:center;gap:32px;background:#16213a;border:2px solid #24324f;border-radius:32px;padding:40px 44px}}
.row .ic{{font-size:76px;flex:none}} .row .t{{font-weight:800;font-size:56px;line-height:1.15}} .row .s{{font-size:38px;color:#9aa6b2;margin-top:6px}}
.chip{{align-self:flex-start;font-weight:800;font-size:66px;padding:26px 40px;border-radius:26px}}
.foot{{position:absolute;left:80px;right:80px;bottom:300px;font-size:28px;line-height:1.45;color:#8a96a3}}
#bar{{position:absolute;left:0;top:0;height:12px;background:linear-gradient(90deg,#2f6bff,#19c99a);z-index:9}}
#logo{{position:absolute;left:80px;top:80px;z-index:9;display:flex;align-items:center;gap:18px}}
"""
LOGO='''<div id="logo"><svg width="72" height="72" viewBox="0 0 64 64"><path d="M32 4 L55 12.5 V30 C55 45 45.5 55.5 32 60 C18.5 55.5 9 45 9 30 V12.5 Z" fill="none" stroke="#2f6bff" stroke-width="5.5" stroke-linejoin="round"/><path d="M21.5 18.5 H35 L42.5 26 V46 H21.5 Z" fill="none" stroke="#19c99a" stroke-width="4.5" stroke-linejoin="round"/><path d="M27 33.5 L30.8 37.3 L37.5 30" fill="none" stroke="#19c99a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg><span style="font-weight:800;font-size:50px;letter-spacing:-0.02em"><span style="color:#7fa2ff">Clear</span><span style="color:#12a982">Insure</span></span></div>'''
LEG='Information générale, pas un conseil en assurance.'
def E(t,html,kind='up'): return f'<div class="e" data-t="{t}" data-k="{kind}">{html}</div>' if not html.startswith('<div class=') else html.replace('<div class="','<div data-t="%s" data-k="%s" class="e '%(t,kind),1)
CSS+="""#free{position:absolute;right:80px;top:92px;z-index:9;background:#12a982;color:#fff;font-weight:800;font-size:28px;padding:12px 24px;border-radius:999px;white-space:nowrap}
.cn{display:inline-block;background:#16213a;border:2px solid #24324f;border-radius:999px;padding:16px 30px;font-weight:800;font-size:40px;margin:0 12px 16px 0}"""
FREE='<div id="free">100&#8239;% gratuit</div>'
SRC_ARR='Arrêté du 13/11/2026, JO du 21/11/2026'
S=[]
S.append((0,3.7,'radial-gradient(1200px 900px at 80% 20%,#0d2a52,#0a111f 70%)',f'''
{E(0.1,'<div class="pill" style="background:#dc473c">ACTU · CORSE-DU-SUD · NOV. 2026</div>')}
{E(0.45,'<div class="big">Inondé.</div>','slam')}
{E(1.05,'<div class="big" style="color:#ff6b5e">Fermé.</div>','slam')}
{E(1.65,'<div class="big" style="font-size:120px">Zéro recette.</div>','slam')}
{E(2.35,'<div class="h" style="align-self:flex-start;background:#19c99a;color:#0a111f;padding:16px 30px;border-radius:22px;margin-top:20px;font-size:76px;white-space:nowrap">Ton assurance paie&#8239;?</div>','pop')}
<div class="foot">Source&#8239;: {SRC_ARR}<br>{LEG}</div>'''))
S.append((3.7,7.8,'radial-gradient(1200px 900px at 20% 30%,#3a1220,#0a111f 70%)',f'''
{E(3.9,'<div class="pill" style="background:#dc473c">🌊 CATASTROPHE NATURELLE</div>')}
{E(4.2,'<div style="display:flex;align-items:baseline;gap:30px"><span id="cnt" style="font-weight:900;font-size:380px;line-height:0.85;color:#ff6b5e;letter-spacing:-0.04em">8</span><span class="h" style="font-size:100px">communes<br>reconnues</span></div>','pop')}
{E(5.2,'<div><span class="cn">Porto-Vecchio</span><span class="cn">Bonifacio</span><span class="cn">Figari</span><span class="cn" style="color:#9aa6b2">+&#8239;5</span></div>','left')}
{E(6.0,'<div class="p">Inondations et coulées de boue du 4 au 6&#160;novembre.</div>')}
<div class="foot">Source&#8239;: {SRC_ARR}<br>{LEG}</div>'''))
S.append((7.8,12.3,'radial-gradient(1200px 900px at 80% 70%,#2a1430,#0a111f 70%)',f'''
{E(8.0,'<div class="pill" style="background:#f2b233;color:#0a111f">⚠️ CE QUE DIT LA LOI</div>')}
{E(8.3,'<div class="h" style="font-size:80px">Tes dégâts pro&#8239;: une franchise de</div>')}
{E(8.8,'<div style="font-weight:900;font-size:300px;line-height:0.85;color:#ff6b5e;letter-spacing:-0.04em">10&#8239;%</div>','slam')}
{E(9.4,'<div class="chip" style="background:#ffe9e7;color:#d63b2f">minimum 1&#160;140&#8239;€</div>','pop')}
{E(10.2,'<div class="row"><div class="ic">🧮</div><div><div class="t">Exemple&#8239;: 8&#160;000&#8239;€ de dégâts</div><div class="s">10&#8239;% = 800&#8239;€ → c’est le minimum qui s’applique&#8239;: <b style="color:#ff6b5e">1&#160;140&#8239;€ à ta charge</b></div></div></div>','left')}
<div class="foot">Source&#8239;: Code des assurances, annexe I à l’art. A125-1 · entreprendre.service-public.gouv.fr<br>{LEG}</div>'''))
S.append((12.3,17.0,'radial-gradient(1200px 900px at 20% 70%,#10264a,#0a111f 70%)',f'''
{E(12.5,'<div class="pill" style="background:#7fa2ff;color:#0a111f">🔎 DANS TON CONTRAT</div>')}
{E(12.8,'<div class="h">Tes jours de fermeture&#8239;?</div>')}
{E(13.4,'<div style="align-self:flex-start"><div style="border:12px solid #ff4d4d;color:#ff4d4d;font-weight:900;font-size:90px;line-height:1;white-space:nowrap;letter-spacing:-0.03em;padding:20px 40px;border-radius:24px;transform:rotate(-6deg);margin:30px 0">PAS AUTOMATIQUE</div></div>','stamp')}
{E(14.3,'<div class="h" style="font-size:66px">Couverts seulement si ton contrat a la garantie <span style="color:#19c99a">«&#160;perte d’exploitation&#160;»</span>.</div>')}
{E(15.3,'<div class="row"><div class="ic">⏳</div><div><div class="t">Franchise&#8239;: 3 jours ouvrés</div><div class="s">minimum 1&#160;140&#8239;€</div></div></div>','left')}
<div class="foot">Source&#8239;: Code des assurances, art. L125-1 et A125-1 · service-public.gouv.fr<br>{LEG}</div>'''))
S.append((17.0,21.5,'radial-gradient(1200px 900px at 70% 30%,#3a2a10,#0a111f 70%)',f'''
{E(17.2,'<div class="pill" style="background:#2f6bff">⏱️ LE CHRONO TOURNE</div>')}
{E(17.5,'<div class="h" style="font-size:76px">Déclare à ton assureur au plus tard</div>')}
{E(17.9,'<div style="display:flex;align-items:baseline;gap:30px"><span id="cnt2" style="font-weight:900;font-size:380px;line-height:0.85;color:#ff6b5e;letter-spacing:-0.04em">30</span><span class="h" style="font-size:90px">jours</span></div>','pop')}
{E(18.9,'<div class="p" style="font-size:44px">après la parution de l’arrêté au Journal officiel.</div>')}
{E(19.6,'<div class="row" style="border-color:#ff6b5e"><div class="ic">🗓️</div><div><div class="t">Ici&#8239;: jusqu’au 21&#160;décembre</div><div class="s">pour les 8 communes (JO du 21/11)</div></div></div>','left')}
<div class="foot">Source&#8239;: service-public.gouv.fr · {SRC_ARR}<br>{LEG}</div>'''))
S.append((21.5,27.0,'radial-gradient(1200px 900px at 50% 40%,#0f3d3a,#0a111f 70%);gap:28px',f'''
{E(21.7,'<div class="h" style="font-size:78px">Tu ne sais pas<br>ce que dit <span style="color:#19c99a">ton</span><br>contrat&#8239;?</div>')}
{E(22.4,'<div class="pill" style="background:#2f6bff">BIENTÔT · L’APPLI CLEARINSURE</div>','pop')}
{E(22.8,'<div class="row"><div class="ic">1️⃣</div><div class="t">Tu ajoutes ton contrat</div></div>','left')}
{E(23.3,'<div class="row"><div class="ic">2️⃣</div><div class="t">Tu vois ce qui est couvert</div></div>','left')}
{E(23.8,'<div class="row"><div class="ic">3️⃣</div><div class="t">Un pro si besoin</div></div>','left')}
{E(24.4,'<div style="background:#12a982;border-radius:26px;padding:26px 34px;text-align:center"><div style="font-weight:800;font-size:64px">100&#8239;% gratuit</div><div style="font-size:32px;margin-top:8px;line-height:1.35">Pour aider les assurés. Ça ne te coûte rien&#8239;:<br>ça t’aide à mieux te protéger.</div></div>','pop')}
<div class="foot">{LEG}</div>'''))
DUR=27.0
html='<div id="v"><div id="bar"></div>'+LOGO+FREE+''.join(f'<div class="sc" data-a="{a}" data-b="{b}" style="background:{bg}">{c}</div>' for a,b,bg,c in S)+'</div>'
JS="""window.setT=function(T){const ez=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
document.getElementById('bar').style.width=(T/%s*100)+'%%';
document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.a,b=+s.dataset.b;let o=1,x=0;
 if(T<a||T>=b+0.25){s.style.display='none';return} s.style.display='flex';
 const ki=ez((T-a)/0.25); if(a>0){x=(1-ki)*1080} if(T>=b){const ko=ez((T-b)/0.25);x=-ko*300;o=1-ko}
 s.style.transform=`translateX(${x}px)`;s.style.opacity=o;s.style.zIndex=T>=b?1:2;});
document.querySelectorAll('.e').forEach(e=>{const t=+e.dataset.t,k=e.dataset.k;const p=ez((T-t)/(k=='slam'?0.22:0.4));e.style.opacity=Math.min(1,p*1.5);
 if(k=='slam')e.style.transform=`scale(${1.35-0.35*p})`;else if(k=='pop')e.style.transform=`scale(${0.8+0.2*p})`;
 else if(k=='stamp')e.style.transform=`scale(${2.2-1.2*p})`;else if(k=='left')e.style.transform=`translateX(${(1-p)*-120}px)`;else e.style.transform=`translateY(${(1-p)*40}px)`;
 e.style.transformOrigin='left center'});
const c=document.getElementById('cnt');const kc=Math.max(0,Math.min(1,(T-4.2)/0.8));c.textContent=String(Math.max(1,Math.round(1+7*ez(kc))));
const c2=document.getElementById('cnt2');const k2=Math.max(0,Math.min(1,(T-17.9)/0.9));c2.textContent=String(Math.max(1,Math.round(1+29*ez(k2))));
const sh=document.getElementById('v');let shk=0;[[0.45],[1.05],[1.65],[8.8],[13.4]].forEach(([t])=>{if(T>=t&&T<t+0.18)shk=(1-(T-t)/0.18)*14});sh.style.transform=`translate(${shk*Math.sin(T*90)}px,${shk*Math.cos(T*70)}px)`;}"""%DUR
open('reel.html','w').write(f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{html}</body></html>')
os.makedirs('fr',exist_ok=True);[os.remove('fr/'+x) for x in os.listdir('fr')]
import sys
frames=[int(a) for a in sys.argv[1:]] if len(sys.argv)>1 else range(int(30*DUR))
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
    pg.goto('file://'+os.path.abspath('reel.html'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300);pg.evaluate(JS)
    for n in frames: pg.evaluate(f'setT({n/30})');pg.screenshot(path=f'fr/{n:04d}.png')
    b.close()
if len(sys.argv)>1: sys.exit()
y=np.zeros((int(sr*DUR)+sr,2))
def tac(t0,amp):
    i=int(t0*sr);L=int(0.06*sr);t=np.arange(L)/sr; s=(np.sin(2*np.pi*120*t)*np.exp(-t*60)+sosfilt(butter(2,3000,'highpass',fs=sr,output='sos'),rs.randn(L))*np.exp(-t*300)*0.5)*amp; y[i:i+L,0]+=s;y[i:i+L,1]+=s
def kick(t0,amp):
    i=int(t0*sr);L=int(0.25*sr);t=np.arange(L)/sr; f=50+90*np.exp(-t*30); s=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-t*12)*amp; y[i:i+L,0]+=s;y[i:i+L,1]+=s
def hat(t0,amp):
    i=int(t0*sr);L=int(0.04*sr);s=sosfilt(butter(2,7000,'highpass',fs=sr,output='sos'),rs.randn(L))*np.exp(-np.arange(L)/sr*120)*amp; y[i:i+L,0]+=s;y[i:i+L,1]+=s
def tick(t0,amp):
    i=int(t0*sr);L=int(0.015*sr);t=np.arange(L)/sr;s=np.sin(2*np.pi*2400*t)*np.exp(-t*400)*amp;y[i:i+L,0]+=s;y[i:i+L,1]+=s
bpm=0.5
for k in np.arange(0,DUR-0.3,bpm): kick(k,0.35); hat(k+bpm/2,0.06)
for a,b_,bg,c in S[1:]: whoosh(y,a-0.15,0.25)
for t in [0.45,1.05,1.65,8.8,13.4]: tac(t,0.9)
for t in [2.35,4.2,17.9,22.4,24.4]: tac(t,0.45)
for t in [5.2,9.4,10.2,15.3,19.6,22.8,23.3,23.8]: tac(t,0.3)
for k in range(8): tick(4.2+k*0.1,0.22)
for k in range(9): tick(17.9+k*0.1,0.25)
for t in np.arange(18.9,21.4,0.5): tick(t,0.12)
bell(y,24.4,1318.5,0.3);bell(y,24.52,1975.5,0.25)
y=y[:int(sr*DUR)]; y=y/np.max(np.abs(y))*0.85
w=wave.open('a.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype('<i2').tobytes());w.close()

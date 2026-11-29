# Version ACTU courte (série « Ce qui change pour toi ») : en-tête ACTU fixe, 5 écrans d'une idée, fin bouton signature.
import os,subprocess,wave,numpy as np,sys
from scipy.signal import butter,sosfilt
from playwright.sync_api import sync_playwright
exec(open('lib_anim.py',encoding='utf-8').read())          # CSS, LOGO, BTN, JS
exec(open('lib_tail.py',encoding='utf-8').read().split('def build')[0])  # sons
H=1350
SRC_SP='Source&#8239;: service-public.gouv.fr'
SRC_D='Source&#8239;: décret n°&nbsp;2026-858 du 11/09/2026'
SRC_L='Sources&#8239;: Code de la sécurité sociale, art. L871-1 (contrats «&nbsp;responsables&nbsp;»)&nbsp;; DREES 2024'
LEG='Information générale, pas un conseil en assurance.'
def lab(t,col='#dc483c',fg='#fff'): return f'<div style="align-self:flex-start;background:{col};color:{fg};font-weight:800;font-size:30px;letter-spacing:3px;padding:12px 26px;border-radius:999px">{t}</div>'
SC=[
(0.0,3.6,SRC_SP,f'''
<h1 class="it" data-t="0.35" style="font-size:104px">Médecin, pharmacie&#8239;:</h1>
<h1 class="it" data-t="1.0" style="font-size:104px;color:#dc483c">ce que ta mutuelle ne&nbsp;rembourse&nbsp;pas.</h1>'''),
(3.6,7.8,SRC_SP,f'''
<div class="it" data-t="3.8" style="display:flex">{lab('🩺 À CHAQUE FOIS','#2a5ef5')}</div>
<div class="it card" data-t="4.2" style="flex-direction:row;align-items:center;gap:36px;padding:34px 44px"><div style="font-weight:900;font-size:130px;color:#dc483c;white-space:nowrap;line-height:1">2&nbsp;€</div><div style="font-weight:800;font-size:50px;line-height:1.15">par consultation chez le médecin</div></div>
<div class="it card" data-t="5.0" style="flex-direction:row;align-items:center;gap:36px;padding:34px 44px"><div style="font-weight:900;font-size:130px;color:#dc483c;white-space:nowrap;line-height:1">1&nbsp;€</div><div style="font-weight:800;font-size:50px;line-height:1.15">par boîte de médicaments</div></div>
<div class="it" data-t="5.8" style="font-size:40px;font-weight:600;color:#3b4658">Retenus par la Sécu sur ton remboursement.</div>'''),
(7.8,11.6,'Calcul&#8239;: 2&nbsp;€ + 3 × 1&nbsp;€ · '+SRC_SP,f'''
<div class="it" data-t="8.0" style="display:flex">{lab('🧮 EXEMPLE','#f2b233','#0b1220')}</div>
<h1 class="it" data-t="8.35" style="font-size:80px">1 consultation + 3&nbsp;boîtes</h1>
<div class="it" data-t="9.1" data-k="pop" style="font-weight:900;font-size:260px;line-height:.95;color:#dc483c;letter-spacing:-0.04em;white-space:nowrap">=&nbsp;5&nbsp;€</div>
<h1 class="it" data-t="9.7" style="font-size:80px">de ta poche.</h1>'''),
(11.6,15.6,SRC_D,f'''
<div class="it" data-t="11.8" style="display:flex">{lab('📈 CE QUI CHANGE')}</div>
<h1 class="it" data-t="12.15" style="font-size:72px">Le maximum par an et par personne&#8239;:</h1>
<div class="it" data-t="12.8" data-k="pop" style="display:flex;align-items:center;gap:28px;white-space:nowrap"><span style="font-weight:800;font-size:110px;color:#98a2b3;text-decoration:line-through;text-decoration-thickness:10px">100&nbsp;€</span><span style="font-size:90px;color:#3b4658">→</span><span id="cnt" style="font-weight:900;font-size:190px;color:#dc483c;letter-spacing:-0.04em">140&nbsp;€</span></div>'''),
(15.6,19.4,SRC_L,f'''
<div class="it" data-t="15.8" style="display:flex">{lab('⚠️ TA MUTUELLE','#f2b233','#0b1220')}</div>
<div class="it" data-t="16.3" data-k="stamp" style="align-self:flex-start"><div style="border:12px solid #dc483c;color:#dc483c;font-weight:900;font-size:104px;line-height:1.05;letter-spacing:-0.03em;padding:22px 38px;border-radius:24px;transform:rotate(-4deg);margin:24px 0">NE LES REMBOURSE PAS</div></div>
<h1 class="it" data-t="17.2" style="font-size:66px">C’est la règle pour <span style="color:#0e8a6a">la grande majorité des&nbsp;mutuelles.</span></h1>'''),
(19.4,99,'Sources&#8239;: décret n°&nbsp;2026-858&nbsp;; service-public.gouv.fr',f'''
<div class="it" data-t="19.6" style="display:flex;gap:26px;align-items:flex-start;background:#0b1220;border-radius:32px;padding:40px 44px"><svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#7fe0c0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg><div style="display:flex;flex-direction:column;gap:12px"><div style="font-weight:800;font-size:28px;letter-spacing:3px;color:#7fe0c0">BIENTÔT · L’APPLI CLEARINSURE</div><div style="font-size:50px;line-height:1.2;color:#f6f7f9;font-weight:700">Ton reste à charge santé, en&nbsp;clair.</div><div style="font-size:34px;font-weight:800;color:#7fe0c0">100&nbsp;% gratuit, pour toujours.</div><div style="font-size:28px;color:#c9d3dc">Pour aider les assurés. Ça ne te coûte rien&#8239;: ça t’aide à mieux te protéger.</div></div></div>
<div class="it" data-t="20.3" style="margin-top:10px">{BTN.replace('class="blk" id="ctaw"','id="ctaw"')}</div>'''),
]
T0=20.6; DUR=T0+3.5
TICK='CE QUI CHANGE POUR TOI · SANTÉ · FRANCHISES MÉDICALES · MÉDECIN · PHARMACIE · '*5
HEAD=f'''<div style="position:absolute;left:80px;right:80px;top:52px;z-index:5;display:flex;flex-direction:column;gap:20px">
<div style="display:flex;align-items:center;justify-content:space-between">{LOGO}<div style="background:#12a982;color:#fff;font-weight:800;font-size:27px;padding:12px 22px;border-radius:16px">100&nbsp;% gratuit · pour toujours</div></div>
<div style="position:relative;overflow:hidden;background:#0b1220;border-radius:18px;height:60px;display:flex;align-items:center"><div style="position:absolute;left:0;top:0;bottom:0;z-index:2;background:#dc483c;color:#fff;font-weight:800;font-size:28px;letter-spacing:3px;padding:0 26px;display:flex;align-items:center">ACTU</div><div id="tick" style="white-space:nowrap;color:#f6f7f9;font-weight:700;font-size:26px;letter-spacing:2px;padding-left:180px">{TICK}</div></div>
<div style="display:flex;align-items:center;gap:18px"><div style="background:#2a5ef5;color:#fff;font-weight:800;font-size:28px;letter-spacing:3px;padding:10px 22px;border-radius:999px">SANTÉ</div><div style="font-weight:800;font-size:30px;letter-spacing:2px;color:#dc483c">DEPUIS LE 1ER OCTOBRE 2026</div></div></div>
<div id="bar" style="position:absolute;left:0;top:0;height:10px;background:linear-gradient(90deg,#2f6bff,#12a982);z-index:9"></div>'''
body=''.join(f'<div class="sc" data-a="{a}" data-b="{b}" style="position:absolute;left:0;right:0;top:300px;bottom:120px;padding:0 80px;display:flex;flex-direction:column;justify-content:center;gap:34px">{c}</div><div class="ft" data-a="{a}" data-b="{b}" style="position:absolute;left:80px;right:80px;bottom:44px;font-size:22px;line-height:1.45;color:#667085">{src}<br>{LEG}</div>' for a,b,src,c in SC)
page=f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body><div id="v" style="position:relative;width:1080px;height:{H}px;overflow:hidden;background:#f6f7f9;color:#0b1220;font-family:DM Sans,sans-serif">{HEAD}{body}</div></body></html>'
open('caro/actu.html','w',encoding='utf-8').write(page)
JSB=JS.replace("window.setup=()=>{window.B=[...document.querySelectorAll('.blk')];};","").replace("B.forEach((e,i)=>{const k=ez((T-(0.3+i*STEP))/0.8);e.style.opacity=k;e.style.transform=`translateY(${(1-k)*50}px)`;});","")
JS2="""window.setS=(T)=>{const ez=x=>{x=Math.max(0,Math.min(1,x));return 1-Math.pow(1-x,3)};
document.getElementById('bar').style.width=(T/%s*100)+'%%';document.getElementById('tick').style.transform=`translateX(${-T*90}px)`;
document.querySelectorAll('.sc,.ft').forEach(s=>{const a=+s.dataset.a,b=+s.dataset.b;if(T<a||T>=b+0.25){s.style.display='none';return}s.style.display='flex';if(s.classList.contains('ft'))s.style.display='block';
 let x=0,o=1;const ki=ez((T-a)/0.3);if(a>0)x=(1-ki)*-1080;if(T>=b){const ko=ez((T-b)/0.25);x=ko*400;o=1-ko}s.style.transform=`translateX(${x}px)`;s.style.opacity=o;});
document.querySelectorAll('.it').forEach(e=>{const t=+e.dataset.t,k=e.dataset.k||'up';const p=ez((T-t)/0.4);e.style.opacity=Math.min(1,p*1.5);
 if(k=='pop')e.style.transform=`scale(${0.8+0.2*p})`;else if(k=='stamp')e.style.transform=`scale(${2.0-1.0*p})`;else e.style.transform=`translateX(${(1-p)*-60}px)`;e.style.transformOrigin='left center'});
const c=document.getElementById('cnt');const kc=Math.max(0,Math.min(1,(T-12.8)/0.9));c.textContent=Math.round(100+40*ez(kc))+'\\u00a0€';};0;"""%DUR
frames=[int(a) for a in sys.argv[1:]] if len(sys.argv)>1 else range(int(30*DUR))
os.makedirs('fra',exist_ok=True);[os.remove('fra/'+x) for x in os.listdir('fra')]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':H},device_scale_factor=1)
    pg.goto('file://'+os.path.abspath('caro/actu.html'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300);pg.evaluate(JSB);pg.evaluate(JS2)
    for n in frames:
        T=n/30;pg.evaluate(f'setS({T})');pg.evaluate(f'setT({T},1,{T0})');pg.screenshot(path=f'fra/{n:04d}.png')
    b.close()
if len(sys.argv)>1: sys.exit()
y=np.zeros((int(sr*DUR)+sr,2))
def tac(t0,amp):
    i=int(t0*sr);L=int(0.05*sr);t=np.arange(L)/sr;s=(np.sin(2*np.pi*180*t)*np.exp(-t*90)+sosfilt(butter(2,3000,'highpass',fs=sr,output='sos'),rs.randn(L))*np.exp(-t*400)*0.4)*amp;y[i:i+L,0]+=s;y[i:i+L,1]+=s
for j,f in enumerate([783.99,1046.5,1318.5]): bell(y,0.05+j*0.12,f,0.35*(0.8 if j<2 else 1),dec=7)
for a,b_,s_,c in SC[1:]: whoosh(y,a-0.1,0.14)
for t in [0.35,1.0,4.2,5.0,8.35,9.1,9.7,12.8,16.3,17.2,19.6,20.3]: tac(t,0.5 if t in (9.1,12.8,16.3) else 0.3)
for k in range(9): i=int((12.8+k*0.1)*sr);L=int(0.012*sr);tt=np.arange(L)/sr;s=np.sin(2*np.pi*2400*tt)*np.exp(-tt*500)*0.15;y[i:i+L,0]+=s;y[i:i+L,1]+=s
mclick(y,T0+0.70,0.7);bell(y,T0+0.82,1318.5,0.5);bell(y,T0+0.93,1975.5,0.45)
y=y[:int(sr*DUR)];y=y/np.max(np.abs(y))*0.8
w=wave.open('actu.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i','fra/%04d.png','-i','actu.wav','-shortest','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-c:a','aac','-b:a','192k','-movflags','+faststart','out/29-11-Reel-franchises-medicales-actu.mp4'],check=True)
print('ok',DUR)

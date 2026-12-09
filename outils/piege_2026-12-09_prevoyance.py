import sys
exec(open('lib_anim.py',encoding='utf-8').read())
exec(open('lib_tail.py',encoding='utf-8').read().split('def build')[0])
H=1350
LOGOB=LOGO.replace('width="70" height="70"','width="84" height="84"').replace('font-size:50px','font-size:60px')
PAST='<div style="background:#12a982;color:#fff;font-weight:800;font-size:28px;padding:12px 24px;border-radius:16px">100&nbsp;% gratuit</div>'
HEAD=f'<div style="display:flex;justify-content:space-between;align-items:center">{LOGOB}{PAST}</div>'
CHIP=lambda t,bg,fg: f'<div style="background:{bg};color:{fg};font-weight:800;font-size:38px;padding:10px 24px;border-radius:20px;white-space:nowrap">{t}</div>'
BTNS=BTN.replace('class="blk" id="ctaw" style="display:flex;justify-content:center"','class="blk" id="ctaw" style="display:flex;justify-content:center;margin-top:6px"')
TIP=lambda t: f'''<div class="blk" style="display:flex;gap:22px;align-items:flex-start;background:#0b1220;border-radius:28px;padding:26px 34px"><svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#7fe0c0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="flex:none"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg><div style="display:flex;flex-direction:column;gap:8px"><div style="font-weight:800;font-size:24px;letter-spacing:3px;color:#7fe0c0">L’ASTUCE CLEARINSURE</div><div style="font-size:32px;line-height:1.3;color:#f6f7f9">{t}</div><div style="font-size:26px;font-weight:700;color:#7fe0c0">100&nbsp;% gratuit · ça t’aide à mieux te protéger.</div></div></div>'''
HTML=f'''<div class="s" style="height:{H}px;padding:46px 70px 30px;gap:16px">{HEAD}
<div style="display:flex;align-items:center;gap:20px"><div style="background:#dc483c;color:#fff;font-weight:800;font-size:30px;letter-spacing:2px;padding:14px 28px;border-radius:999px">LE PIÈGE</div><div style="font-weight:700;font-size:27px;letter-spacing:2px;color:#667085">SAISON 1 · ÉP. 1/8 · PRÉVOYANCE</div></div>
<h1 class="blk" style="font-size:66px">Ta prévoyance ne paie pas toujours <span style="color:#dc483c">dès le 1<sup style="font-size:.55em">er</sup>&nbsp;jour d’arrêt.</span></h1>
<div class="card blk" style="padding:26px 40px;gap:12px"><div style="display:flex;align-items:center;gap:16px">{CHIP('Franchise 30&nbsp;j','#e8efff','#2a5ef5')}<div style="font-size:48px;font-weight:800;color:#667085">+</div>{CHIP('Arrêt 21&nbsp;j','#e8efff','#2a5ef5')}<div style="font-size:48px;font-weight:800;color:#667085">=</div></div>
<div style="display:flex;align-items:baseline;gap:24px"><div id="zero" style="font-weight:800;font-size:150px;line-height:.9;letter-spacing:-0.04em;color:#dc483c">0&nbsp;€</div><div style="font-size:40px;font-weight:800;line-height:1.1">versé par<br>ton contrat</div></div>
<div style="font-size:23px;color:#667085;margin-top:-6px">Exemple&#8239;: la franchise change d’un contrat à l’autre.</div></div>
<div class="card blk" style="background:#e7f7f1;padding:26px 40px;gap:6px"><div class="p" style="font-size:37px;line-height:1.25"><b style="color:#0e8a6a">Le réflexe&#8239;:</b> cherche «&nbsp;franchise&nbsp;» dans ton contrat&#8239;: combien de jours, <b style="white-space:nowrap">en maladie et en accident&#8239;?</b></div></div>
{TIP('Bientôt dans l’appli&#8239;: <b>dès quel jour d’arrêt tu es indemnisé(e)</b>, en clair.').replace('font-size:28px;line-height:1.3','font-size:32px;line-height:1.3').replace('font-size:22px;font-weight:700;color:#7fe0c0">100 % gratuit.','font-size:26px;font-weight:700;color:#7fe0c0">100&nbsp;% gratuit · Ça ne te coûte rien&#8239;: ça t’aide à mieux te protéger.')}
{BTNS}
<div style="margin-top:auto;font-size:19px;color:#667085">Sources : Alptis, guide « Franchise en assurance prévoyance » (2026) ; France Épargne, « Délai de carence ou franchise en prévoyance » (2026) · Information générale, pas un conseil en assurance.</div></div>'''
JS2=JS.replace("B.forEach((e,i)=>{const k=ez((T-(0.3+i*STEP))/0.8);e.style.opacity=k;e.style.transform=`translateY(${(1-k)*50}px)`;});",
"""B.forEach((e,i)=>{const k=ez((T-(0.3+i*STEP))/0.7);e.style.opacity=k;e.style.transform=`scale(${0.9+0.1*k})`;});
 const z=document.getElementById('zero'); const iz=B.findIndex(b=>b.contains(z)); const tz=T-(0.3+iz*STEP)-0.9;
 const sh=(tz>0&&tz<0.35)?Math.sin(tz*60)*6*(1-tz/0.35):0; const sc=tz<0?1.35:tz<0.25?1.35-0.35*(tz/0.25):1;
 z.style.display='inline-block'; z.style.transformOrigin='left bottom'; z.style.transform=`translateX(${sh}px) scale(${sc})`; z.style.opacity=tz<0?0:1;""")
def tac(y,t0,amp):
    i=int(t0*sr);L=int(0.05*sr);t=np.arange(L)/sr; s=(np.sin(2*np.pi*180*t)*np.exp(-t*90)+sosfilt(butter(2,3000,'highpass',fs=sr,output='sos'),rs.randn(L))*np.exp(-t*400)*0.4)*amp
    y[i:i+L,0]+=s;y[i:i+L,1]+=s
def tickr(y,t0,amp,n=6,dur=0.9):
    for k in range(n):
        i=int((t0+k*dur/n)*sr);L=int(0.012*sr);t=np.arange(L)/sr; s=np.sin(2*np.pi*(2400 if k%2==0 else 1800)*t)*np.exp(-t*500)*amp; y[i:i+L,0]+=s;y[i:i+L,1]+=s
def thud(y,t0,amp):
    i=int(t0*sr);L=int(0.4*sr);t=np.arange(L)/sr; s=np.sin(2*np.pi*(70+60*np.exp(-t*20))*t)*np.exp(-t*8)*amp; y[i:i+L,0]+=s;y[i:i+L,1]+=s
STEP=1.4
def page():
    return f'<!doctype html><html lang=fr><head><meta charset=utf-8><style>{CSS}</style></head><body>{HTML}</body></html>'
if sys.argv[1]=='preview':
    open('caro/b.html','w',encoding='utf-8').write(page())
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':H})
        pg.goto('file://'+os.path.abspath('caro/b.html'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300);pg.screenshot(path='preview.png')
        print(pg.evaluate("document.querySelector('.s').scrollHeight"))
        b.close()
else:
    name='09-12-Piege-S1E1-prevoyance-franchise'
    open('caro/b.html','w',encoding='utf-8').write(page())
    fr='fr_v';os.makedirs(fr,exist_ok=True);[os.remove(f'{fr}/{x}') for x in os.listdir(fr)]
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1080,'height':H},device_scale_factor=1)
        pg.goto('file://'+os.path.abspath('caro/b.html'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(300);pg.evaluate(JS2);pg.evaluate('setup()')
        nb=pg.evaluate('B.length');T0=0.3+(nb-1)*STEP+0.3;DUR=T0+3.5
        for n in range(int(30*DUR)):
            pg.evaluate(f"setT({n/30},{STEP},{T0})");pg.screenshot(path=f'{fr}/{n:04d}.png')
        b.close()
    y=np.zeros((int(sr*DUR),2))
    for i in range(nb-1): tac(y,0.3+i*STEP,0.5)
    iz=1; tickr(y,0.3+iz*STEP+0.05,0.2,n=6,dur=0.8); thud(y,0.3+iz*STEP+0.9,0.9); tac(y,0.3+iz*STEP+0.9,0.6)
    mclick(y,T0+0.70,0.7);bell(y,T0+0.82,1318.5,0.5);bell(y,T0+0.93,1975.5,0.45)
    y=y/np.max(np.abs(y))*0.8;w=wave.open(f'{fr}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((y*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate','30','-i',f'{fr}/%04d.png','-i',f'{fr}.wav','-shortest','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','veryfast','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out/{name}.mp4'],check=True)
    print(name,nb,round(DUR,1))

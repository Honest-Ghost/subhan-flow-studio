import sys,json,numpy as np,soundfile as sf,librosa,scipy.signal as ss
sys.path.insert(0,'.'); from sfx import *
OFF=0.574; V='/tmp/claude-0/-home-user/382567d2-59ae-5c67-9b60-dca961a9935e/scratchpad/voice/out5/'
mus,_=librosa.load('/mnt/user-data/uploads/Subhan The Ghost Returns/SUBHAN_CLAUDE_CODE_STARTER/assets/music/sajan sajan batman remix.opus',sr=SR,mono=False)
N=mus.shape[1]; sfxL=np.zeros(N); dia=np.zeros(N); amb=np.zeros(N); gain=np.ones(N)
events=[]
def put(buf,x,t,g=1.0,label=None,kind=None):
    i=int(t*SR); j=min(N,i+len(x)); buf[i:j]+=g*x[:j-i]
    if label: events.append((round(t-OFF,2),kind,label))
def duck(t0,t1,db,ramp=0.3):
    g=10**(db/20); i0,i1=int(t0*SR),int(t1*SR); r=int(ramp*SR)
    gain[i0:i1]=np.minimum(gain[i0:i1],g)
    gain[i0-r:i0]=np.minimum(gain[i0-r:i0],np.linspace(1,g,r)); gain[i1:i1+r]=np.minimum(gain[i1:i1+r],np.linspace(g,1,r))
def voice(f,pa=False,tmax=None):
    y,sr=sf.read(V+f)
    if tmax: y=y[:int(tmax*sr)]*np.r_[np.ones(int(tmax*sr)-int(0.08*sr)),np.linspace(1,0,int(0.08*sr))][:len(y[:int(tmax*sr)])]
    y=librosa.resample(y,orig_sr=sr,target_sr=SR)
    if pa: y=sat(bp(y,350,3800,3)*2,2); y=np.convolve(y,np.r_[1,np.zeros(int(0.09*SR)),0.35])[:len(y)+int(0.1*SR)]
    y,_=librosa.effects.trim(y,top_db=35); return norm(y,0.8)
# ---- intro ambience: rain + drips from 0 until fight
put(amb,rain(40),0.0,0.5)
# ---- boots on the 1.46 s pulse
boots=[3.04+1.4615*k for k in range(13)]
for k,t in enumerate(boots): put(sfxL,boot_puddle(),t,0.65+0.03*k,'Boot lands (DHUM %d)'%(k+1),'boot')
# ---- Subhan's line from the dark, music dips
duck(21.4,26.6,-7)
put(dia,voice('d_subhan_chhod.wav',tmax=1.5),21.9,0.9,'SUBHAN (O.S.): "Samreen ko chhod do."','dialogue')
put(dia,voice('d_subhan_chot.wav',tmax=1.62),24.0,0.9,'SUBHAN (O.S.): "Kisi ko chot nahi aayegi."','dialogue')
# ---- strobe reveal on the 27.86 hit
put(sfxL,strobe(),27.86,0.9,'STROBE FIRES: Subhan revealed (hold)','reveal')
put(dia,voice('d_rehan_maaro.wav',pa=True,tmax=0.75),29.1,0.85,'REHAN (PA): "Maaro."','dialogue')
# ---- gunfire
t=30.0; rngg=np.random.default_rng(3); n=0
while t<34.3:
    k='shotgun' if rngg.random()<0.3 else 'pistol'; put(sfxL,gunshot(k),t,0.7 if k=='pistol' else 0.85); n+=1
    t+=rngg.uniform(0.12,0.38)
events.append((round(30.0-OFF,2),'gunfire','Guards open fire (%d shots, to %.1f s)'%(n,34.3-OFF)))
duck(29.9,34.6,-4)
# ---- FIGHT: hits on strong percussive onsets
on,st=np.load('onsets.npy'); rmsS=librosa.feature.rms(y=librosa.to_mono(mus),frame_length=2048,hop_length=SR)[0]
FIRST=36.65
k_=kick(); p_=punch(1.0); x=0.8*k_; x[:len(p_)]+=0.8*p_; put(sfxL,norm(x,1.0),FIRST,1.0,'FIRST FIST: Subhan punches Rehan\'s guard out of the dark','hit-first')
put(sfxL,whoosh(0.2),FIRST-0.17,0.8)
sel=[]; last=FIRST
for t,s in zip(on,st):
    if t<=FIRST+0.25 or t>243: continue
    if s<5.0 or t-last<0.28 or rmsS[min(int(t),len(rmsS)-1)]<0.07: continue
    sel.append((t,s)); last=t
falls=0; cyc=0; lastfall=FIRST
for i,(t,s) in enumerate(sel):
    nxt=sel[i+1][0] if i+1<len(sel) else t+5
    if s>=10: kind,x,lab='kick',kick(),'Heavy kick / body blow'
    elif s>=7.5: kind,x,lab='punch-heavy',punch(0.8),'Cross / hook'
    else:
        cyc+=1
        if cyc%5==0: kind,x,lab='block',clank(),'Armoured forearm block'
        else: kind,x,lab='punch',punch(0.35),'Jab'
    put(sfxL,whoosh(0.13+0.05*rng.random()),t-0.11,0.6)
    put(sfxL,x,t,0.85,lab,kind)
    if nxt-t>0.9 and s>=6.5 and falls<9 and t-lastfall>17:
        falls+=1; lastfall=t; put(sfxL,bodyfall(),t+0.35,0.8,'Guard goes down (%d of 9)'%falls,'down')
# ---- reverb on SFX bus (warehouse)
ir=reverb_ir(); wet=ss.fftconvolve(sfxL,ir)[:N]; sfxbus=sfxL+0.22*wet
diawet=ss.fftconvolve(dia,ir)[:N]; diabus=dia+0.12*diawet
music=mus*gain*0.62
mix=music+np.stack([sfxbus,sfxbus])*0.5+np.stack([diabus,diabus])*0.95+np.stack([amb,amb])*0.5*(np.arange(N)<int(36.6*SR))
mix=np.tanh(mix*1.1)/np.tanh(1.1)
a=int(OFF*SR); end=int(245.5*SR)
cut=lambda z:(z[...,a:end])
import os; os.makedirs('out',exist_ok=True)
sf.write('out/raw_mix.wav',cut(mix).T,SR,subtype='FLOAT')
sf.write('out/stem_music.wav',cut(music).T,SR,subtype='FLOAT'); sf.write('out/stem_sfx.wav',cut(sfxbus*0.5),SR,subtype='FLOAT'); sf.write('out/stem_dialogue.wav',cut(diabus*0.95),SR,subtype='FLOAT')
json.dump(events,open('out/events.json','w'))
print('events',len(events),'hits',len(sel),'falls',falls)

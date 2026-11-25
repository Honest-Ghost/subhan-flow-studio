import numpy as np, scipy.signal as ss
SR=44100
rng=np.random.default_rng(7)
def env(n,a,d):  # attack samples, decay tau seconds
    t=np.arange(n)/SR; e=np.exp(-t/d); e[:a]*=np.linspace(0,1,a); return e
def bp(x,lo,hi,o=2):
    b,a=ss.butter(o,[lo/(SR/2),min(hi/(SR/2),0.99)],'band'); return ss.lfilter(b,a,x)
def lp(x,f,o=2): b,a=ss.butter(o,f/(SR/2)); return ss.lfilter(b,a,x)
def hp(x,f,o=2): b,a=ss.butter(o,f/(SR/2),'high'); return ss.lfilter(b,a,x)
def sat(x,k=2.5): return np.tanh(k*x)/np.tanh(k)
def norm(x,p=0.9): return x/(np.max(np.abs(x))+1e-9)*p
def thump(f0,f1,dur,tau):
    n=int(dur*SR); t=np.arange(n)/SR; f=f1+(f0-f1)*np.exp(-t/0.03)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,20,tau)
def noise(dur): return rng.standard_normal(int(dur*SR))
def punch(heavy=0.5):
    d=0.35; body=thump(140+60*heavy,55,d,0.06+0.05*heavy)
    slap=bp(noise(d),900,4500)*env(int(d*SR),5,0.012)
    cloth=bp(noise(d),300,1500)*env(int(d*SR),40,0.05)*0.4
    x=sat(1.0*body+0.7*slap+cloth,2+2*heavy); return norm(x,0.6+0.35*heavy)
def kick():  # heavy boot into body
    d=0.5; x=thump(110,45,d,0.12)+0.5*bp(noise(d),200,1200)*env(int(d*SR),30,0.08)+0.5*bp(noise(d),1500,5000)*env(int(d*SR),4,0.01)
    return norm(sat(x,3),0.95)
def clank():  # armoured forearm block
    d=0.6; n=int(d*SR); t=np.arange(n)/SR; x=np.zeros(n)
    for f,a in [(620,1),(1475,.6),(2390,.4),(3810,.25)]: x+=a*np.sin(2*np.pi*f*(1+rng.uniform(-.02,.02))*t)
    x*=env(n,3,0.09); x+=0.8*thump(120,60,d,0.04)+0.5*bp(noise(d),2000,8000)*env(n,2,0.006)
    return norm(sat(x,2),0.7)
def whoosh(dur=0.16):
    n=int(dur*SR); x=noise(dur); out=np.zeros(n); seg=64
    for i in range(0,n,seg):
        c=300+2500*(i/n)**1.5; out[i:i+seg]=bp(x[max(0,i-512):i+seg],c,c*1.8)[-len(out[i:i+seg]):]
    return norm(out*np.hanning(n)**1.5,0.35)
def bodyfall():
    d=0.9; x=thump(80,40,d,0.15)+0.4*lp(noise(d),600)*env(int(d*SR),200,0.12)
    x2=np.zeros_like(x); k=int(0.14*SR); x2[k:]=0.5*thump(70,40,d,0.08)[:len(x)-k]
    return norm(sat(x+x2,2.5),0.85)
def boot_puddle():
    d=1.2; n=int(d*SR); x=thump(75,38,d,0.11)*1.0
    x+=0.35*lp(noise(d),400)*env(n,60,0.05)
    sp=hp(noise(d),1800)*env(n,30,0.07)*0.5   # splash
    for _ in range(8):  # droplets
        k=int(rng.uniform(0.05,0.5)*SR); f=rng.uniform(1500,4500); m=int(0.03*SR)
        tt=np.arange(m)/SR; sp[k:k+m]+=0.25*np.sin(2*np.pi*(f+f*3*tt)*tt)*np.exp(-tt/0.008)
    clk=np.zeros(n); k=int(0.02*SR); tt=np.arange(int(0.2*SR))/SR
    clk[k:k+len(tt)]=0.12*np.sin(2*np.pi*2900*tt)*np.exp(-tt/0.03)   # armour/buckle tick
    return norm(sat(x+sp+clk,2.2),0.95)
def gunshot(kind='pistol'):
    d=1.4 if kind=='shotgun' else 0.9; n=int(d*SR)
    crack=hp(noise(d),800)*env(n,2,0.004 if kind=='pistol' else 0.007)
    boom=thump(90 if kind=='shotgun' else 160,45,d,0.09 if kind=='shotgun' else 0.05)
    tail=lp(noise(d),1800)*env(n,100,0.25 if kind=='shotgun' else 0.15)*0.25
    return norm(sat(1.2*crack+boom+tail,3),0.9 if kind=='shotgun' else 0.75)
def strobe():
    d=1.0; n=int(d*SR); x=hp(noise(d),3000)*env(n,2,0.02)*0.6
    tt=np.arange(n)/SR; x+=0.25*np.sin(2*np.pi*3200*tt)*np.exp(-tt/0.4)   # capacitor whine tail
    x+=thump(60,35,d,0.2)*0.8
    return norm(sat(x,2),0.8)
def rain(dur):
    x=noise(dur); x=bp(x,400,9000,1)*0.08
    n=len(x); 
    for _ in range(int(dur*6)):
        k=rng.integers(0,n-2000); m=int(0.02*SR); tt=np.arange(m)/SR
        x[k:k+m]+=0.05*np.sin(2*np.pi*rng.uniform(2000,5000)*tt)*np.exp(-tt/0.006)
    return x
def reverb_ir(dur=1.6):
    n=int(dur*SR); t=np.arange(n)/SR; ir=rng.standard_normal(n)*np.exp(-t/0.35)
    ir=lp(ir,5000); ir[:int(0.012*SR)]=0; ir[0]=1; return ir/np.sqrt(np.sum(ir**2))

import sys,time,numpy as np,soundfile as sf,torch
from kokoro import KPipeline
torch.set_num_threads(4)
p=KPipeline(lang_code='h')
for line in open(sys.argv[1]):
    if not line.strip(): continue
    name,voice,speed,text=line.rstrip('\n').split('\t')
    t=time.time(); chunks=[a for _,_,a in p(text,voice=voice,speed=float(speed))]
    w=np.concatenate([c.numpy() if hasattr(c,'numpy') else c for c in chunks]); sf.write(f'out/{name}.wav',w,24000)
    print(name,round(len(w)/24000,1),'s audio in',round(time.time()-t,1),'s',flush=True)

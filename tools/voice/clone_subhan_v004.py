import time,torch,torchaudio as ta
_tl=torch.load
torch.load=lambda *a,**k: _tl(*a,**{**k,'map_location':torch.device('cpu')})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(4)
m=ChatterboxMultilingualTTS.from_pretrained(device=torch.device('cpu'))
lines=[('l1','मैं तुम्हारे जैसा नहीं बनूँगा! इसीलिए ज़िंदा हो।'),('l2','अरे, तुम तो मशीन की डॉक्टर हो!'),('l3','समरीन? तुम...!')]
for rn in ['B','C']:
  for ex,cfg in [(0.8,0.3),(1.15,0.25)]:
    for ln,txt in lines:
      n=f'sub_{rn}_ex{ex}_{ln}'; t=time.time(); torch.manual_seed(11)
      w=m.generate(txt,language_id='hi',audio_prompt_path=f'refs/ref_subhan_{rn}.wav',exaggeration=ex,cfg_weight=cfg)
      ta.save(f'out4/{n}.wav',w,m.sr); print('DONE',n,round(w.shape[-1]/m.sr,1),round(time.time()-t),flush=True)
print('ALLDONE')

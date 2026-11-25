import time,torch,torchaudio as ta
_tl=torch.load
torch.load=lambda *a,**k: _tl(*a,**{**k,'map_location':torch.device('cpu')})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(4)
m=ChatterboxMultilingualTTS.from_pretrained(device=torch.device('cpu'))
R='refs/ref_rehan.wav'; U='refs/ref_subhan.wav'; V='out/veena_vinaya.wav'
jobs=[
 ('s1_subhan_calm',U,0.5,0.5,'मैं तुम्हारे जैसा नहीं बनूँगा। इसीलिए ज़िंदा हो।'),
 ('s2_subhan_soft',U,0.6,0.5,'तुम तो मशीन की डॉक्टर हो।'),
 ('s3_subhan_shock',U,0.9,0.4,'समरीन? तुम...'),
 ('r1_rehan_menace',R,0.6,0.5,'तुम्हें लगा मैं अनपढ़ हूँ... तो बेवकूफ़ भी हूँ?'),
 ('r2_rehan_cold',R,0.5,0.5,'तीन साल तुमने मुझे डराया। एक महीना मैंने तुम्हें पढ़ा।'),
 ('r3_rehan_short',R,0.7,0.4,'दस मिनट काफ़ी हैं।'),
 ('m1_samreen_firm',V,0.9,0.4,'उसे छोड़ दो, रेहान।'),
]
for n,ref,ex,cfg,txt in jobs:
    t=time.time(); torch.manual_seed(7)
    w=m.generate(txt,language_id='hi',audio_prompt_path=ref,exaggeration=ex,cfg_weight=cfg)
    ta.save(f'out/{n}.wav',w,m.sr); print(n,round(w.shape[-1]/m.sr,1),'s in',round(time.time()-t),'s',flush=True)

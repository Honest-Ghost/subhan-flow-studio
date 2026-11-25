import torch,torch.nn.functional as F,glob
from openvoice.api import ToneColorConverter
from faster_whisper import WhisperModel
torch.set_num_threads(4)
c=ToneColorConverter('ckpt/converter/config.json',device='cpu'); c.load_ckpt('ckpt/converter/checkpoint.pth')
cos=lambda a,b: round(F.cosine_similarity(a.flatten(),b.flatten(),dim=0).item(),3)
pairs=[('src_samreen_line_hf_beta','ref_samreen_hf_alpha','samreen'),('src_subhan_line_hm_psi','ref_subhan_hm_omega','subhan'),('src_rehan_line_hm_omega','ref_rehan_hm_psi','rehan')]
for s,r,n in pairs:
    ss=c.extract_se([f'out/{s}.wav']); rs=c.extract_se([f'out/{r}.wav'])
    row=[n,'src',cos(ss,rs)]
    for tau in (0.1,0.3,0.6):
        o=f'out/conv_{n}_tau{tau}.wav'; c.convert(audio_src_path=f'out/{s}.wav',src_se=ss,tgt_se=rs,output_path=o,tau=tau,message='@MyShell')
        row+=[f'tau{tau}',cos(c.extract_se([o]),rs)]
    print(*row,flush=True)
w=WhisperModel('small',device='cpu',compute_type='int8')
for f in sorted(glob.glob('out/src_*.wav')+glob.glob('out/conv_*_tau0.3.wav')+glob.glob('out/conv_*_tau0.1.wav')):
    segs,_=w.transcribe(f,language='hi'); print(f.split('/')[-1],'|',' '.join(s.text for s in segs).strip(),flush=True)

import time,torch,torch.nn.functional as F
from openvoice.api import ToneColorConverter
torch.set_num_threads(4)
c=ToneColorConverter('ckpt/converter/config.json',device='cpu'); c.load_ckpt('ckpt/converter/checkpoint.pth')

def se(p): return c.extract_se([p])
pairs=[('src_samreen_line_hf_beta','ref_samreen_hf_alpha','conv_samreen'),
       ('src_subhan_line_hm_psi','ref_subhan_hm_omega','conv_subhan'),
       ('src_rehan_line_hm_omega','ref_rehan_hm_psi','conv_rehan')]
for s,r,o in pairs:
    t=time.time(); ss=se(f'out/{s}.wav'); rs=se(f'out/{r}.wav')
    c.convert(audio_src_path=f'out/{s}.wav',src_se=ss,tgt_se=rs,output_path=f'out/{o}.wav',message='@MyShell')
    cs=se(f'out/{o}.wav'); cos=lambda a,b: F.cosine_similarity(a.flatten(),b.flatten(),dim=0).item()
    print(o,'time',round(time.time()-t,1),'s | similarity to target: before',round(cos(ss,rs),3),'after',round(cos(cs,rs),3))

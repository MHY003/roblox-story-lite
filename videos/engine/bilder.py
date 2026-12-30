# Fotorealistische Bilder für ein Video (FLUX.2 klein 4B, Apache-2.0, läuft auf der CPU). Im Videoordner:
#   MODEL=/pfad/FLUX.2-klein-4B python ../engine/bilder.py [Name ...]   liest bilder.json {"stil":..,"held":..,"bilder":{name:prompt | {"p":prompt,"ref":name,"seed":n}}} -> bilder/<name>.png
import json,os,sys,gc,time,torch
from PIL import Image
from diffusers import Flux2KleinPipeline
M=os.environ['MODEL']; J=json.load(open('bilder.json')); os.makedirs('bilder',exist_ok=True); torch.set_num_threads(4)
B={k:(v if isinstance(v,dict) else {'p':v}) for k,v in J['bilder'].items()}
nur=sys.argv[1:]; todo=[k for k in B if (k in nur if nur else not os.path.exists(f'bilder/{k}.png'))]
if not todo: sys.exit('nichts zu tun')
W,H=J.get('groesse',[576,1024]); t=time.time()
p=Flux2KleinPipeline.from_pretrained(M,transformer=None,vae=None,torch_dtype=torch.bfloat16); E={}
with torch.no_grad():
    for k in todo: E[k]=p.encode_prompt(prompt=(B[k]['p'].replace('HELD',J['held'])+' '+J['stil']),device='cpu')[0]
del p; gc.collect(); print('Texte',round(time.time()-t),'s',flush=True)
p=Flux2KleinPipeline.from_pretrained(M,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16); p.set_progress_bar_config(disable=True)
for k in todo:
    t=time.time(); r=B[k].get('ref'); im=[Image.open(f'bilder/{r}.png').convert('RGB')] if r else None
    p(prompt_embeds=E[k],image=im,width=W,height=H,num_inference_steps=4,guidance_scale=1.0,generator=torch.Generator().manual_seed(B[k].get('seed',7))).images[0].save(f'bilder/{k}.png')
    print(k,round(time.time()-t),'s',flush=True)

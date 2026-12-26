import sys,time,json,gc,numpy as np,openvino as ov,os
from transformers import AutoTokenizer
from PIL import Image
core=ov.Core(); core.set_property({'ENABLE_MMAP':True})
jobs=json.load(open(sys.argv[1])); W,H=768,1344
os.makedirs('cache',exist_ok=True); 
t1=AutoTokenizer.from_pretrained('sdxl/tokenizer');t2=AutoTokenizer.from_pretrained('sdxl/tokenizer_2')
def run(d,tk):
    m=core.compile_model(f'sdxl/{d}/openvino_model.xml','CPU'); o=[]
    for n,s,p in jobs:
        ids=tk(p,padding='max_length',max_length=77,truncation=True,return_tensors='np').input_ids.astype(np.int64)
        r=m(ids); o.append([np.array(r[i]) for i in range(len(m.outputs))])
    if '-v' in sys.argv: print([(x.any_name,x.partial_shape) for x in m.outputs])
    return o
A=run('text_encoder',t1);gc.collect();B=run('text_encoder_2',t2);gc.collect()
def pick(o,dim): # penultimate hidden + pooled
    return o
u=core.read_model('sdxl/unet/openvino_model.xml')
if '-v' in sys.argv: print([(x.any_name,x.partial_shape) for x in u.inputs])
um=core.compile_model(u,'CPU',{'PERFORMANCE_HINT':'LATENCY'});del u;gc.collect();print('unet ready',flush=True)
b=np.linspace(0.00085**.5,0.012**.5,1000)**2; ac=np.cumprod(1-b); sg=((1-ac)/ac)**.5
ts=[999,499]; S=[sg[999],sg[499],0.0]
L=[]
for (n,s,p),a,bb in zip(jobs,A,B):
    t=time.time()
    ha=a[-2]; hb=bb[-2]; pooled=bb[0]
    emb=np.concatenate([ha,hb],-1).astype(np.float32)
    x=np.random.default_rng(s).standard_normal((1,4,H//8,W//8)).astype(np.float32)*(S[0]**2+1)**.5
    for i in range(2):
        e=um({'sample':(x/(S[i]**2+1)**.5).astype(np.float32),'timestep':np.array(ts[i],np.float32) if 0 else np.array(ts[i]),'encoder_hidden_states':emb,'text_embeds':pooled.astype(np.float32),'time_ids':np.array([[H,W,0,0,H,W]],np.float32)})[0]
        x=(x+e*(S[i+1]-S[i])).astype(np.float32)
    L.append(x);print(n,s,round(time.time()-t,1),flush=True)
del um;gc.collect()
v=core.compile_model('sdxl/vae_decoder/openvino_model.xml','CPU')
for (n,s,p),x in zip(jobs,L):
    r=v((x/0.13025).astype(np.float32))[0][0]
    Image.fromarray(((r.transpose(1,2,0)/2+.5).clip(0,1)*255).astype(np.uint8)).save(f'img/{n}_{s}.png')

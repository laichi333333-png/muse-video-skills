import subprocess, sys, time, os
t0=time.time()
print("installing voxcpm...", flush=True)
subprocess.check_call([sys.executable,"-m","pip","install","-q","voxcpm==2.0.3","soundfile"])
print(f"install done {time.time()-t0:.0f}s", flush=True)
import torch
print("cuda", torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else None, flush=True)
from voxcpm import VoxCPM
import soundfile as sf
t1=time.time()
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
print(f"model loaded {time.time()-t1:.0f}s sr={model.tts_model.sample_rate}", flush=True)

# 1 温柔御姐声音设计
text1 = "(温柔御姐，略带气声，说话轻柔缓慢，成熟女性)你好呀，今天也要好好照顾自己。累了就歇一会儿，我陪你慢慢来。"
t2=time.time()
wav1 = model.generate(text=text1, cfg_value=2.0, inference_timesteps=10)
sf.write("/content/voxcpm-yujie.wav", wav1, model.tts_model.sample_rate)
print(f"gen1 done {time.time()-t2:.0f}s len={len(wav1)/model.tts_model.sample_rate:.1f}s", flush=True)

# 2 东北话 + laughing 标签 - 尝试标签写法，若不支持也会生成
text2 = "(东北话，活泼女声，元气满满)[laughing]哥，昨晚不还说今儿要早起挣钱吗？钱咱先不挣，眼睛能不能先睁一下啊？"
t3=time.time()
try:
    wav2 = model.generate(text=text2, cfg_value=2.0, inference_timesteps=10)
except Exception as e:
    print("gen2 with tag failed", e, flush=True)
    text2b = "(东北话，活泼女声，元气满满，带着俏皮的笑意)哥，昨晚不还说今儿要早起挣钱吗？钱咱先不挣，眼睛能不能先睁一下啊？"
    wav2 = model.generate(text=text2b, cfg_value=2.0, inference_timesteps=10)
sf.write("/content/voxcpm-dongbei.wav", wav2, model.tts_model.sample_rate)
print(f"gen2 done {time.time()-t3:.0f}s len={len(wav2)/model.tts_model.sample_rate:.1f}s", flush=True)
print(f"TOTAL {time.time()-t0:.0f}s", flush=True)
print(os.listdir("/content"))

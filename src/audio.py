import sounddevice as sd
import numpy as np

def callback(indata, frames, time, status):
    volume_norm = np.linalg.norm(indata) * 10
    print("Volume:", int(volume_norm))  # aqui você mudaria a animação

stream = sd.InputStream(callback=callback)
with stream:
    sd.sleep(10000)

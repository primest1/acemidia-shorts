import numpy as np,wave
from piper import PiperVoice,SynthesisConfig
t=PiperVoice.load('m/tr_TR-fettah-medium.onnx')
gen=lambda x,sp:np.concatenate([c.audio_float_array for c in t.synthesize(x,SynthesisConfig(length_scale=1/sp))])
# (başlangıç, sonraki repliğe kadar bitiş, metin)
L=[(.2,4.8,"Aynı bacak, aynı yokuş. Neden biri çıkar, öteki çıkamaz?"),
(5.3,8.2,"Ali yokuşa küçük arka dişliyle girdi."),(8.5,11.8,"Pedal ağırlaştı, bisiklet durdu."),
(12.3,17.4,"Sır, diş sayısında. Önde otuz iki, arkada on altı diş var."),(17.8,20.3,"Pedal bir tur, tekerlek iki tur."),
(20.8,25.8,"Şimdi büyük dişliye geçelim. İkisi de otuz iki diş."),(26.2,28.8,"Yol yarıya indi, tork iki katına çıktı."),
(29.3,34.4,"Yokuş seni yüz elli dört nyutonla geri çeker."),(34.7,38.2,"Küçük dişli yetmez. Büyük dişli geçer."),
(38.8,41.6,"Ali bu kez çıktı, ama daha yavaş."),(41.9,45.6,"Vites güç üretmez. Yolu verir, kuvvet alırsın.")]
sr=t.config.sample_rate;out=np.zeros(46*sr)
for a,z,x in L:
    sp=1.0
    while True:
        w=gen(x,sp);w=w[np.argmax(abs(w)>.01):len(w)-np.argmax(abs(w[::-1])>.01)]
        if len(w)/sr<=z-a or sp>1.4:break
        sp+=.05
    print(f'{a:5} {len(w)/sr:.2f}/{z-a:.2f}s hiz {sp:.2f}  {x}')
    out[int(a*sr):int(a*sr)+len(w)]+=w
out*=.9/abs(out).max();f=wave.open('v.wav','wb');f.setparams((1,2,sr,0,'NONE',''));f.writeframes((out*32767).astype('<i2').tobytes())

import numpy as np,wave
sr=48000;T=46;n=sr*T;m=np.zeros(n);fx=np.zeros(n);rng=np.random.default_rng(3)
def add(b,t,x,g=1):
    i=int(t*sr)
    if 0<=i<n: x=x[:n-i];b[i:i+len(x)]+=x*g
def tt(d):return np.arange(int(d*sr))/sr
def pl(f,d=.5):
    t=tt(d);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.15*np.sin(8*np.pi*f*t)*np.exp(-t*20))*np.exp(-t*6)*np.minimum(1,t*400)
def kick():
    t=tt(.25);return np.sin(2*np.pi*(48*t+7*(1-np.exp(-t*28))))*np.exp(-t*14)
def nz(d,k,hp=True):
    x=rng.standard_normal(int(d*sr))
    if hp:x=np.diff(x,prepend=0)
    return x*np.exp(-tt(d)*k)
def sweep(d=.6):
    x=np.convolve(rng.standard_normal(int(d*sr)),np.ones(12)/12,'same');return x*np.sin(np.pi*tt(d)/d)**2
hz=lambda k:440*2**((k-69)/12)
b=60/112;ch=[(45,[57,60,64,69]),(41,[57,60,65,69]),(48,[55,60,64,67]),(43,[55,59,62,67])]
k=0
while k*b<T-.8:
    t=k*b;root,c=ch[(k//4)%4];calm=5+1.6*b<0 or 8.4<t<12
    if not calm:
        add(m,t,kick(),.55 if k%2==0 else .3)
        if k%2:add(m,t,nz(.14,30),.09)
        add(m,t+b/2,nz(.05,80),.05)
    for e in range(2):
        add(m,t+e*b/2,pl(hz(root-0),.35),.22 if not calm else .1)
        add(m,t+e*b/2,pl(hz(c[(k*2+e*3)%4]+12),.5),.11)
    k+=1
for s in [5,12,20.5,29,38.5]:add(fx,s-.35,sweep(),.5)
for s in [12,20.5]: # zincir tıkırtısı
    for i in range(32):
        # io(u)=i/32 anını bul
        u=np.linspace(0,1,2000);q=u[np.searchsorted(u*u*(3-2*u),i/32)];add(fx,s+2+q*3.6,nz(.02,300),.13)
    add(fx,s+5.6,pl(hz(81),.8),.28)
t=tt(.9);add(fx,8.4,np.sin(2*np.pi*(300*t-140*t*t))*np.exp(-t*2.5)*np.minimum(1,t*50),.16)
for s,f in[(31,60),(32.4,72)]:add(fx,s,pl(hz(f),.7),.3)
for i,f in enumerate([72,76,79,84]):add(fx,42.7+i*.09,pl(hz(f),1.2),.25)
x=np.tanh((m+fx)*1.1);x[-int(.8*sr):]*=np.linspace(1,0,int(.8*sr))
w=wave.open('a.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((x*28000).astype('<i2').tobytes())

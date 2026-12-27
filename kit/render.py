import sys,base64,subprocess,os
from playwright.sync_api import sync_playwright
m=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto('file:///home/claude/shorts/v.html');pg.evaluate('ready')
    fr=lambda t:base64.b64decode(pg.evaluate(f'fr({t})').split(',')[1])
    if m=='s':
        for t in sys.argv[2:]: open(f's_{t}.jpg','wb').write(fr(float(t)))
    else:
        a,z=int(sys.argv[2]),int(sys.argv[3]);o=f'part{m}'
        f=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -framerate 30 -c:v mjpeg -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 18 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(a,z): f.stdin.write(fr(i/30))
        f.stdin.close()
        if f.wait()==0: os.rename(f'{o}.tmp.mp4',f'{o}.mp4')

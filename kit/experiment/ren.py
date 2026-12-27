import sys,base64,subprocess,os
from playwright.sync_api import sync_playwright
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{o}'.split(),stdin=subprocess.PIPE)
with sync_playwright() as p:
    g=p.chromium.launch().new_page();g.goto('file://'+__import__('os').path.abspath('a.html'));g.evaluate('ready')
    for i in range(a,b): f.stdin.write(base64.b64decode(g.evaluate(f'shot({i}/30)')))
f.stdin.close()
if f.wait()==0: os.rename('tmp_'+o,o)

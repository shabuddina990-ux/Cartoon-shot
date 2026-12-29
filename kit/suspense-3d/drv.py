import sys,base64,subprocess,os,threading,http.server,functools,time
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
def page(p):
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.path.dirname(os.path.abspath(__file__))));threading.Thread(target=srv.serve_forever,daemon=True).start()
    g=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']).new_page()
    g.on('pageerror',lambda e:print('ERR',e));g.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None);g.goto(f'http://127.0.0.1:{srv.server_port}/s.html');g.wait_for_function('window.ready',timeout=60000);return g
if __name__=='__main__':
    with sync_playwright() as p:
        g=page(p)
        if sys.argv[1]=='still':
            import cv2,numpy as np
            I=[];t0=time.time()
            for t in sys.argv[3:]:I.append(cv2.resize(cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'shot({t})')),np.uint8),1),(432,768),interpolation=cv2.INTER_AREA))
            print('s/frame',round((time.time()-t0)/len(I),2));n=6;I+=[I[0]*0]*(-len(I)%n);cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
        else:
            a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
            f=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -crf 19 -preset veryfast -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{o}'.split(),stdin=subprocess.PIPE)
            for i in range(a,b):f.stdin.write(base64.b64decode(g.evaluate(f'shot({i}/30,.92)')))
            f.stdin.close()
            if f.wait()==0:os.rename('tmp_'+o,o)

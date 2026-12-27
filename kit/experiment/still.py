import sys,base64,cv2,numpy as np
from playwright.sync_api import sync_playwright
ts=[float(x) for x in sys.argv[2:]]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print(e));g.goto('file://'+__import__('os').path.abspath('a.html'));g.evaluate('ready')
    I=[cv2.resize(cv2.imdecode(np.frombuffer(base64.b64decode(g.evaluate(f'shot({t})')),np.uint8),1),(432,768),interpolation=cv2.INTER_AREA) for t in ts]
n=4;I+=[I[0]*0]*(-len(I)%n)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))

"""Keep Atlas lookup and navigation working when the browser has no WebGL."""
from hashlib import sha256
from pathlib import Path
import sys

p = Path(sys.argv[1])
data = p.read_bytes()
assert sha256(data).hexdigest() == '3ab5871e2f939a3505115fb31a387e1383fd2d28f7c0680e2f7f5f76c1a54f26'
s = data.decode('utf-8')
start = 'ke=Cu({canvas:r("canvas"),pointSize:[1,3.4]'
assert s.count(start) == 1
s = s.replace(start, 'ke=makeAtlasPlot(Cu,{canvas:r("canvas"),pointSize:[1,3.4]')
fn = r'''
function makeAtlasPlot(factory, options) {
  const original=options.canvas;
  function supportsGL() {
    try {
      const probe=document.createElement('canvas');
      return !!(probe.getContext('webgl')||probe.getContext('experimental-webgl'));
    } catch (_) {return false;}
  }
  if(supportsGL()) {
    try {const plot=factory(options);original.dataset.mode='webgl';return plot;} catch (_) {}
  }
  const canvas=original.cloneNode(false);
  original.replaceWith(canvas);
  canvas.dataset.mode='canvas2d';
  const ctx=canvas.getContext('2d');
  if(!ctx) throw new Error('This browser cannot draw the Atlas.');
  let points=[], listeners=[], selected=[], width=1,height=1,x=0,y=0,zoom=1,drag=null,frame=0;
  const initialSize=()=>Math.min(width,height)*.48;
  const view=()=>initialSize()*zoom;
  const center=([u,v])=>[width/2+x+u*view(),height/2+y-v*view()];
  function paint(){
    frame=0;
    const dpr=Math.min(2,window.devicePixelRatio||1),w=Math.round(width*dpr),h=Math.round(height*dpr);
    if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;}
    ctx.setTransform(dpr,0,0,dpr,0,0);ctx.fillStyle='#090e17';ctx.fillRect(0,0,width,height);
    ctx.fillStyle='rgba(108,184,235,.46)';
    for(const p of points){
      const [a,b]=center(p);if(a>=-4&&a<=width+4&&b>=-4&&b<=height+4){
        const size=1+2*Math.min(1,p[2]||0);ctx.fillRect(a-size/2,b-size/2,size,size);
      }
    }
    ctx.fillStyle='#ffc872';
    for(const i of selected)if(points[i]){
      const [a,b]=center(points[i]);ctx.beginPath();ctx.arc(a,b,5,0,Math.PI*2);ctx.fill();
    }
  }
  function redraw(){if(!frame)frame=requestAnimationFrame(paint);}
  function select(ids){selected=ids;redraw();for(const cb of listeners)cb({points:ids});}
  function reset(){x=0;y=0;zoom=1;select([]);}
  canvas.style.touchAction='none';
  canvas.addEventListener('pointerdown',e=>{
    if(e.button!==0)return;
    drag={id:e.pointerId,x:e.clientX,y:e.clientY,dx:x,dy:y};
    canvas.setPointerCapture(e.pointerId);
  });
  canvas.addEventListener('pointermove',e=>{
    if(!drag||e.pointerId!==drag.id)return;
    x=drag.dx+e.clientX-drag.x;y=drag.dy+e.clientY-drag.y;redraw();
  });
  canvas.addEventListener('pointercancel',()=>{drag=null;});
  canvas.addEventListener('pointerup',e=>{
    if(!drag||e.pointerId!==drag.id)return;
    const moved=Math.hypot(e.clientX-drag.x,e.clientY-drag.y)>4;drag=null;
    if(moved)return;
    const rect=canvas.getBoundingClientRect(),a=e.clientX-rect.left,b=e.clientY-rect.top;
    let hit=-1,r2=49;
    for(let i=0;i<points.length;i++){
      const [px,py]=center(points[i]),d=(px-a)**2+(py-b)**2;
      if(d<r2){r2=d;hit=i;}
    }
    if(hit>=0)select([hit]);
  });
  canvas.addEventListener('wheel',e=>{
    e.preventDefault();const rect=canvas.getBoundingClientRect();
    const a=e.clientX-rect.left-width/2,b=e.clientY-rect.top-height/2;
    const next=Math.max(1,Math.min(24,zoom*Math.exp(-e.deltaY*.002)));
    x=a-(a-x)*next/zoom;y=b-(b-y)*next/zoom;zoom=next;redraw();
  },{passive:false});
  return {
    select,reset,
    zoomToPoints(ids){if(!points[ids[0]])return;zoom=4;const p=points[ids[0]];x=-p[0]*view();y=p[1]*view();redraw();},
    subscribe(topic,cb){if(topic==='select')listeners.push(cb);},
    set(d){width=d.width||width;height=d.height||height;redraw();},
    async draw(d){points=d;redraw();},
  };
}
'''
# Inject as a top-level classic-script function, without touching the bundled data.
opener = '<script'
i = s.rfind(opener, 0, s.index('ke=makeAtlasPlot('))
j = s.index('>', i) + 1
assert i >= 0 and j > i
p.write_text(s[:j] + '\n' + fn + '\n' + s[j:], encoding='utf-8')

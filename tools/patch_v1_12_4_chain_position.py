import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("const APP_VER='1.12.3',APP_DATE='2026.11.30';","const APP_VER='1.12.4',APP_DATE='2026.11.30';")
# 3D：チェーンは左右の山の外側上部から斜め上（約46°）へ
rep("""function T0(i,t,e,n){let s=n.lay,r=window.HH.RULE,a=0,o=0;s.stones.forEach(M=>{let p=Math.abs(M.x)+M.d/2+r.rim;p>a&&(a=p,o=M.y)});let c=new ss(.62,.2,10,24),l=[];[-1,1].forEach(M=>{let p=new Bt(c,e);p.userData.chain=!0,p.position.set(M*(a+.35),o+.25,-n.frameDepth*.45),p.rotation.set(0,Math.PI/2,0),t.add(p);let f=M*(a+.9),S=o+.6,E=-n.frameDepth*.45,y=M>0?.35:Math.PI-.35;for(let T=0;T<58;T++){let A=Math.cos(y),g=Math.sin(y);l.push({x:f,y:S,z:E,a:y,tw:T%2}),f+=A*.86,S+=g*.86,y+=(M>0?1:-1)*(.016+T*6e-4)}});""",
"""function T0(i,t,e,n){let s=n.lay,r=window.HH.RULE,CA=.8,ca=Math.cos(CA),sa=Math.sin(CA),bs={x:0,y:0,d:0},bv=-1e9;s.stones.forEach(M=>{if(M.x<0)return;let v=M.x*ca+M.y*sa;v>bv&&(bv=v,bs=M)});let a=bs.x+ca*(bs.d/2+r.rim),o=bs.y+sa*(bs.d/2+r.rim),E=-n.frameDepth*.45;let c=new ss(.62,.2,10,24),l=[];[-1,1].forEach(M=>{let p=new Bt(c,e);p.userData.chain=!0,p.position.set(M*(a+ca*.35),o+sa*.35,E),p.quaternion.setFromUnitVectors(Vt(0,0,1),Vt(M*ca,sa,0)),t.add(p);let f=M*(a+ca*.95),S=o+sa*.95,y=M>0?CA:Math.PI-CA;for(let T=0;T<58;T++){let A=Math.cos(y),g=Math.sin(y);l.push({x:f,y:S,z:E,a:y,tw:T%2}),f+=A*.86,S+=g*.86,y+=(M>0?1:-1)*(.004+T*2e-4)}});""")
# CADネックレス：CADの取巻き石（正立補正後）から同じ方式で取付け位置を決める
rep("""if(n.kind==="NL"){t.updateMatrixWorld(!0);let b=new Ke().setFromObject(t),hw=Math.max(-b.min.x,b.max.x);T0(i,t0,e,{lay:{stones:[{x:hw-.25-window.HH.RULE.rim,y:(b.min.y+b.max.y)/2+1.2,d:0}]},frameDepth:1.8})}""",
"""if(n.kind==="NL"){let rz=t.rotation.z,cz=Math.cos(rz),sz=Math.sin(rz),st=n.stones.map(l=>({x:l.x*cz-l.y*sz,y:l.x*sz+l.y*cz,d:l.d}));T0(i,t0,e,{lay:{stones:st},frameDepth:1.8})}""")
# 2D：同じ方式
rep("""    let ax=0,ay=0;lay.stones.forEach(s=>{const x=Math.abs(s.x)+s.d/2+R.rim;if(x>ax){ax=x;ay=s.y;}});
    [-1,1].forEach(sd=>{c.save();c.strokeStyle=mc.main;c.lineWidth=Math.max(1,.2*k);
      c.beginPath();c.ellipse(X(sd*(ax+.35)),Y(ay+.25),.35*k,.75*k,0,0,Math.PI*2);c.stroke();
      let x=sd*(ax+.9),y=ay+.6,ang=sd>0?.35:Math.PI-.35;""","""    /* チェーン：左右の山の外側上部から斜め上（約46°）へ */
    const CA=.8,ca=Math.cos(CA),sa=Math.sin(CA);let bs=lay.stones[0],bv=-1e9;lay.stones.forEach(s=>{if(s.x<0)return;const v=s.x*ca+s.y*sa;if(v>bv){bv=v;bs=s;}});
    const ax=bs.x+ca*(bs.d/2+R.rim),ay=bs.y+sa*(bs.d/2+R.rim);
    [-1,1].forEach(sd=>{c.save();c.strokeStyle=mc.main;c.lineWidth=Math.max(1,.2*k);
      c.beginPath();c.ellipse(X(sd*(ax+ca*.35)),Y(ay+sa*.35),.35*k,.75*k,sd*CA,0,Math.PI*2);c.stroke();
      let x=sd*(ax+ca*.95),y=ay+sa*.95,ang=sd>0?CA:Math.PI-CA;""")
rep("x+=Math.cos(ang)*.86;y+=Math.sin(ang)*.86;ang+=(sd>0?1:-1)*(.016+i*.0006);}c.restore();});","x+=Math.cos(ang)*.86;y+=Math.sin(ang)*.86;ang+=(sd>0?1:-1)*(.004+i*.0002);}c.restore();});")
open(dst,'w',encoding='utf-8').write(s);print('ok')

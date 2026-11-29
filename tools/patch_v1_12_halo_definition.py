import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("const APP_VER='1.11.0',APP_DATE='2026.11.24';","const APP_VER='1.12.0',APP_DATE='2026.11.29';")

# ── HH：メレー（0.05mm刻み）──
i=s.index("  const MELEE=[");j=s.index("  function meleeOf(mm)")
k=s.index("\n",j)
s=s[:i]+"""  /* 0.1mm刻みは社内基準値。0.05mm刻み（1.05・1.15 …）は前後の径から按分した仮値（est:true）。 */
  const MELEE=(()=>{const B=[[0.9,0.0035,'1/280'],[1.0,0.005,'1/200'],[1.1,0.0056,'1/180'],[1.2,0.0083,'1/120'],[1.3,0.01,'1/100'],[1.4,0.0125,'1/80'],
      [1.5,0.0143,'1/70'],[1.6,0.0167,'1/60'],[1.7,0.02,'1/50'],[1.8,0.0222,'1/45']],L=[];
    B.forEach((b,i)=>{L.push({mm:b[0],ct:b[1],lbl:b[2]});if(i<B.length-1){const n=B[i+1],ct=Math.round((b[1]+n[1])/2*100000)/100000;
      L.push({mm:Math.round((b[0]+0.05)*100)/100,ct,lbl:'1/'+Math.round(1/ct),est:true});}});return L;})();
  function q05(x){return Math.round(x*20)/20;}
  function mmKey(mm){mm=q05(mm);return Math.round(mm*100)%10===0?mm.toFixed(1):mm.toFixed(2);}
  function mmS(mm){return mmKey(mm);}
  function meleeOf(mm){const k=q05(mm);return MELEE.find(m=>Math.abs(m.mm-k)<1e-6)||MELEE.reduce((a,b)=>Math.abs(b.mm-k)<Math.abs(a.mm-k)?b:a);}"""+s[k:]

# ── HH：ハート縦横比（5.0×4.5 → 8.0×8.0）──
rep("""  const HEART_RATIO=0.90;""","""  const HEART_RATIO=0.90;                       /* 旧仕様（互換用） */
  /* 縦÷横：5.0×4.5（0.90）→ 8.0×8.0（1.00）を中石サイズで直線補間 */
  function heartRatio(W){const w=Math.min(8,Math.max(5,W||6));return Math.round((0.9+(w-5)/30)*10000)/10000;}
  function heartL(W){return W*heartRatio(W);}
  const HEART_RATIO_OLD=HEART_RATIO;""")
rep("    ratio=ratio||HEART_RATIO;const key=W+'_'+ratio;if(OL_CACHE[key])","    ratio=ratio||heartRatio(W);const key=W+'_'+ratio;if(OL_CACHE[key])")

# ── HH：取巻き定義表＋配置 ──
i=s.index("  const LAYOUT_CACHE={};\n  function haloLayout(W,ratio){");j=s.index("    const right=[];\n    best.pos.forEach")
s=s[:i]+"""  /* ═══ 取巻きダイヤ定義（2026.11）═══
     基準：ハート 5.0×4.5mm の配置図（16石：谷1.0／片側 1.1・1.30・1.30・1.20・1.15・1.05・1.05／先端1.0）。
     中石が大きくなるほど同じ並びで石径を上げる（すき間 約0.14mm を維持・最大1.8mm）。7.0mm以上は18石（片側1石追加）。
     各行＝谷→片側→先端（mm）。中間サイズ（0.1mm刻み）は価格帯（切上げ）の行を基に、周長に合わせて石径を縮小して配置。 */
  const SPEC='取巻き定義 2026.11（5.0×4.5配置図基準・最大1.8mm）';
  const HALO_MAX=1.8,HALO_GAP=0.14;
  const HALO_DEF={
    5.0:[1.0, 1.1, 1.3, 1.3, 1.2, 1.15,1.05,1.05,1.0],
    5.5:[1.1, 1.25,1.45,1.45,1.35,1.3, 1.15,1.15,1.1],
    6.0:[1.25,1.35,1.6, 1.6, 1.5, 1.4, 1.3, 1.3, 1.25],
    6.5:[1.35,1.5, 1.75,1.75,1.65,1.55,1.4, 1.4, 1.35],
    7.0:[1.25,1.35,1.55,1.65,1.55,1.5, 1.4, 1.3, 1.3, 1.25],
    7.5:[1.35,1.5, 1.7, 1.75,1.7, 1.6, 1.5, 1.45,1.4, 1.35],
    8.0:[1.5, 1.65,1.8, 1.8, 1.8, 1.75,1.65,1.55,1.55,1.5],
  };
  const LAYOUT_CACHE={};
  function haloLayout(W,ratio){
    ratio=ratio||heartRatio(W);W=Math.round(W*100)/100;const key=W+'_'+ratio;if(LAYOUT_CACHE[key])return LAYOUT_CACHE[key];
    const P=outline(W,ratio),Nn=normals(P),c=cBracket(W),base=HALO_DEF[c]||HALO_DEF[6.0],k=base.length-2;
    const need=ds=>ds[0]/2+ds.slice(1,-1).reduce((a,b)=>a+b,0)+ds[ds.length-1]/2;
    const fitPath=ds=>{const d0=(ds[0]+ds[ds.length-1]+2*ds.slice(1,-1).reduce((a,b)=>a+b,0))/(2*ds.length-2);
      const pth=offsetHalf(P,Nn,RULE.gapCS+d0/2),Lc=arcLen(pth),Lh=Lc[Lc.length-1];return {d0,pth,Lc,Lh,g:(Lh-need(ds))/(k+1)};};
    let ds=base.slice();
    if(Math.abs(W-c)>1e-6){let f=1;for(let it=0;it<30;it++){const d=base.map(x=>Math.min(HALO_MAX,x*f)),F=fitPath(d);f*=(F.Lh-(k+1)*HALO_GAP)/need(d);}
      ds=base.map(x=>Math.min(HALO_MAX,q05(x*f)));}
    const F=fitPath(ds),pos=[0];let sAcc=0;for(let i=1;i<=k;i++){sAcc+=ds[i-1]/2+F.g+ds[i]/2;pos.push(sAcc);}pos.push(F.Lh);
    const best={pos,ds,g:F.g},d0=F.d0,path=F.pth,L=F.Lc,Lh=F.Lh;
"""+s[j:]
rep("const res={W,L:W*ratio,ratio,d0,outline:P,path:full,stones,beads,halfLen:Lh,gap:best.g,","const res={W,L:W*ratio,ratio,d0,outline:P,path:full,stones,beads,halfLen:Lh,gap:best.g,row:c,ds,")
# 腕石（リングA）：取巻きの「1.20」位置の石に揃える
rep("const SHANK={perSide:6,mm:{5.0:1.2,5.5:1.2,6.0:1.3,6.5:1.3,7.0:1.3,7.5:1.4,8.0:1.4}};",
    "const SHANK={perSide:6,mm:{5.0:1.2,5.5:1.35,6.0:1.5,6.5:1.65,7.0:1.55,7.5:1.7,8.0:1.8}};   /* 取巻きの「1.20」位置の石径に揃える */")
rep("lay.stones.forEach(s=>{const k=q1(s.d);m.set(k,(m.get(k)||0)+1);});","lay.stones.forEach(s=>{const k=q05(s.d);m.set(k,(m.get(k)||0)+1);});")
rep("function centerCt(w,stone){const L=w*HEART_RATIO,","function centerCt(w,stone){const L=heartL(w),")
rep("C_SIZES,C_MIN,C_MAX,R_SIZES,HEART_RATIO,cBracket,","C_SIZES,C_MIN,C_MAX,R_SIZES,HEART_RATIO,heartRatio,heartL,HALO_DEF,HALO_MAX,SPEC,q05,mmKey,mmS,cBracket,")

# ── HC：ダイヤ単価キー（0.05mm刻み）と欠けた径の按分 ──
rep("dia:Object.fromEntries(HH.MELEE.map(m=>[m.mm.toFixed(1),150000])),","dia:Object.fromEntries(HH.MELEE.map(m=>[HH.mmKey(m.mm),150000])),")
rep("const stones=side.rows.map(r=>{const pc=r.ct*(num(M.dia[r.mm.toFixed(1)])??0);","const stones=side.rows.map(r=>{const pc=r.ct*(diaPrice(M,r.mm)??0);")
rep("  function num(v){if(v==null||v==='')return null;","""  /* ¥/ct：キーが無い径（旧マスター等）は前後の径から按分 */
  function diaPrice(M,mm){const v=num(M.dia[HH.mmKey(mm)]);if(v!=null)return v;const F=fillDia(M.dia||{});return num(F[HH.mmKey(mm)]);}
  function fillDia(dia){const o=Object.assign({},dia),pts=HH.MELEE.map(m=>[m.mm,num(o[HH.mmKey(m.mm)])]).filter(p=>p[1]!=null);if(!pts.length)return o;
    HH.MELEE.forEach(m=>{const k=HH.mmKey(m.mm);if(num(o[k])!=null)return;let a=null,b=null;pts.forEach(p=>{if(p[0]<m.mm&&(!a||p[0]>a[0]))a=p;if(p[0]>m.mm&&(!b||p[0]<b[0]))b=p;});
      o[k]=a&&b?Math.round(a[1]+(b[1]-a[1])*(m.mm-a[0])/(b[0]-a[0])):(a||b)[1];});return o;}
  function num(v){if(v==null||v==='')return null;""")
rep("return {defaults,num,cleanUnit,priceCalc,priceSize,grams,costOf,priceTable};","return {defaults,num,cleanUnit,priceCalc,priceSize,grams,costOf,priceTable,fillDia,diaPrice};")
# 旧マスター読込時：新しい径（1.05 等）の単価を、保存済みの前後の単価から按分して補う
rep("function mergeEst(o){if(!o||typeof o!=='object')return;const d=HC.defaults();","function mergeEst(o){if(!o||typeof o!=='object')return;const d=HC.defaults();if(o.dia&&HC.fillDia)o.dia=HC.fillDia(o.dia);")

# ── アプリ表示：径の表記・ハート縦寸 ──
rep("D Ø${r.mm.toFixed(1)}mm <span","D Ø${HH.mmS(r.mm)}mm <span")
rep("const ct=HH.centerCt(S.w,st),L=S.w*HH.HEART_RATIO;","const ct=HH.centerCt(S.w,st),L=HH.heartL(S.w);")
rep("`${S.w.toFixed(1)}×${(S.w*HH.HEART_RATIO).toFixed(1)}mm`","`${S.w.toFixed(1)}×${HH.heartL(S.w).toFixed(1)}mm`")
rep("中石<b>${S.w.toFixed(1)}×${(S.w*HH.HEART_RATIO).toFixed(1)}mm</b>","中石<b>${S.w.toFixed(1)}×${HH.heartL(S.w).toFixed(1)}mm</b>")
rep("D Ø${r.mm.toFixed(1)}<span class=\"c\">","D Ø${HH.mmS(r.mm)}<span class=\"c\">")
rep("`${s.name}（Ø${s.mm.toFixed(1)}mm）`","`${s.name}（Ø${HH.mmS(s.mm)}mm）`")
s=s.replace("`${st.name}（Ø${st.mm.toFixed(1)}mm・","`${st.name}（Ø${HH.mmS(st.mm)}mm・")
s=s.replace("pin('dia|'+st.mm.toFixed(1),90)","pin('dia|'+HH.mmKey(st.mm),90)")
rep("${HH.MELEE.map(m=>{const k=m.mm.toFixed(1);return `<tr><td class=\"c\">Ø${k}</td><td class=\"c\">${m.lbl}</td>","${HH.MELEE.map(m=>{const k=HH.mmKey(m.mm);return `<tr><td class=\"c\">Ø${k}</td><td class=\"c\">${m.lbl}${m.est?'<div class=\"sub\">按分</div>':''}</td>")
rep("HH.MELEE.forEach(m=>EST.dia[m.mm.toFixed(1)]=v)","HH.MELEE.forEach(m=>EST.dia[HH.mmKey(m.mm)]=v)")
rep("add('dia|'+x.mm.toFixed(1),'2 メレーダイヤ','ダイヤ単価 Ø'+x.mm.toFixed(1)+'（'+x.lbl+'）','径 '+x.mm.toFixed(1)+'mm','円/ct')",
    "add('dia|'+HH.mmKey(x.mm),'2 メレーダイヤ','ダイヤ単価 Ø'+HH.mmS(x.mm)+'（'+x.lbl+(x.est?'・ct按分':'')+'）','径 '+HH.mmS(x.mm)+'mm','円/ct')")

# ── 3D：リングAの腕幅を腕ダイヤ径に合わせて広げる ──
rep("dt=c?1.9-.2*X:1.75-.25*X;","dt=c?Math.max(1.9,r.shankStoneMM(i.W)+.35)-.2*X:1.75-.25*X;")

# ── 価格版に仕様を記録／仕様変更時は新しい価格版の発行を案内 ──
rep("const h={no,date:new Date().toISOString(),note:note||'',appVer:APP_VER,est:estSnapshot(),table:T};",
    "const h={no,date:new Date().toISOString(),note:note||'',appVer:APP_VER,spec:HH.SPEC,est:estSnapshot(),table:T};")
NEW=r"""
/* ═════════ 仕様変更（取巻き定義など）→ 新しい価格版の発行案内 ═════════ */
function specCheck(){
  const c=pvCur();if(!pvDirty()||(c&&c.spec===HH.SPEC))return;
  const T=HC.priceTable(EST);let nAll=0,nChg=0;
  if(c)Object.keys(T.prices).forEach(s=>Object.keys(T.prices[s]).forEach(m=>Object.keys(T.prices[s][m]).forEach(k=>{const a=T.prices[s][m][k],b=((c.table.prices[s]||{})[m]||{})[k];
    (a&&typeof a==='object'?Object.keys(a).map(z=>[a[z],b&&b[z]]):[[a,b]]).forEach(([x,y])=>{nAll++;if(x!==y)nChg++;});})));
  const ex=(s,z)=>{const v=HC.costOf(EST,s,'K18YG',6,z);const o=c?(((c.table.prices[s]||{}).K18YG||{})[6]):null;const ov=o&&typeof o==='object'?o[z??13]:o;
    return SKU_SHORT[s]+' '+(ov?yen(Math.round(ov*(100+EST.tax)/100))+' → ':'')+(v.P?yen(v.P.inc):'—');};
  const no=pvNextNo();
  const msg='Ver.'+APP_VER+' で取巻きダイヤの定義を変更しました。\n・'+HH.SPEC+'\n・ハート縦横比 5.0×4.5 → 8.0×8.0\n・リングAの腕ダイヤ径を取巻きに合わせて変更\n\n'+
    (c?'現在の店舗版 '+c.no+' から、販売価格 '+nAll+'件中 '+nChg+'件 が変わります。\n':'')+'例（K18YG 中石6.0mm #13・税込）\n　'+ex('NL',null)+'\n　'+ex('RA',13)+'\n　'+ex('RB',13)+
    '\n\n新しい価格版 '+no+' として登録し、本社版・店舗版を書き出しますか？\n（キャンセルしても、あとで見積ボードの「店舗版を発行」から登録できます）';
  if(confirm(msg)){const h=issueStore('取巻きダイヤ定義の変更（'+HH.SPEC+'）／ハート縦横比 5.0×4.5→8.0×8.0／リングA腕ダイヤ径の変更');if(h)alert('価格版 '+h.no+' を登録しました。\n店舗へは「店舗用_'+h.no+'」を送ってください。');}
}
function haloDefPanel(){
  const rows=HH.C_SIZES.map(c=>{const d=HH.HALO_DEF[c],n=2*d.length-2,sdB=HH.sideStones('RB',c),sdA=HH.sideStones('RA',c),lay=HH.haloLayout(c);
    return `<tr><td class="c"><b>${c.toFixed(1)}</b>×${HH.heartL(c).toFixed(1)}</td><td class="c">${n}石</td><td class="c">${HH.mmS(d[0])}</td><td>${d.slice(1,-1).map(HH.mmS).join('／')}</td><td class="c">${HH.mmS(d[d.length-1])}</td>
      <td class="n">${lay.gap.toFixed(2)}</td><td class="n">${mark(sdB.ct)}（${f3(sdB.ct)}）</td><td class="c">${HH.mmS(HH.SHANK.mm[c])}×${HH.SHANK.perSide*2}</td><td class="n">${mark(sdA.ct)}（${f3(sdA.ct)}）</td></tr>`;}).join('');
  return `<div class="ec"><h3><span class="no">6</span>取巻きダイヤ定義<span class="s">${esc(HH.SPEC)}</span></h3>
   <table class="et2"><tr><th>中石 横×縦</th><th>石数</th><th>谷</th><th>片側（谷側→先端側）mm</th><th>先端</th><th>すき間</th><th>石目 NL・B</th><th>A 腕ダイヤ</th><th>石目 A</th></tr>${rows}</table>
   <p class="d" style="margin-top:6px">基準：5.0×4.5mm 配置図（16石）。中石が大きくなるほど同じ並びで石径を上げ、すき間約0.14mmを維持（最大1.8mm）。7.0mm以上は18石。中間サイズ（例 6.2mm）は価格帯（切上げ）の行を周長に合わせて縮小。リングAの腕ダイヤは取巻きの「1.20」位置の石径に合わせる。0.05mm刻みの石のct/pcは前後の径から按分した仮値（メレーダイヤ表で確認・修正）。</p></div>`;
}
"""
rep("/*@@HQ_ONLY_END@@*/",NEW+"/*@@HQ_ONLY_END@@*/")
rep("   ${pvPanel()}\n","   ${pvPanel()}\n   ${haloDefPanel()}\n")
rep("  if(INTERNAL){loadEst();hqSeedCheck();","  if(INTERNAL){loadEst();hqSeedCheck();setTimeout(specCheck,900);")
open(dst,'w',encoding='utf-8').write(s);print('ok')

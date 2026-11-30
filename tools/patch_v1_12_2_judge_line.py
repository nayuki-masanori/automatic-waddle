import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("const APP_VER='1.12.1',APP_DATE='2026.11.29';","const APP_VER='1.12.2',APP_DATE='2026.11.30';")
# 判定用の1行
rep("function updateFrontPrice(){","""/* 見積の判定に最低限必要な情報：地金（重量）・ダイヤ石目／石数・サイズ */
function judgeLine(){const ring=isRing(),c=HH.cBracket(S.w),sd=HH.sideStones(S.sku,S.w);let g=null;
  try{g=HC.grams(EST,S.sku,S.metal,c,ring?S.sz:null).g;}catch(e){}
  return `${S.metal}（${g>0?f2(g)+'g　':''}${mark(sd.ct)}／${sd.count}pcs）${ring?'#'+S.sz:'45cm'}`;}
function updateFrontPrice(){""")
rep("""<div class="pb-p pend">価格準備中</div><div class="pb-s">本社にお問い合わせください</div>""","""<div class="pb-p pend">価格準備中</div><div class="pb-key">${judgeLine()}</div><div class="pb-s">本社にお問い合わせください</div>""")
rep("""${q.cInc?`<span>中石 ${yen(q.cInc)}</span>`:''}</div>
    <div class="pb-s">""","""${q.cInc?`<span>中石 ${yen(q.cInc)}</span>`:''}</div>
    <div class="pb-key" title="見積判定用：地金（重量・目安）／ダイヤ石目／石数／サイズ">${judgeLine()}</div>
    <div class="pb-s">""")
rep(".pb-s{font-size:11px;opacity:.85;line-height:1.6;}",""".pb-s{font-size:11px;opacity:.85;line-height:1.6;}
.pb-key{display:inline-block;margin:5px 0 3px;padding:3px 14px;font-family:'Hiragino Kaku Gothic ProN','Yu Gothic',sans-serif;font-size:14px;font-weight:600;letter-spacing:.5px;color:#FFFFFF;border:1px solid rgba(255,255,255,.4);border-radius:6px;background:rgba(255,255,255,.06);}
.pboard.pending .pb-key{color:var(--txt);border-color:var(--border2);background:transparent;}""")
# 店舗版：発行時の地金重量（目安）表を同梱（原価・単価は含めない）
rep("  const T={tax:h.table.tax,sizePrice:h.table.sizePrice,prices:h.table.prices};",
"""  const GR={};HH.SKUS.forEach(sk=>{GR[sk.id]={};HH.METALS.forEach(m=>{GR[sk.id][m]={};HH.C_SIZES.forEach(c=>{
    if(sk.ring){const o={};HH.R_SIZES.forEach(z=>o[z]=Math.round(HC.grams(h.est,sk.id,m,c,z).g*100)/100);GR[sk.id][m][c]=o;}
    else GR[sk.id][m][c]=Math.round(HC.grams(h.est,sk.id,m,c,null).g*100)/100;});});});
  const T={tax:h.table.tax,sizePrice:h.table.sizePrice,prices:h.table.prices,grams:GR};""")
rep("""'function grams(){return {g:0,k18:0,head:0,shank:0};}\\n'+""",
"""'function grams(M,sku,metal,c,z){let v=(((PT.grams||{})[sku]||{})[metal]||{})[HH.cBracket(c)];if(v&&typeof v==="object")v=v[z];return {g:v||0,k18:0,head:0,shank:0};}\\n'+""")
open(dst,'w',encoding='utf-8').write(s);print('ok')

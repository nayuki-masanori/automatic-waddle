import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("const APP_VER='1.14.0',APP_DATE='2026.12.01';","const APP_VER='1.14.1',APP_DATE='2026.12.02';")
rep("""  <div class="flow" style="grid-template-columns:1fr auto 1fr auto 1fr auto 1fr auto 1.4fr">""",
"""  <div class="flow" style="grid-template-columns:${hasCh?'1fr auto 1fr auto 1fr auto 1fr auto 1.15fr auto 1.4fr':'1fr auto 1fr auto 1fr auto 1.15fr auto 1.4fr'}">""")
rep("""    ${big('c','④',(S.sku==='NL'||exS('chain'))?'チェーン・金具':'コスト',(S.sku==='NL'||exS('chain'))?fmt(r.chain+exS('chain')):fmt(r.cost),(S.sku==='NL'||exS('chain'))?(exS('chain')?'変更・追加込み':'0.3丸アズキ45cm'):'①＋②＋③')}<div class="op arrow"><span>÷(1−${EST.margin}%)</span>➜</div>
    <div class="fcard p ${P?'':'pend'}"><div class="fs">⑤</div>""",
"""    ${hasCh?big('f','④','チェーン・金具',fmt(r.chain+exS('chain')),exS('chain')?'変更・追加込み':'0.3丸アズキ45cm')+'<div class="op">＋</div>':''}
    ${big('t',hasCh?'⑤':'④','総コスト（総合計原価）',fmt(r.cost),(hasCh?'①＋②＋③＋④':'①＋②＋③')+((num0(EST.supMargin))?`<br>納品 ${fmt(r.deliv)}（仕入先マージン ${EST.supMargin}%）`:''))}<div class="op arrow"><span>÷(1−${EST.margin}%)</span>➜</div>
    <div class="fcard p ${P?'':'pend'}"><div class="fs">${hasCh?'⑥':'⑤'}</div>""")
# hasCh / num0 の定義（renderCalc 内、big の定義の直後）
rep("""  const big=(cls,step,lbl,val,sub)=>`<div class="fcard ${cls}">""","""  const hasCh=S.sku==='NL'||!!exS('chain'),num0=v=>numv(v)||0;
  const big=(cls,step,lbl,val,sub)=>`<div class="fcard ${cls}">""")
rep(".fcard.c{background:#F3EEE4;}",".fcard.c{background:#F3EEE4;}\n.fcard.t{background:#FFF8E6;border:2px solid #C9A24A;}\n.fcard.t .fl{color:#8A6418;font-weight:600;}\n.fcard.t .fv{font-weight:600;color:#5A3E0A;}")
rep("@media (max-width:1100px){.flow{grid-template-columns:1fr 1fr;}","@media (max-width:1100px){.flow{grid-template-columns:1fr 1fr!important;}")
open(dst,'w',encoding='utf-8').write(s);print('ok')

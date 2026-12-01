import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("const APP_VER='1.13.1',APP_DATE='2026.12.01';","const APP_VER='1.14.0',APP_DATE='2026.12.01';")
# ── 原価マスター：減り率（%）・一律10%（後から金種ごとに変更可）──
rep("      K18YG:{price:16500,dens:1.00,labor:1.00},","      K18YG:{price:16500,dens:1.00,labor:1.00,loss:10},   /* loss＝減り率（%）：地金代＝重量×単価×（1＋減り率） */")
rep("      K18PG:{price:16500,dens:1.00,labor:1.00},","      K18PG:{price:16500,dens:1.00,labor:1.00,loss:10},")
rep("      K18WG:{price:16500,dens:1.00,labor:1.05},","      K18WG:{price:16500,dens:1.00,labor:1.05,loss:10},")
rep("      Pt950:{price:9500, dens:1.35,labor:1.15},","      Pt950:{price:9500, dens:1.35,labor:1.15,loss:10},")
rep("const G=grams(M,sku,metal,c,z),metalAmt=G.g*(num(mt.price)??0);",
    "const G=grams(M,sku,metal,c,z),lossRate=num(mt.loss)??0,metalBase=G.g*(num(mt.price)??0),lossAmt=metalBase*lossRate/100,metalAmt=metalBase+lossAmt;")
rep("return {extras,exSum,sku,metal,c,z,G,metalPrice:num(mt.price)??0,metalAmt,","return {extras,exSum,sku,metal,c,z,G,metalPrice:num(mt.price)??0,metalAmt,metalBase,lossRate,lossAmt,")
# ── 見積計算・原価明細・前面カード ──
rep("rows+=R('地金単価',`${mt}（${HH.METAL_LBL[mt]}）`,pin('metals|'+mt+'|price',90)+'<div class=\"sub\">円/g</div>','','', 'ed');",
    "rows+=R('地金単価',`${mt}（${HH.METAL_LBL[mt]}）`,pin('metals|'+mt+'|price',90)+'<div class=\"sub\">円/g</div>','','', 'ed');\n  rows+=R('減り率',`${mt}　地金代に加算（鋳造・仕上げの減り）`,pin('metals|'+mt+'|loss',60)+'<div class=\"sub\">%</div>','','', 'ed');")
rep("rows+=R('<b>地金代</b>',`${f2(r.G.g)}g × ${yen(r.metalPrice)}/g`,'',f2(r.G.g)+'g',r.metalAmt,'calc');",
    "rows+=R('<b>地金代</b>',`${f2(r.G.g)}g × ${yen(r.metalPrice)}/g ＝ ${fmt(r.metalBase)}　＋減り ${r.lossRate}%（${fmt(r.lossAmt)}）`,'',f2(r.G.g)+'g',r.metalAmt,'calc');")
rep("${big('s','①','地金代',fmt(r.metalAmt+exS('metal')),`${f2(r.G.g)}g × ${yen(r.metalPrice)}${exS('metal')","${big('s','①','地金代',fmt(r.metalAmt+exS('metal')),`${f2(r.G.g)}g × ${yen(r.metalPrice)}<br>＋減り ${r.lossRate}%（${fmt(r.lossAmt)}）${exS('metal')")
rep("rows.push(['地金代',`${r.metal}　${f2(r.G.g)}g${!/^K18[YP]G$/.test(r.metal)?`（K18換算 ${f2(r.G.k18)}g × 比重係数 ${EST.metals[r.metal].dens}）`:''}`,yen(r.metalPrice)+'/g',f2(r.G.g)+'g',r.metalAmt]);",
    "rows.push(['地金代',`${r.metal}　${f2(r.G.g)}g${!/^K18[YP]G$/.test(r.metal)?`（K18換算 ${f2(r.G.k18)}g × 比重係数 ${EST.metals[r.metal].dens}）`:''}　減り ${r.lossRate}% 込（うち減り ${fmt(r.lossAmt)}）`,yen(r.metalPrice)+'/g',f2(r.G.g)+'g',r.metalAmt]);")
# ── 原価マスター画面：地金表に減り率の列 ──
rep("<tr><th>金種</th><th>地金単価</th><th>比重係数<div class=\"sub\">K18＝1.00</div></th><th>工賃係数</th></tr>",
    "<tr><th>金種</th><th>地金単価</th><th>減り率<div class=\"sub\">%</div></th><th>比重係数<div class=\"sub\">K18＝1.00</div></th><th>工賃係数</th></tr>")
rep("HH.METALS.map(m=>`<tr><td>${m}</td><td>${pin('metals|'+m+'|price')}</td><td>${pin('metals|'+m+'|dens',64)}</td>",
    "HH.METALS.map(m=>`<tr><td>${m}</td><td>${pin('metals|'+m+'|price')}</td><td>${pin('metals|'+m+'|loss',52)}</td><td>${pin('metals|'+m+'|dens',64)}</td>")
rep("初期値：K18＝管理表 2026.08（AU 22,000/g × 0.75＝16,500）。","地金代＝重量 × 地金単価 ×（1＋減り率）。減り率は初期値 一律10%（金種ごとに変更可）。初期値：K18＝管理表 2026.08（AU 22,000/g × 0.75＝16,500）。")
# ── Excel記入表 ──
rep("add('metals|'+m+'|labor','1 地金','工賃係数',m,'倍');","add('metals|'+m+'|labor','1 地金','工賃係数',m,'倍');add('metals|'+m+'|loss','1 地金','減り率（地金代に加算）',m,'%');")
# ── コスト管理表（TSV）：単価は減り込みの実効単価 ──
rep("put(mc[0],r.metalPrice);","put(mc[0],Math.round(r.metalPrice*(1+r.lossRate/100)));")
# ── 新しい価格版の案内：減り率の導入 ──
rep("  const delM=c?Object.keys(c.table.prices.NL||{}).filter(m=>!HH.METALS.includes(m)):[];if(delM.length)why.push('地金を削除：'+delM.join('・'));",
"""  const delM=c?Object.keys(c.table.prices.NL||{}).filter(m=>!HH.METALS.includes(m)):[];if(delM.length)why.push('地金を削除：'+delM.join('・'));
  const lossNew=c&&HH.METALS.some(m=>(((c.est||{}).metals||{})[m]||{}).loss==null);if(lossNew)why.push('地金代に減り率を追加（'+HH.METALS.map(m=>m+' '+(EST.metals[m].loss??0)+'%').join('・')+'）');""")
rep("if(!pvDirty()||(c&&c.spec===HH.SPEC&&!newM.length&&!Object.keys(c.table.prices.NL||{}).some(m=>!HH.METALS.includes(m))))return;",
    "if(!pvDirty()||(c&&c.spec===HH.SPEC&&!newM.length&&!Object.keys(c.table.prices.NL||{}).some(m=>!HH.METALS.includes(m))&&!HH.METALS.some(m=>(((c.est||{}).metals||{})[m]||{}).loss==null)))return;")
open(dst,'w',encoding='utf-8').write(s);print('ok')

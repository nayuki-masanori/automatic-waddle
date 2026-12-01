import sys,re
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("const APP_VER='1.13.0',APP_DATE='2026.12.01';","const APP_VER='1.13.1',APP_DATE='2026.12.01';")
rep("リングB 甲丸 K18YG・K18PG・K18WG・K10YG・K10PG・K10WG・Pt950</title>","リングB 甲丸 K18YG・K18PG・K18WG・Pt950</title>")
rep('<div class="hsub">K18・K10・Pt950　',"<div class=\"hsub\">K18YG・K18PG・K18WG・Pt950　")
rep("Heart Halo　K18（YG・PG・WG）／K10（YG・PG・WG）／Pt950　コスト管理表 準拠","Heart Halo　K18YG／K18PG／K18WG／Pt950　コスト管理表 準拠")
rep("const METALS=['K18YG','K18PG','K18WG','K10YG','K10PG','K10WG','Pt950'];","const METALS=['K18YG','K18PG','K18WG','Pt950'];")
rep("K18WG:'18金ホワイトゴールド',K10YG:'10金イエローゴールド',K10PG:'10金ピンクゴールド',K10WG:'10金ホワイトゴールド',","K18WG:'18金ホワイトゴールド',")
for k in ['K10YG','K10PG','K10WG']:
    s=re.sub(r"    "+k+r":\{hi1:[^\n]*\n","",s,count=1)
    s=re.sub(r"  "+k+r":'conic-gradient[^\n]*\n","",s,count=1)
rep("K10YG:{color:'#E3CC86',rough:.14},K10PG:{color:'#E6BFA6',rough:.14},K10WG:{color:'#E0DDD5',rough:.11},","")
rep("""      K10YG:{price:9200, dens:0.75,labor:1.00},   /* 仮値：AU 22,000/g × 0.417 ≒ 9,200／比重 K18の約0.75倍 */
      K10PG:{price:9200, dens:0.75,labor:1.00},
      K10WG:{price:9200, dens:0.75,labor:1.05},
""","")
rep("K18WG:9500,K10YG:6000,K10PG:6000,K10WG:6300,Pt950:14000}","K18WG:9500,Pt950:14000}")
rep("K18WG:0,K10YG:0,K10PG:0,K10WG:0,Pt950:0}","K18WG:0,Pt950:0}",2)
rep("K18YG・K18PG 以外（K18WG・K10・Pt950）は K18換算重量×比重係数。","K18YG・K18PG 以外（K18WG・Pt950）は K18換算重量×比重係数。")
rep("比重係数：Pt950 は K18 の約1.35倍、K10 は約0.75倍の重さ。工賃係数：Pt950 は加工難度により +15%、WG はロジウム仕上げ分 +5%。K18WG・K10（YG・PG・WG）の単価・係数・チェーン代は<b>仮値</b>です（K10＝AU 22,000/g × 0.417）。",
    "比重係数：Pt950 は K18 の約1.35倍の重さ。工賃係数：Pt950 は加工難度により +15%、K18WG はロジウム仕上げ分 +5%。K18WG の単価・係数・チェーン代は<b>仮値</b>です。")
# 削除した地金も新しい価格版の案内に含める
rep("""  if(newM.length)why.push('地金を追加：'+newM.join('・')+'（原価は仮値。原価マスターで確認してください）');""",
"""  if(newM.length)why.push('地金を追加：'+newM.join('・')+'（原価は仮値。原価マスターで確認してください）');
  const delM=c?Object.keys(c.table.prices.NL||{}).filter(m=>!HH.METALS.includes(m)):[];if(delM.length)why.push('地金を削除：'+delM.join('・'));""")
rep("if(!pvDirty()||(c&&c.spec===HH.SPEC&&!newM.length))return;","if(!pvDirty()||(c&&c.spec===HH.SPEC&&!newM.length&&!Object.keys(c.table.prices.NL||{}).some(m=>!HH.METALS.includes(m))))return;")
open(dst,'w',encoding='utf-8').write(s);print('ok',s.count('K10'))

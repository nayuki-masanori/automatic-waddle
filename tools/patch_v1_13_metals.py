import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
rep("const APP_VER='1.12.4',APP_DATE='2026.11.30';","const APP_VER='1.13.0',APP_DATE='2026.12.01';")
ML='K18YG・K18PG・K18WG・K10YG・K10PG・K10WG・Pt950'
rep("リングB 甲丸 K18YG・K18PG・Pt950</title>","リングB 甲丸 "+ML+"</title>")
rep('<div class="hsub">K18YG・K18PG・Pt950　',"<div class=\"hsub\">K18・K10・Pt950（7種）　")
rep("Heart Halo　K18YG／K18PG／Pt950　コスト管理表 準拠","Heart Halo　K18（YG・PG・WG）／K10（YG・PG・WG）／Pt950　コスト管理表 準拠")
# ── 地金の種類・表示名・色 ──
rep("  const METALS=['K18YG','K18PG','Pt950'];","  const METALS=['K18YG','K18PG','K18WG','K10YG','K10PG','K10WG','Pt950'];")
rep("const METAL_LBL={K18YG:'18金イエローゴールド',K18PG:'18金ピンクゴールド',Pt950:'プラチナ950'};",
    "const METAL_LBL={K18YG:'18金イエローゴールド',K18PG:'18金ピンクゴールド',K18WG:'18金ホワイトゴールド',K10YG:'10金イエローゴールド',K10PG:'10金ピンクゴールド',K10WG:'10金ホワイトゴールド',Pt950:'プラチナ950'};")
i=s.index("    Pt950:{hi1:'#FFFFFF',hi2:'#F2F2F4'")
s=s[:i]+"""    K18WG:{hi1:'#FFFFFF',hi2:'#F3F1EA',mid:'#E2DFD5',main:'#CCC8BC',dark:'#959083',deep:'#666256'},
    K10YG:{hi1:'#FFF8D8',hi2:'#F3E2A0',mid:'#E2CA7A',main:'#CBB05A',dark:'#977F34',deep:'#665420'},
    K10PG:{hi1:'#FFEDE2',hi2:'#F2CDB6',mid:'#E2B296',main:'#CC987A',dark:'#966650',deep:'#644232'},
    K10WG:{hi1:'#FFFFFF',hi2:'#F1EFE8',mid:'#DEDAD0',main:'#C7C2B4',dark:'#8F8A7C',deep:'#605C50'},
"""+s[i:]
rep("const METAL3D={K18YG:{color:'#EDC56A',rough:.13},K18PG:{color:'#EDB596',rough:.13},",
    "const METAL3D={K18YG:{color:'#EDC56A',rough:.13},K18PG:{color:'#EDB596',rough:.13},K18WG:{color:'#E6E4DE',rough:.1},K10YG:{color:'#E3CC86',rough:.14},K10PG:{color:'#E6BFA6',rough:.14},K10WG:{color:'#E0DDD5',rough:.11},")
rep("""  Pt950:'conic-gradient(from 200deg at 42% 42%,#FFFFFF 0%,#ECECEE 18%""","""  K18WG:'conic-gradient(from 200deg at 42% 42%,#FFFFFF 0%,#EEECE4 18%,#CFCBBE 35%,#F7F5EE 52%,#D8D4C8 68%,#827E70 82%,#E8E5DC 95%,#FFFFFF 100%)',
  K10YG:'conic-gradient(from 200deg at 42% 42%,#FFF8DA 0%,#F2DC96 18%,#D6B86A 35%,#F8E6A8 52%,#E2C67E 68%,#96803E 82%,#F2DC98 95%,#FFF8DA 100%)',
  K10PG:'conic-gradient(from 200deg at 42% 42%,#FFEDE2 0%,#F0C8B0 18%,#D2A286 35%,#F6D6C2 52%,#E0B49A 68%,#946650 82%,#F2CCB4 95%,#FFEDE2 100%)',
  K10WG:'conic-gradient(from 200deg at 42% 42%,#FFFFFF 0%,#ECEAE2 18%,#CAC6B8 35%,#F5F3EC 52%,#D4D0C2 68%,#7E7A6C 82%,#E6E3D9 95%,#FFFFFF 100%)',
  Pt950:'conic-gradient(from 200deg at 42% 42%,#FFFFFF 0%,#ECECEE 18%""")
# ── 原価マスター初期値（仮値）──
rep("""      K18PG:{price:16500,dens:1.00,labor:1.00},
      Pt950:{price:9500, dens:1.35,labor:1.15},""","""      K18PG:{price:16500,dens:1.00,labor:1.00},
      K18WG:{price:16500,dens:1.00,labor:1.05},   /* 仮値：K18同等の金含有・工賃係数はロジウム仕上げ分 +5% */
      K10YG:{price:9200, dens:0.75,labor:1.00},   /* 仮値：AU 22,000/g × 0.417 ≒ 9,200／比重 K18の約0.75倍 */
      K10PG:{price:9200, dens:0.75,labor:1.00},
      K10WG:{price:9200, dens:0.75,labor:1.05},
      Pt950:{price:9500, dens:1.35,labor:1.15},""")
rep("chain:{K18YG:9020,K18PG:9020,Pt950:14000},chainNote:","chain:{K18YG:9020,K18PG:9020,K18WG:9500,K10YG:6000,K10PG:6000,K10WG:6300,Pt950:14000},chainNote:")
rep("setCenter:4000,chain:{K18YG:0,K18PG:0,Pt950:0}},","setCenter:4000,chain:{K18YG:0,K18PG:0,K18WG:0,K10YG:0,K10PG:0,K10WG:0,Pt950:0}},",2)
# ── 比重係数の表示（K18YG・K18PG 以外は K18換算×比重係数）──
rep("${r.metal==='Pt950'?`（K18換算 ${f2(r.G.k18)}g × 比重係数 ${EST.metals.Pt950.dens}）`:''}","${!/^K18[YP]G$/.test(r.metal)?`（K18換算 ${f2(r.G.k18)}g × 比重係数 ${EST.metals[r.metal].dens}）`:''}")
rep("if(mt==='Pt950')rows+=R('比重係数（Pt950）','K18＝1.00',pin('metals|Pt950|dens',60),'','','ed');","if(!/^K18[YP]G$/.test(mt))rows+=R('比重係数（'+mt+'）','K18＝1.00',pin('metals|'+mt+'|dens',60),'','','ed');")
rep("Pt950は K18換算重量×比重係数。","K18YG・K18PG 以外（K18WG・K10・Pt950）は K18換算重量×比重係数。")
rep("比重係数：Pt950 は K18 の約1.35倍の重さ。工賃係数：Pt950 は加工難度により +15%。","比重係数：Pt950 は K18 の約1.35倍、K10 は約0.75倍の重さ。工賃係数：Pt950 は加工難度により +15%、WG はロジウム仕上げ分 +5%。K18WG・K10（YG・PG・WG）の単価・係数・チェーン代は<b>仮値</b>です（K10＝AU 22,000/g × 0.417）。")
# コスト管理表（TSV）：専用列の無い地金は K18YG 列に入れる（F列に地金名）
rep("const mc={Pt950:['G','H','I'],K18YG:['J','K','L'],K18PG:['M','N','O']}[r.metal];","const mc={Pt950:['G','H','I'],K18YG:['J','K','L'],K18PG:['M','N','O']}[r.metal]||['J','K','L'];")
# ── 仕様（地金の追加）も新しい価格版の案内に含める ──
rep("""  const c=pvCur();if(!pvDirty()||(c&&c.spec===HH.SPEC))return;""","""  const c=pvCur(),newM=c?HH.METALS.filter(m=>!((c.table.prices.NL||{})[m])):[];if(!pvDirty()||(c&&c.spec===HH.SPEC&&!newM.length))return;
  const why=[];if(!c||c.spec!==HH.SPEC)why.push('取巻きダイヤの定義を変更（'+HH.SPEC+'）','ハート縦横比 5.0×4.5 → 8.0×8.0','リングAの腕ダイヤ径を取巻きに合わせて変更');
  if(newM.length)why.push('地金を追加：'+newM.join('・')+'（原価は仮値。原価マスターで確認してください）');""")
rep("""  const msg='Ver.'+APP_VER+' で取巻きダイヤの定義を変更しました。\\n・'+HH.SPEC+'\\n・ハート縦横比 5.0×4.5 → 8.0×8.0\\n・リングAの腕ダイヤ径を取巻きに合わせて変更\\n\\n'+""",
"""  const msg='Ver.'+APP_VER+' で仕様を変更しました。\\n・'+why.join('\\n・')+'\\n\\n'+""")
rep("""if(confirm(msg)){const h=issueStore('取巻きダイヤ定義の変更（'+HH.SPEC+'）／ハート縦横比 5.0×4.5→8.0×8.0／リングA腕ダイヤ径の変更');""","""if(confirm(msg)){const h=issueStore(why.join('／'));""")
open(dst,'w',encoding='utf-8').write(s);print('ok')

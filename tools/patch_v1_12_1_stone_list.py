import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
def rep(old,new,cnt=1):
    global s
    n=s.count(old); assert n==cnt,(n,old[:100]); s=s.replace(old,new)
# 共通：石目・石数の一覧データ
rep("function haloDefPanel(){","""function stoneList(){const L=[];HH.C_SIZES.forEach(c=>[['NL','ネックレス'],['RB','リングB'],['RA','リングA']].forEach(([s,nm])=>{const d=HH.sideStones(s,c);
  L.push({c,s,nm,count:d.count,halo:d.halo,shank:d.shank,ct:d.ct,mark:mark(d.ct),rows:d.rows,brk:d.rows.map(r=>'Ø'+HH.mmS(r.mm)+'×'+r.n).join('　')});}));return L;}
function stoneListPanel(){
  const rows=HH.C_SIZES.map(c=>{const g=stoneList().filter(x=>x.c===c),b=g.find(x=>x.s==='RB'),a=g.find(x=>x.s==='RA');
    return `<tr><td class="c"><b>${c.toFixed(1)}</b>×${HH.heartL(c).toFixed(1)}</td><td class="c">${b.count}石</td><td class="n"><b>${b.mark}</b><div class="sub">${f3(b.ct)}ct</div></td><td style="font-size:11px">${b.brk}</td>
      <td class="c">${a.count}石<div class="sub">取巻${a.halo}＋腕${a.shank}</div></td><td class="n"><b>${a.mark}</b><div class="sub">${f3(a.ct)}ct</div></td><td style="font-size:11px">${a.brk}</td></tr>`;}).join('');
  return `<div class="ec"><h3><span class="no">7</span>ダイヤ 石目・石数一覧<span class="s">Ver.${APP_VER}・価格帯の中石サイズ</span></h3>
   <table class="et2"><tr><th rowspan="2">中石 横×縦</th><th colspan="3">ネックレス・リングB（取巻き）</th><th colspan="3">リングA（取巻き＋腕）</th></tr>
   <tr><th>石数</th><th>石目</th><th>径別内訳</th><th>石数</th><th>石目</th><th>径別内訳</th></tr>${rows}</table>
   <p class="d" style="margin-top:6px">石目＝各径の ct/pc（メレーダイヤ表）×石数の合計を、小数第2位未満切捨てで表記。0.05mm刻みの径の ct/pc は按分の仮値のため、メレーダイヤ表を修正すると石目も変わります。中間サイズ（例 6.2mm）の石目は、デザイナー画面の脇石欄に表示されます。</p></div>`;
}
function haloDefPanel(){""")
rep("   ${haloDefPanel()}\n","   ${haloDefPanel()}\n   ${stoneListPanel()}\n")
# Excel：3枚目「石目・石数」
rep("""  const s2=sheetXml(P,{freeze:3,cols:[12,9,10].concat(HH.C_SIZES.map(()=>13))});""","""  const s2=sheetXml(P,{freeze:3,cols:[12,9,10].concat(HH.C_SIZES.map(()=>13))});
  const Q=[{c:[{v:'ダイヤ 石目・石数一覧（Ver.'+APP_VER+'・'+HH.SPEC+'）',s:3}],ht:24},[{v:'石目＝各径の ct/pc×石数の合計（小数第2位未満切捨て）。0.05mm刻みの径の ct/pc は按分の仮値。'}],
    {c:['中石サイズ','中石 横×縦','アイテム','石数','うち取巻き','うち腕','計算ct','石目（刻印）','径別内訳'].map(v=>({v,s:1})),ht:22}];
  stoneList().forEach(x=>Q.push([{v:x.c,s:5},{v:x.c.toFixed(1)+'×'+HH.heartL(x.c).toFixed(1),s:5},{v:x.nm,s:5},{v:x.count,s:5},{v:x.halo,s:5},{v:x.shank,s:5},{v:Math.round(x.ct*10000)/10000,s:4},{v:x.mark,s:5},{v:x.brk,s:5}]));
  Q.push([]);Q.push({c:['径','ct/pc','表記','区分'].map(v=>({v,s:1})),ht:20});
  HH.MELEE.forEach(m=>Q.push([{v:HH.mmS(m.mm)+'mm',s:5},{v:m.ct,s:4},{v:m.lbl,s:5},{v:m.est?'按分（仮値）':'社内基準',s:5}]));
  const s3=sheetXml(Q,{freeze:3,cols:[10,12,12,8,10,8,10,12,60]});""")
rep("""<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>""",
"""<Override PartName="/xl/worksheets/sheet2.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/><Override PartName="/xl/worksheets/sheet3.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>""")
rep("""<sheet name="販売価格（参考）" sheetId="2" r:id="rId2"/></sheets>""","""<sheet name="販売価格（参考）" sheetId="2" r:id="rId2"/><sheet name="石目・石数" sheetId="3" r:id="rId4"/></sheets>""")
rep("""<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>`;""",
"""<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet3.xml"/></Relationships>`;""")
rep("""{name:'xl/worksheets/sheet2.xml',data:s2}]);""","""{name:'xl/worksheets/sheet2.xml',data:s2},{name:'xl/worksheets/sheet3.xml',data:s3}]);""")
open(dst,'w',encoding='utf-8').write(s);print('ok')

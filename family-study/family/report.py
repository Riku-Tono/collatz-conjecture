# Japanese visual report. Run from family/ on Windows after analyze.py and controls.py.
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import math,csv,os
from pathlib import Path
def read(name):
    with open(name,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def m(t):return float(t)
rows=read('metrics.csv')
end={int(x['t']):x for x in rows if x['kind']=='fixed' and int(x['argument'])==10**10}
pers={int(r['t']):r for r in read('persistence.csv')}
assert len(end)==2188 and round(m(end[0]['obs']),6)==85.362933
W=612;H=852
for family,file in [('J','meiryo.ttc'),('B','meiryob.ttc'),('L','arial.ttf'),('LB','arialbd.ttf')]:
    pdfmetrics.registerFont(TTFont(family,'C:/Windows/Fonts/'+file))
pdf=Canvas('Collatz-family-ja.pdf',pagesize=(W,H),pageCompression=1)
pdf.setTitle('103の相殺はどれほど珍しいか | コラッツ逆像の2,188組比較')
pdf.setAuthor('Collatz 103 / Numerical study')
ink='#10283D'; gray='#476071'; muted='#627985';rule='#D4E1E6';teal='#007968';pale='#E6F5F1';blue='#29629E';red='#BF4426';paper='#FFFFFF';sky='#F2F6F8';gold='#BA7C00'
def box(x,y,w,h,col):
    pdf.setFillColor(HexColor(col));pdf.rect(x,H-y-h,w,h,stroke=0,fill=1)
def line(x,y,x1,y1,col=rule,lw=.6):
    pdf.setLineWidth(lw);pdf.setStrokeColor(HexColor(col));pdf.line(x,H-y,x1,H-y1)
def text(x,y,s,size=10,col=ink,font='J',where='left',cap=None):
    s=str(s);width=pdfmetrics.stringWidth(s,font,size)
    if cap and width>cap:size*=cap/width
    pdf.setFont(font,size);pdf.setFillColor(HexColor(col))
    {'left':pdf.drawString,'center':pdf.drawCentredString,'right':pdf.drawRightString}[where](x,H-y,s)
def lines(y,seq,size=10.2,step=17,x=40,col=gray):
    for j,s in enumerate(seq):text(x,y+step*j,s,size,col,cap=532)
def dot(x,y,r,c):
    pdf.setFillColor(HexColor(c));pdf.circle(x,H-y,r,fill=1,stroke=0)
def header(i,tag,title):
    box(40,25,15,4,teal);text(62,31,'COLLATZ    /    103     +     39,366 t',9,teal,'LB')
    text(572,31,tag,9.3,gray,'B','right');line(40,44,572,44)
    text(39,83,title,23,ink,'B',cap=533)
    line(40,811,572,811);text(40,831,'コラッツ逆像の数値実験     /     2026.12.30',8.2,muted)
    text(572,831,'0'+str(i)+'    /    04',9,gray,'LB','right')
def section(y,s):
    box(40,y-11,3,13,teal);text(51,y,s,13,ink,'B',cap=520)
def table(y,headers,data,weights,high=(),row=24,sz=9.5):
    widths=[532*q/sum(weights) for q in weights]
    for j,items in enumerate([headers]+data):
        yy=y+j*row
        fill=ink if j==0 else pale if j in high else sky if j%2==0 else paper
        box(40,yy,532,row,fill)
        x=40
        for i,(s,w) in enumerate(zip(items,widths)):
            text(x+8 if not i else x+w-8,yy+.5*row+3.4,s,sz if j else min(sz,9.2),paper if not j else teal if j in high else ink,'B' if j in high or not j else 'J','left' if i==0 else 'right',w-13)
            x+=w
    line(40,y+(len(data)+1)*row,572,y+(len(data)+1)*row)
def page():pdf.showPage()
header(1,'01    比較結果','103は、上限を変えても相殺が強い')
lines(111,['初期値を3から100億まで数え、同じ10ステップの合流構造を持つ2,188組を比較した。',
           '上限100億で103の2本はそれぞれ約5.4ポイントずれたが、合わせると差は0.00863ポイントに縮まった。'])
box(40,149,532,76,pale)
for x,top,low in [(56,'99.9204%','103で打ち消された割合'),(237,'4位 / 2,188組','100億の時点での強さ'),(417,'1位 / 2,188組','4時点の最大 E で比較')]:
    text(x,182,top,17.2,teal,'B');text(x,206,low,9.1,gray)
section(259,'2本の誤差が逆向きになるのは、比較群の82.7％')
text(40,281,'縦軸　b 側の誤差（ポイント）',9,gray)
X=lambda v:67+(v+70)*3.18
Y=lambda v:296+(80-v)*2.43
for tick in [-60,-40,-20,0,20,40]:
    line(X(tick),Y(80),X(tick),Y(-25),gray if tick==0 else rule,.75 if tick==0 else .45)
    text(X(tick),Y(-25)+13,tick,8,gray,'L','center')
for tick in [-20,0,20,40,60,80]:
    line(X(-70),Y(tick),X(40),Y(tick),gray if not tick else rule,.75 if not tick else .45)
    text(X(-70)-6,Y(tick)+3,tick,8,gray,'L','right')
pdf.saveState();pdf.setFillAlpha(.50)
for t,r in end.items():
    if not t:continue
    u,v=m(r['da']),m(r['db']);assert -70<=u<=40 and -25<=v<=80
    dot(X(u),Y(v),1.35,blue if int(r['opposite']) else '#A0ACB4')
pdf.restoreState()
pdf.setDash(4,2);line(X(-70),Y(70),X(25),Y(-25),teal,1.2);pdf.setDash()
a=X(m(end[0]['da']));b=Y(m(end[0]['db']))
dot(a,b,5.6,paper);dot(a,b,4,red);line(a+3,b-4,a+28,b-55,red,1.2)
text(a+31,b-56,'103',12,red,'LB')
text(242,583,'横軸　a 側の誤差（ポイント）',9,gray,'J','center')
for y,c,t in [(312,red,'103（t = 0）'),(336,blue,'逆符号  1,808組'),(360,'#A0ACB4','同符号     379組')]:
    dot(437,y-3,3.1,c);text(447,y,t,9.2,ink)
line(432,381,443,381,teal,1.3);text(447,385,'完全相殺の直線',9.2,ink)
lines(417,['1点が整数族の1組。','直線上では2本の','誤差の和が0になる。'],9.4,16,432)
lines(483,['比較群の E の中央値は','0.25866。103では','0.000796 だった。'],9.4,16,432)
section(616,'100億での内訳　実測から法9の予測を引く')
table(631,['103の枝','実測','法9の予測','誤差（ポイント）'],[
['47側','61.304064%','66.729347%','−5.425282'],['143側','24.058869%','18.642220%','＋5.416650'],['合計','85.362933%','85.371566%','−0.008633']],[120,130,130,152],[3],23)
lines(748,['比較の分母は各組の12本の逆像の合計。誤差を u、v として E = |u + v| / (|u| + |v|) を用いた。',
           'E が小さいほど相殺が強く、打ち消された割合は 1 − E。4時点は上限10億、20億、50億、100億。',
           '元の通過条件を適用したときの値は4ページに記した。各表示値は丸め前の分数から計算した。'],9.2,16)
page()
header(2,'02    上限と安定性','一度だけ強い相殺と、持続する相殺')
lines(111,['100億の時点で103より E が小さかったのは t = 148、342、1188。10億の時点で103を上回った',
           '3組とはすべて入れ替わった。そこで、各組の4時点で最も大きい E を比較した。'])
section(170,'相殺されずに残る割合 E の推移　下ほど相殺が強い')
xp=[98,203,308,413];yp=lambda v:205-64*math.log10(v)
for j in range(5):
    y=yp(10**-j);line(98,y,416,y);text(87,y+3,['1','0.1','0.01','0.001','0.0001'][j],8.8,gray,'L','right')
for j,x in enumerate(xp):
    text(x,481,['10億','20億','50億','100億'][j],9,gray,'J','center')
for t,color,position in [(1188,'#8375AA',415),(342,blue,437),(148,gold,457),(945,teal,349),(0,red,388)]:
    yy=[yp(float(pers[t]['E_'+str(z*10**8)])) for z in (10,20,50,100)]
    for j in range(3):line(xp[j],yy[j],xp[j+1],yy[j+1],color,2.4 if not t else 1.3)
    for x,y in zip(xp,yy):dot(x,y,3.4 if t==0 else 2.4,color)
    line(418,yy[-1],444,position-3,color,.8)
    text(449,position,('103（t = 0）' if t==0 else 't = '+str(t)),9.8,color,'B')
text(40,505,'対数目盛。横軸の4点は等間隔で表示。t = 945 は4時点の最大 E が103に次いで小さい組。',9,gray)
table(523,['103の累積値','10億','20億','50億','100億'],[
['E','0.000690','0.000261','0.001188','0.000796'],['順位 / 2,188組','4位','1位','4位','4位']],[126,100,100,100,106],[1],23)
section(629,'初期値を重ならない4区間に分けても、最大 E は最小')
lines(655,['累積値には前の集計が含まれる。そこで各区間だけを取り出し、予測との差を計算し直した。'],9.6)
table(671,['初期値の範囲','3～10億','10億超～20億','20億超～50億','50億超～100億'],[
['103の E','0.000690','0.000168','0.001809','0.000404'],['合計誤差の絶対値','0.00749','0.00183','0.01958','0.00438']],[119,87,108,109,109],[],23,9.2)
lines(764,['単位は下段のみポイント。103の最大 E は0.001809、次点の t = 945 は0.008666。4区間ともに',
           '103の合計誤差は0.02ポイント未満だった。異なる初期値の軌道も合流するため、区間の独立性は仮定しない。'],9.1,16)
page()
header(3,'03    条件を変えた検査','件数をそろえると順位はどう動くか')
lines(111,['上限100億のとき、103の12枝は約30.45億件。比較群は1,542件から約1,801万件に分かれる。',
           '件数の差と、根の大きさの差を別々に調整し、最大 E による順位を調べた。'])
section(167,'同じ条件を満たした組だけを比較')
table(183,['比較方法','評価した3～4時点','組数','103の最大 E','順位'],[
['上限を統一','10億・20億・50億・100億','2,188','0.001188','1位'],
['12枝の件数','100・300・1,000件','2,188','0.301100','866位'],
['12枝の件数','3,000・1万・3万件','350','0.079317','24位'],
['12枝の件数','1万・3万・10万件','108','0.056151','8位'],
['12枝の件数','3万・10万・30万件','36','0.011499','1位'],
['上限 / 合流先','10・30・100倍','2,188','0.056906','61位'],
['上限 / 合流先','100・300・1,000倍','255','0.056906','16位'],
['上限 / 合流先','1,000・3,000・1万倍','26','0.014518','1位']],[112,168,82,97,73],[1,5],23.3,9.1)
lines(415,['件数比較では小さい初期値から指定件数に達した時点を使う。倍率比較の上限は合流先 c(t) の指定倍。',
           '100億までに全時点を観測できた組だけが残るため、大きな件数の行ほど対象は偏る。小さい件数では',
           '割合の刻みも粗い。たとえば100件なら1件が1ポイントに相当し、順位は大きく変動する。'],9.5,16)
section(491,'法9の先で、3つのグループに差が現れる')
lines(516,['t を3で割った余りで比較群を分けると各729組。1世代の予測はほぼ同じだが、奇数逆像をもう',
           '1世代たどると、a 側だけ法27の違いが効く。100億での実測中央値の高低も同じ順序になった。'],9.5,16)
table(556,['t の余り','1世代の予測','2世代の予測','実測中央値','逆符号の組数'],[
['0','85.196%','88.832%','90.106%','679 / 729'],
['1','85.196%','83.779%','81.687%','515 / 729'],
['2','85.196%','87.792%','85.354%','614 / 729']],[88,115,115,105,109],[],24)
lines(675,['表は各組の割合の中央値。2世代予測は法9の重みを次の奇数逆像にもう一度適用したもの。',
           '2,187組の合計率に対する平均絶対誤差は6.295ポイントから5.765ポイントに低下した。'],9.4,16)
box(40,720,532,74,pale)
text(53,743,'同じ局所構造でも、相殺は必ずしも起きない',11.5,teal,'B')
lines(765,['t = 2 の合流先は78,835。100億で a 側が −5.868、b 側が −3.675ポイントと両方下振れし、',
           'E = 1 となった。2本が F(x) = 3x + 2 でつながることだけでは、誤差の相殺を保証できない。'],9.1,15,53)
page()
header(4,'04    計算の定義と検証','比較の分母と、元のA型率を区別する')
section(121,'整数族と12本の枝')
lines(146,['T は偶数なら x/2、奇数なら (3x+1)/2。t = 0, 1, …, 2187 とし、各組を次の式で作った。',
           'a(t) = 47 + 18,432t　　 b(t) = 143 + 55,296t　　 c(t) = 103 + 39,366t',
           'どちらの枝も10ステップ後に c(t) に着く。合流経路から外れる10本を加え、下表の根を得る。'],9.8,18)
table(204,['根の定数項','t の係数','根の定数項','t の係数','根の定数項','t の係数'],[
['47','18,432','322','124,416','970','373,248'],
['143','55,296','484','186,624','1,456','559,872'],
['142','55,296','430','165,888','274','104,976'],
['214','82,944','646','248,832','412','157,464']],[85,91,85,91,85,95],[],21.8,9)
section(342,'主比較と重み')
lines(366,['各根 r を通る初期値を 3 ≦ n ≦ N で1回ずつ数え、12本の合計を S とする。組内の12本は互いに',
           '重複しない。他の組にも入る軌道はそれぞれで数える。a、b 各枝の件数を S で割った値が実測値。',
           '予測は w(r) = C(r mod 9) / (21r) を12本の総和で割る。C は余り0から順に 0,20,40,0,17,10,0,5,34。',
           '2世代では各枝の重みを、奇数逆像 p = (2^e × r − 1)/3 が整数となる正の e について、',
           '3 C(p mod 9) / (21 × 2^e × r) の総和で置き換える。法27で18周期なので等比級数として計算できる。'],9.45,17)
section(470,'元の通過条件でも確認')
lines(493,['103では残り64～95から32～63へ直接移るブロックを要求し、初期値が偶数のときは最初の割り算も',
           '1ブロックに含める。通過を末尾に長さ1が3回続くものがA型。比較群は各合流先の残り回数を基準に、',
           '同じ幅で区間を平行移動した。上側の区間を丸ごと飛び越す例は別計算で100億まで0件と確認した。'],9.4,16)
box(40,547,532,67,pale)
text(53,571,'103での元のA型率　2,599,644,586 / 3,045,402,097 = 85.362934%',11.2,teal,'B',cap=503)
text(53,595,'100億では S に15点を加え36点を引く。分子には初期値142と430を加えた。',9.4,gray)
lines(637,['この移動した通過条件では、103は100億時点で3位、4時点の最大 E で1位。小さい上限では有限個の',
           '補正の影響が大きい。主比較の順位と混ぜず、別列に保存した。'],9.4,16)
section(690,'計算と解釈の範囲')
lines(713,['C# で逆像を10段まで先に記録し、途中で根を通らない区間だけ11ステップをまとめて計算した。',
           '別実装の Python で1,000万までの730組 × 12本と通過条件を照合し、全件一致。順位判定は有理数で実施。',
           'この比較は 3^7 = 2,187 組と基準の103に限る記述統計。順位は偶然の確率を表さない。比較方法や',
           '上限を変えれば順位は変わる。相殺の一般則や極限値の証明は含まない。'],9.3,17)
page()
pdf.save()

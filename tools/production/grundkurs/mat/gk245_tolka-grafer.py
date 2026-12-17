import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# utan apparat, taxi, stiger, smittspridningen
fix('s.taxameter.1', defSv='En mätare i en bil som man betalar för att åka med. Den räknar ut vad resan kostar efter tid och sträcka.',
    defJa='お{金|かね}を{払|はら}って{乗|の}る{車|くるま}（タクシー）にある{計器|けいき}。{時間|じかん}と{距離|きょり}から{料金|りょうきん}を{計算|けいさん}する。')
fix('s.över-tid.1', explanation={
    'sv': 'Över tid betyder att man ser på hur något blir under en lång tid. Uttrycket används ofta om förändringar, till exempel att priser blir högre över tid.',
    'ja': '「över tid」は、{長|なが}い{期間|きかん}の{中|なか}で{何|なに}かがどうなるかを{見|み}るときに{使|つか}います。{物価|ぶっか}が{時間|じかん}とともに{上|あ}がる、というように、よく{変化|へんか}について{使|つか}います。'})
fix('s.plana-ut.1', explanation={
    'sv': 'Att plana ut betyder att en kurva som har gått brant uppåt eller nedåt blir nästan vågrät. Det som mäts ökar eller minskar inte längre särskilt mycket. Man säger till exempel att priserna planar ut, att antalet sjuka planar ut eller att ett barns längd planar ut när det blir vuxet.',
    'ja': '「plana ut」は、{急|きゅう}に{上|あ}がったり{下|さ}がったりしていた{線|せん}が、ほとんど{水平|すいへい}になることです。{測|はか}っているものが、もうあまり{増|ふ}えたり{減|へ}ったりしません。「priserna planar ut（{物価|ぶっか}が{横|よこ}ばいになる）」「antalet sjuka planar ut（{病人|びょうにん}の{数|かず}が{横|よこ}ばいになる）」、{大人|おとな}になって{身長|しんちょう}の{伸|の}びが{止|と}まる、などに{使|つか}います。'})
reading = ('Att läsa en graf', [
 'En graf kan visa hur något ändras över tid. Då står tiden på tidsaxeln, som oftast är x-axeln. Man läser grafen från vänster till höger, som en berättelse: vad hände först, och vad hände sedan?',
 'När Karin var sjuk, mätte hon temperaturen morgon och kväll i fyra dagar. Hon förde in varje mätvärde i en tabell och ritade sedan en feberkurva. Det lägsta värdet var 37,0 grader den första morgonen. Det högsta värdet var 39,2 grader den andra kvällen. Sedan gick febern ner, och de sista dagarna började kurvan plana ut på ungefär 37 grader.',
 'Grafen visar alltså sjukdomens förlopp. Man ser snabbt när febern var som högst och när den började gå ner. I en tabell är det svårare att se.',
 'En graf kan också visa hur ett pris ändras. En taxameter räknar ut vad en resa kostar. Den visar först en startavgift, och sedan ökar priset för varje kilometer. Grafen för priset är därför stigande. Om bilen står still i en kö, ökar priset ofta ändå lite, eftersom även tiden kostar pengar.'],
 [ch('q1', 'detail', 'Vilken axel är oftast tidsaxeln?', ['x-axeln', 'y-axeln', 'Båda axlarna', 'Ingen av axlarna'],
     'Då står tiden på tidsaxeln, som oftast är x-axeln.', '{時間軸|じかんじく}はたいていx{軸|じく}です。'),
  ch('q2', 'detail', 'Vilket var det högsta värdet i Karins feberkurva?', ['39,2 grader', '37,0 grader', '37 grader', '38 grader'],
     'Det högsta värdet var 39,2 grader den andra kvällen.', '{最大値|さいだいち}は2{日目|にちめ}の{夜|よる}の39,2{度|ど}でした。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Efter några dagar började kurvan … på 37 grader.”', ['plana ut', 'föra in', 'pricka in', 'skriva om'],
     'Sedan gick febern ner, och de sista dagarna började kurvan plana ut på ungefär 37 grader.', '{線|せん}がほとんど{水平|すいへい}になることを「plana ut」と{言|い}います。'),
  tf('q4', 'inference', 'Det är lättare att se när febern var som högst i en tabell än i en graf.', False,
     'I en tabell är det svårare att se.', 'グラフのほうが、{熱|ねつ}がいつ{最|もっと}も{高|たか}かったかがすぐにわかります。'),
  ch('q5', 'inference', 'Varför ökar priset på taxametern även när bilen står still?', ['Eftersom även tiden kostar pengar', 'Eftersom startavgiften ökar', 'Eftersom bilen kör fort', 'Eftersom kurvan planar ut'],
     'Om bilen står still i en kö, ökar priset ofta ändå lite, eftersom även tiden kostar pengar.', '{時間|じかん}にもお{金|かね}がかかるので、{止|と}まっていても{料金|りょうきん}が{少|すこ}し{上|あ}がります。')])
conv = ('Ni pratar om grafer som ni har sett i vardagen, i vården och i nyheterna.',
 ['Har du någon gång ritat eller läst en feberkurva? När?', 'Vilka grafer över tid ser du i nyheterna, till exempel om priser eller väder?',
  'Vad tycker du är lättast att läsa, en tabell eller en graf? Varför?', 'Vilka saker i ditt liv har ändrats mycket över tid och sedan planat ut?'])
gk(245, 'tolka-grafer', 'Tolka grafer', 'グラフを{読|よ}み{取|と}る',
   'Lär dig läsa en graf över tid, hitta högsta och lägsta värde och beskriva hur något har utvecklats.',
   '{時間|じかん}の{変化|へんか}を{表|あらわ}すグラフを{読|よ}み、{最大値|さいだいち}と{最小値|さいしょうち}を{見|み}つけ、{物事|ものごと}がどのように{変|か}わってきたかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['matematik', 'grafer'])

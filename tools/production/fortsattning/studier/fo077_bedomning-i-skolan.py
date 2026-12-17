import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.skriftligt-omdöme.1', explanation={
    'sv': 'I de årskurser där eleverna inte får betyg, alltså årskurs 1–5, får de i stället skriftliga omdömen. Läraren skriver hur eleven utvecklas i ämnena och vad eleven kan göra för att bli bättre. En bedömning är det läraren tänker och kommer fram till om elevens arbete; i ett skriftligt omdöme berättar läraren om den för eleven och familjen. Skriftliga omdömen används ofta som underlag vid utvecklingssamtalet.',
    'ja': '{成績|せいせき}がつかない1〜5{年生|ねんせい}では、その{代|か}わりに{文章|ぶんしょう}による{評価|ひょうか}を{受|う}け{取|と}ります。{先生|せんせい}は、{各教科|かくきょうか}で{生徒|せいと}がどう{伸|の}びているか、もっとよくなるために{何|なに}ができるかを{書|か}きます。「bedömning（{評価|ひょうか}）」は{先生|せんせい}が{生徒|せいと}の{学習|がくしゅう}について{考|かんが}えて{出|だ}した{判断|はんだん}のことで、「skriftligt omdöme」はそれを{生徒|せいと}と{家族|かぞく}に{伝|つた}える{文章|ぶんしょう}です。この{所見|しょけん}は、{三者面談|さんしゃめんだん}の{資料|しりょう}としてよく{使|つか}われます。'})
fix('s.varva.1', examples=[
    {'sv': 'Försök att varva arbete vid datorn med rörelse.', 'ja': 'パソコンでの{仕事|しごと}と{体|からだ}を{動|うご}かすことを{交互|こうご}にするようにしましょう。'},
    {'sv': 'Försök att varva svåra uppgifter med lätta.', 'ja': '{難|むずか}しい{課題|かだい}と{簡単|かんたん}な{課題|かだい}を{交互|こうご}にやってみましょう。'}],
    explanation={'sv': 'Att varva betyder att man växlar mellan olika saker, så att man inte gör samma sak hela tiden. Man kan varva arbete med vila, svårt med lätt eller hård träning med lugna dagar. Ordet är vanligt i råd om hälsa och om att plugga. Man säger varva något med något.',
                 'ja': '「varva」は、ずっと{同|おな}じことをしないように、{違|ちが}うことを{交互|こうご}にすることです。{仕事|しごと}と{休息|きゅうそく}、{難|むずか}しいことと{簡単|かんたん}なこと、きついトレーニングと{軽|かる}い{日|ひ}などを{交互|こうご}にします。{健康|けんこう}や{勉強|べんきょう}についての{助言|じょげん}でよく{使|つか}われます。「varva ～ med ...（～と…を{交互|こうご}にする）」と{言|い}います。'})
reading = ('Hur eleverna bedöms', [
 'I den svenska skolan har betygsskalan sex steg, från A till F. För att läraren ska kunna sätta betyg på ett rättvist sätt finns det betygskriterier. De beskriver vad eleven ska kunna för betygen E, C och A. Läraren jämför elevens arbete med dem och bestämmer sedan vilket betyg som passar bäst.',
 'I vissa årskurser gör eleverna nationella prov, till exempel i svenska, engelska och matematik. Proven är likadana i hela landet. Läraren ska ta särskild hänsyn till resultatet, men provet bestämmer inte ensamt vilket betyg eleven får.',
 'Från årskurs 6 får eleverna ett terminsbetyg i slutet av varje termin. Det visar hur eleven ligger till just då. I de lägre årskurserna får eleverna i stället ett skriftligt omdöme, där läraren med ord beskriver hur det går i olika ämnen.',
 'En gång varje termin har eleven ett utvecklingssamtal med sin mentor och sina föräldrar. Där pratar man om vad som går bra och vad eleven behöver arbeta mer med. För yngre elever skriver man också en individuell utvecklingsplan med några tydliga mål.',
 'Bedömning finns också efter grundskolan. På en yrkesutbildning, till exempel till snickare, varvar eleverna teori i klassrummet med praktik på en arbetsplats. Där bedöms de inte bara efter vad de vet, utan också efter vad de kan göra med händerna.'],
 [ch('q1', 'detail', 'För vilka betyg finns det betygskriterier?', ['E, C och A', 'Bara A', 'Alla sex betygen', 'Bara F'],
     'De beskriver vad eleven ska kunna för betygen E, C och A.', '{評価基準|ひょうかきじゅん}は、E、C、Aの{成績|せいせき}のために{何|なに}ができればよいかを{説明|せつめい}しています。'),
  tf('q2', 'detail', 'Det nationella provet bestämmer ensamt vilket betyg eleven får.', False,
     'Läraren ska ta särskild hänsyn till resultatet, men provet bestämmer inte ensamt vilket betyg eleven får.', '{全国学力|ぜんこくがくりょく}テストの{結果|けっか}は{重視|じゅうし}されますが、それだけで{成績|せいせき}が{決|き}まるわけではありません。'),
  ch('q3', 'usage', 'Vilket ord passar? Det betyg som en elev får i slutet av en termin kallas …', ['terminsbetyg', 'betygsskala', 'yrkesutbildning', 'utvecklingssamtal'],
     'Från årskurs 6 får eleverna ett terminsbetyg i slutet av varje termin.', '{学期|がっき}の{終|お}わりにもらう{成績|せいせき}は「terminsbetyg（{学期末|がっきまつ}の{成績|せいせき}）」です。'),
  tf('q4', 'inference', 'En elev i årskurs 3 får troligen ett skriftligt omdöme i stället för betyg.', True,
     'I de lägre årskurserna får eleverna i stället ett skriftligt omdöme, där läraren med ord beskriver hur det går i olika ämnen.', '{低|ひく}い{学年|がくねん}では{成績|せいせき}の{代|か}わりに、{文章|ぶんしょう}による{評価|ひょうか}をもらいます。'),
  ch('q5', 'inference', 'Vad gör eleverna på en yrkesutbildning, enligt texten?', ['De varvar teori med praktik', 'De läser bara teori', 'De får inga betyg alls', 'De gör bara nationella prov'],
     'På en yrkesutbildning, till exempel till snickare, varvar eleverna teori i klassrummet med praktik på en arbetsplats.', '{職業教育|しょくぎょうきょういく}では、{教室|きょうしつ}での{理論|りろん}と{職場|しょくば}での{実習|じっしゅう}を{交互|こうご}に{行|おこな}います。')])
conv = ('Ni jämför hur elever bedöms i Sverige och i Japan.',
 ['Finns det något som liknar nationella prov i Japan?', 'Är det bättre att få ett skriftligt omdöme än ett betyg för små barn?',
  'Hade du utvecklingssamtal eller något liknande när du gick i skolan?', 'Hur brukar du varva studier med vila?'])
fo(77, 'bedomning-i-skolan', 'Bedömning i skolan', '{学校|がっこう}での{評価|ひょうか}',
   'Lär dig förstå hur svenska elever bedöms, från skriftliga omdömen till betyg och nationella prov, och vad man pratar om på ett utvecklingssamtal.',
   'スウェーデンの{生徒|せいと}が、{文章|ぶんしょう}による{評価|ひょうか}から{成績|せいせき}や{全国学力|ぜんこくがくりょく}テストまで、どのように{評価|ひょうか}されるか、そして{三者面談|さんしゃめんだん}で{何|なに}を{話|はな}すかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'betyg'])

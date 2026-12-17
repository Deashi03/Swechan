import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.utvandring.1', explanation={
 'sv': 'Ordet ser flytten från det land som människor lämnar. För landet som de kommer till är samma människor i stället nya invånare.',
 'ja': 'この{言葉|ことば}は、{人々|ひとびと}が{離|はな}れる{国|くに}の{側|がわ}から{見|み}た{移動|いどう}を{表|あらわ}します。{移|うつ}り{住|す}む{先|さき}の{国|くに}から{見|み}ると、{同|おな}じ{人々|ひとびと}は{新|あたら}しい{住民|じゅうみん}になります。'})
fix('s.slum.1', examples=[
 {'sv': 'Han växte upp i en slum långt från stadens centrum.', 'ja': '{彼|かれ}は{町|まち}の{中心|ちゅうしん}から{遠|とお}いスラムで{育|そだ}ちました。'},
 {'sv': 'Slummen revs och nya hus byggdes.', 'ja': 'スラムは{取|と}り{壊|こわ}され、{新|あたら}しい{家|いえ}が{建|た}てられました。'}])
reading = ('Livet i 1800-talets städer', [
 'Under 1800-talet hade Sverige en stor befolkningsökning. År 1800 bodde ungefär 2,3 miljoner människor i landet, och år 1900 var de över fem miljoner. Det fanns inte arbete och mark till alla på landsbygden.',
 'Många blev statare. En statare arbetade på en stor gård och fick det mesta av lönen som mat och en enkel bostad. Statarna hade det svårt, och många ville bort. En del valde utvandring: mellan 1850 och 1930 reste omkring 1,3 miljoner svenskar till Amerika. Andra flyttade till de svenska städerna.',
 'Stockholm växte från omkring 90 000 invånare år 1850 till 300 000 år 1900. De nya inflyttarna behövde någonstans att bo. Därför byggde man hyreskaserner, stora hus med många små lägenheter. Familjerna var ofta mycket trångbodda. Fem eller sex personer kunde bo i ett enda rum och kök.',
 'I de fattigaste delarna av staden fanns slum. De sanitära förhållandena var dåliga: det fanns inga vattenledningar i husen, och avloppen var öppna. Därför spreds sjukdomar lätt. År 1834 kom kolera till Sverige, och tusentals människor dog.',
 'Men städerna förändrades också till det bättre. I slutet av 1800-talet byggde man vattenledningar och avlopp, och sjukdomarna blev färre. Gaslyktor lyste upp gatorna på kvällen, så att det blev tryggare att gå ute. För många var staden trots allt en plats med nya möjligheter.',
 ], [
  ch('q1', 'detail', 'Hur många människor bodde i Sverige år 1900?', ['Över fem miljoner', 'Ungefär 2,3 miljoner', 'Ungefär 300 000', 'Omkring 1,3 miljoner'],
     'År 1800 bodde ungefär 2,3 miljoner människor i landet, och år 1900 var de över fem miljoner.', '1800{年|ねん}には{約|やく}230{万人|まんにん}でしたが、1900{年|ねん}には500{万人|まんにん}を{超|こ}えていました。'),
  ch('q2', 'usage', 'Vilket ord passar? När många personer bor i en för liten bostad är de …', ['trångbodda', 'sanitära', 'inflyttare', 'statare'],
     'Familjerna var ofta mycket trångbodda.', '{家族|かぞく}はたいてい、{狭|せま}い{家|いえ}に{大勢|おおぜい}で{住|す}んでいました。'),
  tf('q3', 'detail', 'Statarna fick det mesta av lönen i pengar.', False,
     'En statare arbetade på en stor gård och fick det mesta av lönen som mat och en enkel bostad.', '{住|す}み{込|こ}みの{農業労働者|のうぎょうろうどうしゃ}は、{給料|きゅうりょう}の{大部分|だいぶぶん}を{食料|しょくりょう}と{簡素|かんそ}な{住|す}まいで{受|う}け{取|と}っていました。'),
  ch('q4', 'inference', 'Varför spreds sjukdomar lätt i slummen?', ['Det saknades rent vatten och riktiga avlopp', 'Det fanns för många gaslyktor', 'Husen var för stora', 'Folk flyttade till Amerika'],
     'De sanitära förhållandena var dåliga: det fanns inga vattenledningar i husen, och avloppen var öppna.', '{衛生状態|えいせいじょうたい}が{悪|わる}く、{家|いえ}には{水道|すいどう}がなく、{下水|げすい}は{外|そと}に{流|なが}れたままでした。'),
  tf('q5', 'inference', 'Gaslyktorna gjorde det lättare att vara ute på kvällen.', True,
     'Gaslyktor lyste upp gatorna på kvällen, så att det blev tryggare att gå ute.', 'ガス{灯|とう}が{夜|よる}の{通|とお}りを{照|て}らしたので、{外|そと}を{歩|ある}くのがより{安全|あんぜん}になりました。'),
 ])
conv = ('Ni pratar om hur människor bodde och levde i städerna förr och nu.',
 ['Skulle du hellre ha bott på landsbygden eller i staden på 1800-talet? Varför?', 'Har någon i din familj flyttat till ett annat land eller en annan stad? Varför?',
  'Finns det trångboddhet eller slum i städer i dag? Var?', 'Vad gör en stad trygg och bra att bo i, tycker du?'])
fd(62, 'livet-i-1800-talets-stader', 'Livet i 1800-talets städer', '1800{年代|ねんだい}の{都市|とし}の{暮|く}らし',
   'Lär dig berätta varför så många lämnade landsbygden på 1800-talet, hur de bodde i de växande städerna och hur städerna sedan blev friskare och tryggare.',
   '1800{年代|ねんだい}に{多|おお}くの{人|ひと}がなぜ{田舎|いなか}を{離|はな}れたのか、{大|おお}きくなる{都市|とし}でどのように{暮|く}らしていたのか、そして{都市|とし}がどのように{健康的|けんこうてき}で{安全|あんぜん}になっていったのかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', '1800-talet', 'urbanisering'])

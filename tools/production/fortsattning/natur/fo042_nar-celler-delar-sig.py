import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.mitos.1', examples=[{'sv': 'Nya hudceller bildas genom mitos.', 'ja': '{新|あたら}しい{皮膚|ひふ}の{細胞|さいぼう}は{体細胞分裂|たいさいぼうぶんれつ}でつくられます。'},
  {'sv': 'Efter en mitos finns det två likadana celler.', 'ja': '{体細胞分裂|たいさいぼうぶんれつ}のあとには、{同|おな}じ{細胞|さいぼう}が2つできます。'}])
fix('s.embryo.1', explanation={
 'sv': 'Ett embryo är det allra första stadiet efter befruktningen. Äggcellen delar sig om och om igen, och snart finns det hundratals celler. Hos människor säger man embryo under de första åtta veckorna efter befruktningen. Efter det använder man ett annat ord för det växande barnet.',
 'ja': '「embryo（{胚|はい}）」は、{受精|じゅせい}してすぐの{最初|さいしょ}の{段階|だんかい}です。{卵子|らんし}が{何度|なんど}も{分裂|ぶんれつ}し、まもなく{何百|なんびゃく}もの{細胞|さいぼう}になります。{人間|にんげん}では、{受精|じゅせい}から{最初|さいしょ}の8{週間|しゅうかん}を「embryo」と{呼|よ}びます。そのあと{育|そだ}っていく{赤|あか}ちゃんには{別|べつ}の{言葉|ことば}を{使|つか}います。'})
fix('s.sårläkning.1', explanation={
 'sv': 'Vid sårläkning stoppar kroppen först blödningen och bildar ett hårt skydd över såret. Under skyddet delar sig cellerna i kanten av såret och fyller hålet med nya celler. Ett litet skrubbsår läker ofta på en vecka eller två. Ett stort eller djupt sår kan synas på huden i många år.',
 'ja': '{傷|きず}が{治|なお}るとき、{体|からだ}はまず{出血|しゅっけつ}を{止|と}めて、{傷|きず}の{上|うえ}にかたいかさぶたをつくります。その{下|した}では、{傷|きず}のふちの{細胞|さいぼう}が{分裂|ぶんれつ}して、{新|あたら}しい{細胞|さいぼう}で{穴|あな}をうめます。{小|ちい}さなすり{傷|きず}なら、たいてい1〜2{週間|しゅうかん}で{治|なお}ります。{大|おお}きな{傷|きず}や{深|ふか}い{傷|きず}は、{何年|なんねん}も{肌|はだ}に{跡|あと}が{見|み}えることがあります。'})
fix('s.tillväxt.2', defSv='Det som sker när en växt, ett djur eller ett barn blir större.')
reading = ('Celler som delar sig', [
 'I kroppen delar sig celler hela tiden. Den vanliga celldelningen kallas mitos. Vid en mitos blir en cell till två dotterceller, som har precis samma arvsmassa som den första cellen. Bakterier förökar sig på samma sätt: en blir två, två blir fyra och så vidare.',
 'Varje människa börjar som en enda cell. Den delar sig om och om igen, och efter några dagar är embryot en liten boll av celler. Efter åtta veckor kallas det växande barnet foster. Ibland delar sig ett tidigt embryo i två delar. Då blir det tvillingar som är nästan helt lika.',
 'I ett tidigt embryo finns stamceller, som kan bli nästan alla sorters celler. Även vuxna har stamceller, till exempel i huden. De behövs för kroppens tillväxt och för att ersätta gamla celler.',
 'Celldelning är också viktig vid sårläkning. När man har fått ett sår delar sig cellerna i kanten av såret, tills hålet är fyllt med nya celler.',
 'Men celldelningen måste kunna stoppas. Varje cell har kontroller som stoppar den när något är fel. Om kontrollerna inte fungerar, kan cellerna fortsätta att dela sig och bilda en tumör. Om cellerna i en tumör sprider sig till andra delar av kroppen, kallas sjukdomen cancer.'],
 [ch('q1', 'detail', 'Vad är typiskt för dottercellerna efter en mitos?', ['De har samma arvsmassa som den första cellen', 'De har hälften av arvsmassan', 'De är könsceller', 'De kan inte dela sig'],
     'Vid en mitos blir en cell till två dotterceller, som har precis samma arvsmassa som den första cellen.', '{体細胞分裂|たいさいぼうぶんれつ}でできる{娘細胞|じょうさいぼう}は、もとの{細胞|さいぼう}とまったく{同|おな}じ{遺伝情報|いでんじょうほう}をもちます。'),
  ch('q2', 'usage', 'Vad kallas barnet i magen när det har gått mer än åtta veckor?', ['Foster', 'Embryo', 'Stamcell', 'Tvilling'],
     'Efter åtta veckor kallas det växande barnet foster.', '8{週間|しゅうかん}を{過|す}ぎると「foster（{胎児|たいじ}）」と{呼|よ}びます。'),
  tf('q3', 'inference', 'Tvillingar som är nästan helt lika kommer från samma äggcell.', True,
     'Ibland delar sig ett tidigt embryo i två delar.', '{一|ひと}つの{胚|はい}が{二|ふた}つに{分|わ}かれるので、もとは{同|おな}じ{一|ひと}つの{卵子|らんし}です。'),
  tf('q4', 'detail', 'Bara embryon har stamceller.', False,
     'Även vuxna har stamceller, till exempel i huden.', '{大人|おとな}にも、たとえば{皮膚|ひふ}に{幹細胞|かんさいぼう}があります。'),
  ch('q5', 'inference', 'Vad kan hända om cellernas kontroller inte fungerar?', ['Det kan bildas en tumör', 'Såret läker snabbare', 'Det blir tvillingar', 'Cellerna slutar dela sig'],
     'Om kontrollerna inte fungerar, kan cellerna fortsätta att dela sig och bilda en tumör.', '{仕組|しく}みがはたらかないと、{細胞|さいぼう}が{分裂|ぶんれつ}を{続|つづ}けて{腫瘍|しゅよう}ができることがあります。')])
conv = ('Ni pratar om hur kroppen växer och läker.',
 ['Har du fått ett sår som tog lång tid att läka? Vad hände?', 'Känner du några tvillingar? Är de lika eller olika?',
  'Vad tycker du om forskning med stamceller?', 'Vad gör man i Japan för att upptäcka cancer tidigt?'])
fo(42, 'nar-celler-delar-sig', 'När celler delar sig', '{細胞|さいぼう}が{分裂|ぶんれつ}するとき',
   'Lär dig förklara hur vanlig celldelning går till, hur ett barn börjar växa, hur ett sår läker och vad som händer när celldelningen inte kan stoppas.',
   'ふつうの{細胞分裂|さいぼうぶんれつ}のしくみ、{赤|あか}ちゃんがどのように{育|そだ}ちはじめるか、{傷|きず}がどう{治|なお}るか、そして{細胞分裂|さいぼうぶんれつ}が{止|と}まらないと{何|なに}が{起|お}こるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'celler'])

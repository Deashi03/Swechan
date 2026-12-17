import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.styra.3', defSv='Få en maskin eller en apparat att arbeta på ett visst sätt, till exempel med en knapp, en app eller en mobil.',
    defJa='ボタン、アプリ、スマートフォンなどで、{機械|きかい}や{装置|そうち}を{決|き}まったやり{方|かた}で{動|うご}かす。',
    examples=[{'sv': 'En liten dator styr pumpen i källaren.', 'ja': '{小|ちい}さなコンピューターが{地下室|ちかしつ}のポンプを{制御|せいぎょ}しています。'},
              {'sv': 'Ljuset i hela huset styrs från en enda knapp.', 'ja': '{家|いえ}{全体|ぜんたい}の{明|あ}かりが、たった{一|ひと}つのボタンで{操作|そうさ}されています。'}])
fix('s.hjulinställning.1', explanation={
    'sv': 'Om man kör hårt över en kantsten eller ett djupt hål i vägen kan hjulens vinkel ändras lite. Då drar bilen snett, och däcken blir ojämnt slitna. Vid en hjulinställning mäter verkstaden vinklarna med en maskin och ställer in dem igen. Att balansera hjulen är något annat: då lägger man små vikter på hjulet så att det inte vibrerar.',
    'ja': '{縁石|えんせき}や{道|みち}の{深|ふか}い{穴|あな}の{上|うえ}を{強|つよ}く{走|はし}ると、{車輪|しゃりん}の{角度|かくど}が{少|すこ}し{変|か}わることがあります。すると{車|くるま}が{片側|かたがわ}に{流|なが}れ、タイヤが{不均一|ふきんいつ}にすり{減|へ}ります。アライメント{調整|ちょうせい}では、{整備工場|せいびこうじょう}が{機械|きかい}で{角度|かくど}を{測|はか}り、{元|もと}に{戻|もど}します。「balansera hjulen（ホイールバランス{調整|ちょうせい}）」は{別|べつ}の{作業|さぎょう}で、{車輪|しゃりん}が{振動|しんどう}しないようにホイールに{小|ちい}さなおもりを{付|つ}けることです。'})
fix('s.hjulupphängning.1',
    examples=[{'sv': 'Efter krocken var hjulupphängningen skadad.', 'ja': '{衝突|しょうとつ}のあと、サスペンションが{傷|いた}んでいました。'},
              {'sv': 'Bilar som ska köra i skog och på dåliga vägar har kraftiga hjulupphängningar.', 'ja': '{森|もり}や{悪|わる}い{道|みち}を{走|はし}る{車|くるま}には、{頑丈|がんじょう}なサスペンションがついています。'}],
    explanation={'sv': 'Hjulupphängningen är det som sitter mellan hjulet och resten av bilen. Den ska hålla hjulet på rätt plats men ändå låta det gå upp och ner över hål i vägen. Om något i hjulupphängningen är trasigt kan det låta konstigt, och bilen kan bli svår att styra. Fjädring betyder mindre: det handlar bara om hur mjukt bilen tar emot hålen.',
                 'ja': 'サスペンションは、{車輪|しゃりん}と{車|くるま}の{残|のこ}りの{部分|ぶぶん}の{間|あいだ}にあるものです。{車輪|しゃりん}を{正|ただ}しい{位置|いち}に{保|たも}ちながら、{道|みち}の{穴|あな}の{上|うえ}では{上下|じょうげ}に{動|うご}けるようにします。どこかが{壊|こわ}れるとガタガタ{音|おと}がしたり、ハンドル{操作|そうさ}が{難|むずか}しくなったりします。「fjädring」はもっと{狭|せま}い{意味|いみ}の{言葉|ことば}で、{穴|あな}をどれだけやわらかく{受|う}け{止|と}めるかだけを{指|さ}します。'})

reading = ('Att styra och bromsa säkert', [
 'För att styra en bil vrider föraren på ratten, och framhjulen vänder sig åt samma håll. Nästan alla bilar har i dag servostyrning. Den gör att man behöver mycket mindre kraft för att vrida ratten, särskilt när bilen står still eller kör långsamt.',
 'Hjulen sitter fast i bilen genom hjulupphängningen, alltså fjädrar, stötdämpare och armar som låter hjulen gå upp och ner. Själva hjulet består av en fälg av metall som däcket sitter på. Om man kör hårt över en kantsten kan hjulens vinkel ändras. Då börjar bilen dra snett, och föraren måste hela tiden styra lite åt andra hållet. Det lagar man med en hjulinställning på en verkstad.',
 'När man måste stanna mycket snabbt, till exempel när en älg springer ut på vägen, får man nödbromsa. Förr kunde hjulen då låsa sig. Ett hjul som har låst sig glider över vägen, och då går det inte att styra bilen.',
 'Därför har alla nya bilar ABS-bromsar. Systemet känner när ett hjul är på väg att låsa sig och släpper bromsen lite, många gånger i sekunden. Föraren kan då trampa hårt på bromsen och samtidigt styra runt det som står i vägen.',
 'I långa nedförsbackar är det bättre att motorbromsa. Man släpper gasen och lägger i en lägre växel, så att motorn håller emot. Då blir inte bromsarna för varma, och man har dem kvar när man verkligen behöver dem.'],
 [ch('q1', 'detail', 'Vad gör servostyrning?', ['Gör att man behöver mindre kraft för att vrida ratten', 'Gör att hjulen låser sig', 'Bromsar bilen i backar', 'Mäter hjulens vinkel'],
     'Den gör att man behöver mycket mindre kraft för att vrida ratten, särskilt när bilen står still eller kör långsamt.', 'パワーステアリングがあると、ずっと{小|ちい}さな{力|ちから}でハンドルを{回|まわ}せます。'),
  tf('q2', 'detail', 'Ett hjul som har låst sig går lätt att styra.', False,
     'Ett hjul som har låst sig glider över vägen, och då går det inte att styra bilen.', 'ロックした{車輪|しゃりん}は{道|みち}の{上|うえ}をすべるので、ハンドル{操作|そうさ}ができません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Bilen vill hela tiden åka åt höger. Den ___.”', ['drar snett', 'låser sig', 'motorbromsar', 'nödbromsar'],
     'Då börjar bilen dra snett, och föraren måste hela tiden styra lite åt andra hållet.', '{車|くるま}がいつも{片側|かたがわ}に{寄|よ}っていくことを「dra snett」と{言|い}います。'),
  tf('q4', 'inference', 'Med ABS-bromsar kan man styra samtidigt som man bromsar hårt.', True,
     'Föraren kan då trampa hårt på bromsen och samtidigt styra runt det som står i vägen.', 'ABSがあれば、{強|つよ}くブレーキを{踏|ふ}みながら、{障害物|しょうがいぶつ}をよけることができます。'),
  ch('q5', 'detail', 'Varför ska man motorbromsa i långa nedförsbackar?', ['Så att bromsarna inte blir för varma', 'Så att hjulen låser sig', 'Så att ratten blir lättare', 'Så att fälgen inte går sönder'],
     'Då blir inte bromsarna för varma, och man har dem kvar när man verkligen behöver dem.', 'エンジンブレーキを{使|つか}うと、ブレーキが{熱|あつ}くなりすぎません。')])
conv = ('Ni pratar om att köra säkert och om farliga situationer i trafiken.',
 ['Har du någon gång behövt nödbromsa? Vad hände?', 'Har du sett en älg eller ett annat djur nära vägen?',
  'Vad gör du om bilen börjar dra snett?', 'Vilka saker i en modern bil tycker du gör den säkrare?'])
fo(124, 'att-styra-och-bromsa-sakert', 'Att styra och bromsa säkert', '{安全|あんぜん}なハンドル{操作|そうさ}とブレーキ',
   'Lär dig förklara hur man styr en bil, vad som händer när hjulen låser sig och hur man bromsar säkert i olika situationer.',
   '{車|くるま}をどう{操縦|そうじゅう}するか、{車輪|しゃりん}がロックすると{何|なに}が{起|お}きるか、いろいろな{場面|ばめん}で{安全|あんぜん}にブレーキをかける{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'fordon', 'trafik'])

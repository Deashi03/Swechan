import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.odödlighet.1', explanation={'sv': 'I en gammal kinesisk religion sökte man odödlighet genom meditation, särskild andning, träning och mediciner. Enligt legenderna finns det personer som aldrig dör och som bor uppe i bergen.',
    'ja': '{中国|ちゅうごく}の{古|ふる}い{宗教|しゅうきょう}である{道教|どうきょう}では、{瞑想|めいそう}や{呼吸法|こきゅうほう}、{修行|しゅぎょう}、{薬|くすり}によって{不老不死|ふろうふし}を{求|もと}めました。{伝説|でんせつ}では、{山|やま}の{上|うえ}に{住|す}む、{決|けっ}して{死|し}なない{仙人|せんにん}がいるとされています。'})
fix('s.materia.1', examples=[
    {'sv': 'Allt omkring oss består av materia.', 'ja': 'わたしたちのまわりのすべてのものは{物質|ぶっしつ}でできています。'},
    {'sv': 'Sten och vatten är materia.', 'ja': '{石|いし}や{水|みず}は{物質|ぶっしつ}です。'}])
reading = ('Är människan mer än sin kropp?', [
 'En av filosofins äldsta frågor handlar om själ och kropp. Kroppen består av materia, precis som stenar och vatten. Den har kroppsliga behov som mat och sömn. Men människan har också tankar, känslor och minnen. Är de bara något som hjärnan gör, eller finns det något mer?',
 'Filosofen Descartes från Frankrike skrev på 1600-talet att människan består av två delar. Kroppen tar plats och kan mätas. Själen är immateriell: den tar ingen plats och kan inte vägas. Enligt Descartes är det själen som tänker. Andra filosofer har sagt att allt är materia och att tankarna bara är något som händer i hjärnan.',
 'Ett problem är att vår inre värld inte går att se utifrån. En läkare kan se hjärnan på en bild, men inte vad du tänker eller drömmer. Forskare studerar perception, alltså hur hjärnan tar emot och tolkar ljus, ljud och andra intryck. Försök visar att två personer kan uppfatta samma sak på olika sätt.',
 'Forskare talar också om medvetenhet. En människa märker världen omkring sig, men hon vet också att det är hon själv som märker den. Denna självmedvetenhet finns redan hos små barn. Vissa djur visar den också, till exempel när de känner igen sig själva i en spegel.',
 'Frågan om själ och kropp hänger ihop med frågan om döden. Många religioner lär att själen lever vidare när kroppen dör. I Kina sökte kejsare efter mediciner som skulle ge odödlighet. I dag talar läkare om psykisk och kroppslig hälsa, och de vet att de två påverkar varandra: stress kan till exempel ge ont i magen.',
 ], [
  ch('q1', 'detail', 'Vad menade Descartes med att själen är immateriell?', ['Den tar ingen plats och kan inte vägas', 'Den består av materia', 'Den finns i magen', 'Den dör med kroppen'],
     'Själen är immateriell: den tar ingen plats och kan inte vägas.', '{魂|たましい}は{場所|ばしょ}をとらず、{重|おも}さをはかることもできないという{意味|いみ}です。', correct=1),
  ch('q2', 'usage', 'Vad studerar forskare som arbetar med perception?', ['Hur hjärnan tar emot och tolkar intryck', 'Hur länge människor lever', 'Hur mycket kroppen väger', 'Hur kejsare levde i Kina'],
     'Forskare studerar perception, alltså hur hjärnan tar emot och tolkar ljus, ljud och andra intryck.', '{脳|のう}が{光|ひかり}や{音|おと}などの{刺激|しげき}をどう{受|う}け{取|と}り、{解釈|かいしゃく}するかを{研究|けんきゅう}します。', correct=3),
  tf('q3', 'detail', 'En läkare kan se vad en människa drömmer på en bild av hjärnan.', False,
     'En läkare kan se hjärnan på en bild, men inte vad du tänker eller drömmer.', '{医者|いしゃ}は{脳|のう}の{画像|がぞう}を{見|み}られますが、{考|かんが}えや{夢|ゆめ}は{見|み}えません。'),
  tf('q4', 'inference', 'Ett djur som känner igen sig själv i en spegel visar självmedvetenhet.', True,
     'Vissa djur visar den också, till exempel när de känner igen sig själva i en spegel.', '{鏡|かがみ}の{中|なか}の{自分|じぶん}がわかる{動物|どうぶつ}は、{自己意識|じこいしき}を{示|しめ}しています。'),
  ch('q5', 'inference', 'Vad visar texten om stress och ont i magen?', ['Att det psykiska och det kroppsliga påverkar varandra', 'Att själen lever vidare', 'Att magen tänker', 'Att stress ger odödlighet'],
     'I dag talar läkare om psykisk och kroppslig hälsa, och de vet att de två påverkar varandra: stress kan till exempel ge ont i magen.', '{心|こころ}と{体|からだ}の{健康|けんこう}がおたがいに{影響|えいきょう}し{合|あ}うことを{示|しめ}しています。', correct=0),
 ])
conv = ('Ni diskuterar frågan om människan bara är sin kropp eller något mer.',
 ['Tror du att människan har en själ? Varför eller varför inte?', 'Hur skulle du förklara din inre värld för någon annan?', 'Vad tror du händer efter döden i olika religioner du känner till?', 'Hur hänger psykisk och kroppslig hälsa ihop i ditt liv?'])
fd(176, 'sjal-och-kropp', 'Själ och kropp', '{魂|たましい}と{体|からだ}',
   'Lär dig att diskutera en av filosofins äldsta frågor: om människan bara är sin kropp eller om hon också har en själ. Du kan förklara hur filosofer och forskare har tänkt om tankar, sinnen och medvetande, och hur det psykiska och det kroppsliga hänger ihop.',
   '{人間|にんげん}は{体|からだ}だけの{存在|そんざい}か、それとも{魂|たましい}ももっているのかという、{哲学|てつがく}でもっとも{古|ふる}い{問|と}いの{一|ひと}つについて{話|はな}し{合|あ}えるようになります。{哲学者|てつがくしゃ}や{研究者|けんきゅうしゃ}が{考|かんが}え、{感覚|かんかく}、{意識|いしき}をどうとらえてきたか、そして{心|こころ}と{体|からだ}がどうつながっているかを{説明|せつめい}できます。',
   'C1', reading, conv, tags=['filosofi', 'religion', 'medvetande'])

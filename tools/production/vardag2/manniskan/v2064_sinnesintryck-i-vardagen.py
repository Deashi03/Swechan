import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.iaktta.1', usageNote={'sv': 'Att märka något kan gå mycket snabbt. Iaktta är att titta länge och noga på något.',
    'ja': '「märka（{気|き}づく）」は{一瞬|いっしゅん}のこともあります。「iaktta」は、{何|なに}かを{長|なが}い{間|あいだ}じっくり{見|み}ることです。'},
    synonyms=[{'senseId': 's.uppmärksam.1', 'relation': 'near'}])
fix('s.ljudkänslig.1', explanation={'sv': 'Den som är ljudkänslig störs mycket av ljud, till exempel prat eller musik. Det kan bli svårt att tänka eller att vara i stora grupper. Vissa är ljudkänsliga efter en skada i huvudet eller när de är trötta. På svenska arbetsplatser kan man ofta få hörselskydd eller ett tyst rum.',
    'ja': '「ljudkänslig」の{人|ひと}は、{話|はな}し{声|ごえ}や{音楽|おんがく}などにとても{邪魔|じゃま}されます。{集中|しゅうちゅう}したり{大|おお}きなグループの{中|なか}にいたりするのが{難|むずか}しくなることがあります。{頭|あたま}のけがのあとや{疲|つか}れているときに{音|おと}に{敏感|びんかん}になる{人|ひと}もいます。スウェーデンの{職場|しょくば}では、イヤーマフや{静|しず}かな{部屋|へや}を{使|つか}えることがよくあります。'})
fix('s.sjätte-sinnet.1', explanation={'sv': 'Människan har fem sinnen: syn, hörsel, känsel, smak och lukt. Det sjätte sinnet är ett sätt att säga att någon verkar veta saker utan att använda de fem sinnena, till exempel att en mamma alltid vet när barnet hittar på. Man menar oftast att personen märker mycket, inte att det är något konstigt.',
    'ja': '{人間|にんげん}には{視覚|しかく}・{聴覚|ちょうかく}・{触覚|しょっかく}・{味覚|みかく}・{嗅覚|きゅうかく}の{五感|ごかん}があります。「sjätte sinnet」は、{五感|ごかん}を{使|つか}わずに{物事|ものごと}がわかるように{見|み}えることを{表|あらわ}す{言|い}い{方|かた}で、{例|たと}えば{母親|ははおや}がいつも{子|こ}どものうそを{見抜|みぬ}くようなときに{使|つか}います。たいていは{魔法|まほう}のようなものではなく、その{人|ひと}がよく{気|き}がつくという{意味|いみ}です。'})

reading = ('En dag full av intryck', [
 'Yuki bor i ett gammalt hus i Uppsala. På morgonen knarrar golvet när hon går till köket. Hon tittar ut genom fönstret och blir bländad av solen. Hon är lite ljuskänslig, så hon tar på sig solglasögon innan hon går ut.',
 'På bussen sitter hon och iakttar människorna. En man pratar högt i telefonen, och ett barn gråter. Yuki är ljudkänslig. Hon tar fram sina hörlurar.',
 'Efter jobbet går hon till ett stort köpcentrum. Där är det musik, ljus och många människor överallt. Ett litet barn håller för öronen och vill gå hem. Barnet är överstimulerat, och Yuki förstår precis hur det känns.',
 'På vägen hem går hon förbi några stora soptunnor. Det luktar illa, och hon håller för näsan. Hemma är det tyst och lugnt.',
 'På kvällen ringer hennes syster Saki från Japan. Yuki har känt på sig hela dagen att Saki skulle ringa. – Har du sjätte sinnet? skrattar Saki. – Nej, säger Yuki. Du ringer ju alltid på söndagar.',
 ], [
  ch('q1', 'detail', 'Varför tar Yuki på sig solglasögon?', ['Hon är lite ljuskänslig.', 'Det regnar.', 'Hon har ont i huvudet.', 'Hon vill se snygg ut.'],
     'Hon är lite ljuskänslig, så hon tar på sig solglasögon innan hon går ut.', 'ユキは{少|すこ}し{光|ひかり}に{敏感|びんかん}なので、{出|で}かける{前|まえ}にサングラスをかけます。'),
  tf('q2', 'detail', 'På bussen tar Yuki fram sina hörlurar.', True,
     'Hon tar fram sina hörlurar.', 'バスの{中|なか}で、ユキはヘッドホンを{取|と}り{出|だ}します。'),
  ch('q3', 'usage', 'Vad betyder det att barnet är ”överstimulerat”?', ['Det har fått för många intryck på en gång.', 'Det är mycket hungrigt.', 'Det har sovit för länge.', 'Det har tappat bort sin mamma.'],
     'Där är det musik, ljus och många människor överallt.', '{音楽|おんがく}や{光|ひかり}や{人|ひと}が{多|おお}すぎて、その{子|こ}は{刺激|しげき}を{受|う}けすぎたのです。'),
  ch('q4', 'detail', 'Vad gör Yuki när hon går förbi soptunnorna?', ['Hon håller för näsan.', 'Hon håller för öronen.', 'Hon stannar och tittar.', 'Hon ringer sin syster.'],
     'Det luktar illa, och hon håller för näsan.', 'ひどいにおいがするので、ユキは{鼻|はな}をつまみます。'),
  tf('q5', 'inference', 'Yuki visste att Saki skulle ringa för att det är söndag.', True,
     'Du ringer ju alltid på söndagar.', 'サキはいつも{日曜日|にちようび}に{電話|でんわ}するので、ユキにはわかっていたのです。'),
 ])
conv = ('Ni pratar om ljud, ljus och lukter i vardagen.',
 ['Vilka ljud stör dig mest?', 'Blir du lätt överstimulerad? Var i så fall?', 'Har du någon gång känt på dig att något skulle hända?', 'Vad tycker du om att sitta och iaktta människor?'])
v2(64, 'sinnesintryck-i-vardagen', 'Sinnesintryck i vardagen', '{日常|にちじょう}の{感覚|かんかく}{刺激|しげき}',
   'Lär dig beskriva hur ljud, ljus och lukter påverkar dig och säga när du har fått för många intryck.',
   '{音|おと}や{光|ひかり}やにおいが{自分|じぶん}にどう{影響|えいきょう}するかを{説明|せつめい}し、{刺激|しげき}を{受|う}けすぎたときにそう{言|い}えるようになります。',
   'B2', reading, conv, tags=['vardag', 'sinnen', 'kropp'])

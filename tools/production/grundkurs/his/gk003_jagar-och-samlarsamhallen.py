import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.jägare.1', defSv='En person som dödar vilda djur för att få mat och annat som människor behöver.',
    defJa='{食|た}べ{物|もの}や、{人|ひと}が{必要|ひつよう}とするほかのものを{得|え}るために、{野生|やせい}の{動物|どうぶつ}をしとめる{人|ひと}。')
fix('s.bytesdjur.1', explanation={
    'sv': 'Ett bytesdjur är ett djur som blir jagat och ätet av människor eller av andra djur. För jägare och samlare var stora bytesdjur viktiga, eftersom de gav mycket kött. Ordet används också om djur i naturen: musen är ett bytesdjur för katten.',
    'ja': '「bytesdjur」は、{人|ひと}やほかの{動物|どうぶつ}に{狩|か}られて{食|た}べられる{動物|どうぶつ}、つまり「{獲物|えもの}」のことです。{狩猟採集民|しゅりょうさいしゅうみん}にとって、{大|おお}きな{獲物|えもの}は{肉|にく}をたくさんくれるので{大切|たいせつ}でした。{自然|しぜん}の{中|なか}の{動物|どうぶつ}についても{使|つか}います：musen är ett bytesdjur för katten（ネズミは{猫|ねこ}の{獲物|えもの}だ）。'})
fix('s.spjut.1', defSv='En lång pinne med en sten eller en bit metall längst fram som kan skära. Man kastar den eller sticker med den.',
    defJa='{先|さき}に、{物|もの}を{切|き}ることができる{石|いし}や{金属|きんぞく}がついた{長|なが}い{棒|ぼう}。{投|な}げたり、{突|つ}いたりする。')
fix('s.nomad.1', explanation={
    'sv': 'En nomad har inget fast hem. Nomader flyttar med sin grupp när det blir kallare eller varmare, eller när de måste hitta ny mat åt sig själva eller sina djur. De flesta människor var nomader innan man började odla mat. Det finns fortfarande nomader i vissa delar av världen.',
    'ja': '「nomad」は{決|き}まった{家|いえ}を{持|も}たない{人|ひと}です。{寒|さむ}くなったり{暖|あたた}かくなったりするときや、{自分|じぶん}たちや{動物|どうぶつ}のための{新|あたら}しい{食|た}べ{物|もの}を{見|み}つけなければならないときに、グループで{移動|いどう}します。{人|ひと}が{食|た}べ{物|もの}を{育|そだ}て{始|はじ}める{前|まえ}は、ほとんどの{人|ひと}がこのように{暮|く}らしていました。{今|いま}でも{世界|せかい}の{一部|いちぶ}の{地域|ちいき}にはノマドがいます。'})

reading = ('Livet som jägare och samlare', [
 'Under största delen av människans historia levde alla som jägare och samlare. De odlade ingen mat och hade inga djur hemma. I stället hämtade de allt de behövde i naturen.',
 'En jägare dödar vilda djur för att få mat. Människorna jagade ofta tillsammans i grupper, eftersom stora djur var svåra att fånga. De använde spjut, som de kastade eller stack med. Före en jakt letade jägarna efter spår. Spåren i snön eller i marken visade vart djuren hade gått.',
 'Ett bytesdjur är ett djur som blir jagat. I kalla delar av Europa var stora djur viktiga bytesdjur. En bra jakt gav kött för många dagar, och av djuret kunde man också göra kläder.',
 'Samlarna letade efter bär, rötter och svamp. De måste veta vilka växter man kunde äta och vilka som var farliga. Vid sjöar och floder kunde man också fiska. Att samla mat var lika viktigt som att jaga, eftersom man inte alltid hittade några djur.',
 'De flesta grupper var nomader. De flyttade när det blev kallare eller varmare, och de följde djuren. Ibland bodde de i en grotta, men oftare i enkla tält. Elden var viktig: den gav värme och ljus, skyddade mot vilda djur och gjorde det möjligt att laga mat.'],
 [ch('q1', 'detail', 'Hur fick jägare och samlare sin mat?', ['De hämtade den i naturen', 'De köpte den av andra grupper', 'De odlade den', 'De hade djur hemma'],
     'I stället hämtade de allt de behövde i naturen.', '{必要|ひつよう}なものはすべて{自然|しぜん}の{中|なか}から{手|て}に{入|い}れていました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Stora djur var viktiga … för jägarna.”', ['bytesdjur', 'spår', 'spjut', 'nomad'],
     'I kalla delar av Europa var stora djur viktiga bytesdjur.', '{狩|か}られる{動物|どうぶつ}は「bytesdjur（{獲物|えもの}）」です。{大|おお}きな{動物|どうぶつ}は{大切|たいせつ}な{獲物|えもの}でした。'),
  tf('q3', 'detail', 'Samlarna kunde äta alla växter som de hittade.', False,
     'De måste veta vilka växter man kunde äta och vilka som var farliga.', '{食|た}べられる{植物|しょくぶつ}と{危険|きけん}な{植物|しょくぶつ}を{見分|みわ}ける{必要|ひつよう}がありました。'),
  ch('q4', 'inference', 'Varför letade jägarna efter spår före en jakt?', ['För att veta vart djuren hade gått', 'För att hitta bär och svamp', 'För att hitta en grotta att bo i', 'För att göra eld'],
     'Spåren i snön eller i marken visade vart djuren hade gått.', '{雪|ゆき}や{地面|じめん}の{跡|あと}を{見|み}れば、{動物|どうぶつ}がどこへ{行|い}ったかがわかったからです。'),
  tf('q5', 'inference', 'Nomaderna bodde hela året på samma plats.', False,
     'De flyttade när det blev kallare eller varmare, och de följde djuren.', '{寒|さむ}くなったり{暖|あたた}かくなったりすると{移動|いどう}し、{動物|どうぶつ}を{追|お}いかけていました。')])
conv = ('Ni pratar om hur människor levde som jägare och samlare.',
 ['Skulle du klara att leva som jägare och samlare? Varför eller varför inte?', 'Vilka bär och växter i naturen kan man äta i ditt land?',
  'Varför var elden så viktig för människor förr, tror du?', 'Finns det nomader i dag? Vad vet du om hur de lever?'])
gk(3, 'jagar-och-samlarsamhallen', 'Jägar- och samlarsamhällen', '{狩猟採集|しゅりょうさいしゅう}{社会|しゃかい}',
   'Lär dig hur människor levde innan de började odla: hur de jagade och samlade mat i naturen, hur de flyttade och vad de behövde för att överleva.',
   '{人々|ひとびと}が{農業|のうぎょう}を{始|はじ}める{前|まえ}にどのように{暮|く}らしていたか、つまり{自然|しぜん}の{中|なか}でどう{狩|か}りをして{食|た}べ{物|もの}を{集|あつ}め、どう{移動|いどう}し、{生|い}き{延|の}びるために{何|なに}が{必要|ひつよう}だったかを{学|まな}びます。',
   'B1', reading, conv, tags=['historia', 'förhistoria'],
   factSources=[('Människor har levt som jägare och samlare under största delen av sin historia.', 'Nationalencyklopedin, ”jordbruk”', 'aldrig'),
                ('Under den senaste istiden jagade människor i Europa bland annat ren.', 'Statens historiska museer (historiska.se), ”Stenåldern”', 'aldrig')])

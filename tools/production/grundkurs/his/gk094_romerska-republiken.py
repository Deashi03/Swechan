import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ära.1', explanation={
    'sv': 'Ära är det fina rykte som man får när man har gjort något stort, till exempel i krig. Förr var äran mycket viktig för krigare och adelsmän, och den som förlorade sin ära skämdes. Man säger också till exempel det är en ära att få träffa dig, när man vill vara artig.',
    'ja': '「ära」は、{戦争|せんそう}などで{大|おお}きなことをしたときに{得|え}られるよい{評判|ひょうばん}です。{昔|むかし}は{戦士|せんし}や{貴族|きぞく}にとって{名誉|めいよ}はとても{大切|たいせつ}で、{名誉|めいよ}を{失|うしな}った{人|ひと}は{恥|は}じました。「det är en ära att få träffa dig（お{会|あ}いできて{光栄|こうえい}です）」のように、ていねいな{表現|ひょうげん}にも{使|つか}います。'})
fix('s.uppror.1', examples=[
    {'sv': 'Bönderna gjorde uppror mot kungen.', 'ja': '{農民|のうみん}たちは{王|おう}に{対|たい}して{反乱|はんらん}を{起|お}こしました。'},
    {'sv': 'Upproret slogs ner av kungens soldater.', 'ja': 'その{反乱|はんらん}は{王|おう}の{兵士|へいし}たちによって{鎮圧|ちんあつ}されました。'}])
fix('s.konsul.1', examples=[
    {'sv': 'Varje år valde romarna två nya konsuler.', 'ja': 'ローマ{人|じん}は{毎年|まいとし}、{新|あたら}しい{執政官|しっせいかん}を{二人|ふたり}{選|えら}びました。'},
    {'sv': 'Konsulerna styrde också soldaterna i krig.', 'ja': '{執政官|しっせいかん}は{戦争|せんそう}で{兵士|へいし}たちも{指揮|しき}しました。'}],
    explanation={'sv': 'I den romerska republiken fanns det alltid två konsuler samtidigt. De styrde staten och soldaterna, men bara i ett år. Eftersom de var två kunde den ena stoppa den andra. I dag betyder konsul också en person som hjälper ett lands medborgare i ett annat land.',
                 'ja': 'ローマの{共和政|きょうわせい}では、{執政官|しっせいかん}はいつも{二人|ふたり}いました。{国|くに}と{兵士|へいし}たちを{率|ひき}いましたが、{任期|にんき}は{一年|いちねん}だけでした。{二人|ふたり}いたので、{一方|いっぽう}がもう{一方|いっぽう}を{止|と}めることができました。{今|いま}では「konsul」は、{外国|がいこく}で{自国|じこく}の{国民|こくみん}を{助|たす}ける「{領事|りょうじ}」という{意味|いみ}でも{使|つか}います。'})

reading = ('Romerska republiken', [
 'Rom var först en liten stad i Italien som styrdes av kungar. Enligt romarna själva jagade de bort sin siste kung omkring år 509 före Kristus. Sedan blev Rom en republik, alltså en stat utan kung, där ledarna väljs.',
 'Varje år valde man två konsuler som styrde staten tillsammans. Den ena konsuln kunde stoppa den andra, så att ingen av dem fick för mycket makt. Senaten var ett råd av män från rika och viktiga familjer. Där talade man om krig, pengar och lagar.',
 'Romerska soldater var kända för sin disciplin. I strid stod de nära varandra och höll sina stora sköldar framför sig. För en romare var ära mycket viktigt: den som var tapper i krig fick respekt, och kanske senare ett högt ämbete.',
 'Republiken tog makten över hela Italien och sedan över länder runt hela Medelhavet. Många människor som romarna vann över i krig blev slavar. De var ofria och måste arbeta på stora gårdar eller i städerna.',
 'Ibland gjorde slavarna uppror. Det mest kända upproret började år 73 före Kristus. Då lämnade tusentals slavar sina ägare och slogs mot Rom. Efter två år förlorade de mot de romerska soldaterna.'],
 [tf('q1', 'detail', 'Rom hade alltid varit en republik.', False,
     'Rom var först en liten stad i Italien som styrdes av kungar.', 'ローマは{最初|さいしょ}、{王|おう}が{治|おさ}めるイタリアの{小|ちい}さな{町|まち}でした。'),
  ch('q2', 'inference', 'Varför valde man två konsuler i stället för en?', ['Så att ingen av dem fick för mycket makt', 'Så att de kunde vara i två städer', 'För att det fanns två senater', 'För att en konsul var för ung'],
     'Den ena konsuln kunde stoppa den andra, så att ingen av dem fick för mycket makt.', '{一人|ひとり}の{執政官|しっせいかん}がもう{一人|ひとり}を{止|と}められるので、どちらも{権力|けんりょく}を{持|も}ちすぎないようになっていました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Soldaten höll sin … framför kroppen.”', ['sköld', 'ära', 'senat', 'republik'],
     'I strid stod de nära varandra och höll sina stora sköldar framför sig.', '{戦|たたか}いで{体|からだ}の{前|まえ}に{持|も}って{身|み}を{守|まも}るものは「sköld（{盾|たて}）」です。'),
  ch('q4', 'detail', 'Vad hände med många människor som romarna vann över i krig?', ['De blev slavar', 'De blev konsuler', 'De fick sitta i senaten', 'De fick åka hem'],
     'Många människor som romarna vann över i krig blev slavar.', 'ローマ{人|じん}が{戦争|せんそう}で{打|う}ち{負|ま}かした{人々|ひとびと}の{多|おお}くは{奴隷|どれい}になりました。'),
  tf('q5', 'inference', 'Slavarna som gjorde uppror år 73 före Kristus vann till slut över Rom.', False,
     'Efter två år förlorade de mot de romerska soldaterna.', '2{年後|ねんご}、{彼|かれ}らはローマの{兵士|へいし}たちに{敗|やぶ}れました。')])
conv = ('Ni pratar om den romerska republiken och om hur makt kan delas.',
 ['Är det en bra idé att ha två ledare samtidigt? Varför eller varför inte?', 'Vilka länder är republiker i dag, och vilka har en kung eller kejsare?',
  'Varför tror du att ära var så viktigt för romarna?', 'Vad vet du om Spartacus eller om andra uppror i historien?'])
gk(94, 'romerska-republiken', 'Romerska republiken', 'ローマの{共和政|きょうわせい}',
   'Lär dig hur Rom blev en republik, hur makten delades mellan konsuler och senat, och vilken plats soldater och slavar hade i samhället.',
   'ローマがどのように{共和政|きょうわせい}になったか、{権力|けんりょく}が{執政官|しっせいかん}と{元老院|げんろういん}の{間|あいだ}でどう{分|わ}けられていたか、そして{兵士|へいし}と{奴隷|どれい}が{社会|しゃかい}でどんな{立場|たちば}にあったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'rom'],
   factSources=[('Enligt romersk tradition fördrevs den siste kungen omkring 509 f.Kr., och Rom blev en republik med två årligen valda konsuler.', 'Nationalencyklopedin, ”Romerska riket”', 'aldrig'),
                ('Spartacus slavuppror varade 73–71 f.Kr. och slogs ner av romerska trupper.', 'Nationalencyklopedin, ”Spartacus”', 'aldrig')])

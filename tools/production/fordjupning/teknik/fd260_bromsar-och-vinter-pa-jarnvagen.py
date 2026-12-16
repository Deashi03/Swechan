import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.växelvärme.1', defSv='Värme från el i en växel, som gör att snö och is inte fastnar mellan delarna.',
 defJa='ポイントに{付|つ}いている{電気|でんき}の{暖房|だんぼう}で、{部品|ぶひん}の{間|あいだ}に{雪|ゆき}や{氷|こおり}が{詰|つ}まらないようにするもの。')
fix('s.bromsprov.1', examples=[
 {'sv': 'Innan tåget kör ut på morgonen gör föraren ett bromsprov.', 'ja': '{朝|あさ}、{列車|れっしゃ}が{出発|しゅっぱつ}する{前|まえ}に、{運転士|うんてんし}はブレーキ{試験|しけん}をします。'},
 {'sv': 'Bromsprovet visade att en broms i vagn tre inte släppte.', 'ja': 'ブレーキ{試験|しけん}で、3{号車|ごうしゃ}のブレーキが{緩|ゆる}まないことがわかりました。'}],
 explanation={'sv': 'Vid ett bromsprov bromsar man och lossar bromsarna igen, medan någon kontrollerar att bromsarna verkligen trycks mot hjulen i alla vagnar. Ett tåg får inte köra ut förrän bromsprovet är klart. Man gör också ett bromsprov när man har kopplat ihop eller kopplat isär vagnar.',
 'ja': 'ブレーキ{試験|しけん}では、ブレーキをかけてまた{緩|ゆる}め、すべての{車両|しゃりょう}でブレーキが{本当|ほんとう}に{車輪|しゃりん}に{押|お}し{付|つ}けられているかを{確|たし}かめます。ブレーキ{試験|しけん}が{終|お}わるまで、{列車|れっしゃ}は{出発|しゅっぱつ}できません。{車両|しゃりょう}を{連結|れんけつ}したり{切|き}り{離|はな}したりしたときにも{行|おこな}います。'})
fix('s.glidskydd.1', examples=[
 {'sv': 'Tack vare glidskyddet låser sig inte hjulen när spåret är halt.', 'ja': '{滑走防止装置|かっそうぼうしそうち}のおかげで、{線路|せんろ}が{滑|すべ}りやすくても{車輪|しゃりん}がロックしません。'},
 {'sv': 'Glidskyddet fungerar ungefär som bromsarna i en modern bil.', 'ja': '{滑走防止装置|かっそうぼうしそうち}は、{最近|さいきん}の{車|くるま}のブレーキとだいたい{同|おな}じように{働|はたら}きます。'}],
 explanation={'sv': 'När spåret är halt kan hjulen sluta rulla och i stället glida, och då blir bromssträckan längre. Glidskyddet märker det och släpper bromsen lite i taget. Skillnaden mot att slira är att glidskydd är ett system som hjälper, medan slira beskriver själva problemet.',
 'ja': '{線路|せんろ}が{滑|すべ}りやすいと、{車輪|しゃりん}が{回|まわ}らずに{滑|すべ}ってしまい、{制動距離|せいどうきょり}が{長|なが}くなります。{滑走防止装置|かっそうぼうしそうち}はそれを{感知|かんち}して、ブレーキを{少|すこ}しずつ{緩|ゆる}めます。「slira（スリップする）」との{違|ちが}いは、「glidskydd」は{助|たす}けてくれる{装置|そうち}で、「slira」は{問題|もんだい}そのものを{表|あらわ}すことです。'})
fix('s.hjulplatta.1', defSv='En platt del på ett tåghjul som uppstår när hjulet glider på spåret i stället för att rulla.',
 explanation={'sv': 'En hjulplatta kommer ofta när man har bromsat hårt på ett halt spår: hjulet slutar rulla och glider, och då slits en platt yta på det. Tåget dunkar sedan för varje varv, och vagnen måste in på verkstaden. Där svarvar man hjulet så att det blir runt igen.',
 'ja': '{車輪|しゃりん}のフラットは、{滑|すべ}りやすい{線路|せんろ}で{強|つよ}くブレーキをかけたあとによくできます。{車輪|しゃりん}が{回|まわ}らずに{滑|すべ}り、{平|たい}らな{面|めん}ができるのです。そのあと{列車|れっしゃ}は{車輪|しゃりん}が1{回転|かいてん}するごとにゴトゴト{音|おと}を{立|た}て、{工場|こうじょう}に{入|はい}らなければなりません。そこで{車輪|しゃりん}を{削|けず}って、また{丸|まる}くします。'})
reading = ('När vädret bestämmer över tågen', [
 'Ett tåg är tungt och har hjul av stål som rullar på spår av stål. Det gör att tåget kan köra långt med lite energi, men också att det behöver lång sträcka för att stanna. Därför är bromsarna en av de viktigaste delarna på ett tåg.',
 'Varje morgon gör föraren ett bromsprov innan tåget kör ut. Föraren bromsar och lossar bromsarna, och man kontrollerar att alla vagnar bromsar som de ska. Under resan bromsar föraren med bromsspaken. Om det uppstår fara finns också en nödbroms, som resenärerna får använda om till exempel någon fastnar i en dörr.',
 'Hösten är svår för järnvägen. Löv faller på spåret och blir en hal massa. Då kan hjulen sluta rulla och i stället glida när föraren bromsar. Moderna tåg har glidskydd, som släpper bromsen lite när ett hjul börjar glida. Om hjulet ändå glider länge kan det bli en hjulplatta, en platt del på hjulet. Tåget dunkar då för varje varv och måste in på verkstaden.',
 'På vintern är det i stället snö och is som ställer till det. Om snö fastnar i en växel kan den frysa fast, och då kan inga tåg köra förbi. Därför har växlarna växelvärme. Men när det snöar mycket och blåser räcker inte alltid värmen.',
 'Genom en växel gäller ofta en hastighetsbegränsning, eftersom tåget byter riktning lite och man kan känna en krängning åt sidan. Om en växel inte går att använda kan ett tåg ibland vända och ta en annan väg, men ofta får resenärerna vänta tills personal har kommit och tagit bort isen.'],
 [ch('q1', 'detail', 'När gör föraren ett bromsprov?', ['Varje morgon innan tåget kör ut', 'Bara när det snöar', 'När någon drar i nödbromsen', 'När tåget har fått en hjulplatta'],
     'Varje morgon gör föraren ett bromsprov innan tåget kör ut.', '{毎朝|まいあさ}、{運転士|うんてんし}は{列車|れっしゃ}が{出発|しゅっぱつ}する{前|まえ}にブレーキ{試験|しけん}をします。'),
  tf('q2', 'detail', 'Resenärerna får använda nödbromsen om någon fastnar i en dörr.', True,
     'Om det uppstår fara finns också en nödbroms, som resenärerna får använda om till exempel någon fastnar i en dörr.', '{危険|きけん}なときのために{非常|ひじょう}ブレーキもあり、たとえばだれかがドアに{挟|はさ}まったときには{乗客|じょうきゃく}が{使|つか}うことができます。'),
  ch('q3', 'usage', 'Vad gör glidskyddet?', ['Släpper bromsen lite när ett hjul börjar glida', 'Värmer växlarna', 'Gör hjulen platta', 'Stoppar tåget vid fara'],
     'Moderna tåg har glidskydd, som släpper bromsen lite när ett hjul börjar glida.', '{最近|さいきん}の{列車|れっしゃ}には{滑走防止装置|かっそうぼうしそうち}があり、{車輪|しゃりん}が{滑|すべ}り{始|はじ}めるとブレーキを{少|すこ}し{緩|ゆる}めます。'),
  ch('q4', 'inference', 'Varför kan tåg bli försenade på hösten?', ['Löven gör spåret halt', 'Växlarna fryser fast', 'Det är för mycket snö', 'Bromsspaken går sönder'],
     'Löv faller på spåret och blir en hal massa.', '{落|お}ち{葉|ば}が{線路|せんろ}に{落|お}ちて、{滑|すべ}りやすいかたまりになります。'),
  tf('q5', 'inference', 'Med växelvärme kan växlarna aldrig frysa fast.', False,
     'Men när det snöar mycket och blåser räcker inte alltid värmen.', 'しかし、{雪|ゆき}がたくさん{降|ふ}って{風|かぜ}が{強|つよ}いときは、ヒーターだけでは{足|た}りないこともあります。')])
conv = ('Ni pratar om tåg, väder och förseningar.',
 ['Har du suttit på ett tåg som blev försenat? Vad var orsaken?', 'Vad tycker du att man borde göra när tåget är mycket försenat?',
  'Har du sett någon dra i en nödbroms? Vad hände?', 'Vilket väder ställer till mest problem för trafiken där du kommer ifrån?'])
fd(260, 'bromsar-och-vinter-pa-jarnvagen', 'Bromsar och vinter på järnvägen', '{鉄道|てつどう}のブレーキと{冬|ふゆ}',
   'Lär dig förklara hur ett tåg bromsar och varför löv, snö och is kan göra tåg försenade.',
   '{列車|れっしゃ}のブレーキのしくみと、{落|お}ち{葉|ば}や{雪|ゆき}、{氷|こおり}で{列車|れっしゃ}が{遅|おく}れる{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'järnväg'])

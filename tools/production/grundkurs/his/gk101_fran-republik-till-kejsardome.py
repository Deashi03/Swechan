import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.plebej.1', explanation={
 'sv': 'Plebejerna var de flesta romare, till exempel bönder och arbetare. Under lång tid försökte de få samma rättigheter som patricierna, och till slut fick de rätt att bli konsuler.',
 'ja': 'プレブスは、{農民|のうみん}や{労働者|ろうどうしゃ}など、ローマ{人|じん}の{大部分|だいぶぶん}でした。{長|なが}い{間|あいだ}パトリキと{同|おな}じ{権利|けんり}を{求|もと}め、ついには{執政官|しっせいかん}になる{権利|けんり}を{得|え}ました。'})
fix('s.senator.1', explanation={
    'sv': 'I Rom var en senator en man från en rik och viktig familj, som ofta satt i senaten hela livet. Senatorerna bar vita kläder med en bred rand i en dyr färg. I dag är en senator en politiker som folket har valt till senaten, till exempel i USA.',
    'ja': 'ローマの{元老院議員|げんろういんぎいん}は{裕福|ゆうふく}で{重要|じゅうよう}な{家|いえ}の{男性|だんせい}で、たいてい{一生|いっしょう}{元老院|げんろういん}に{議席|ぎせき}を{持|も}っていました。{議員|ぎいん}たちは、{高価|こうか}な{色|いろ}の{太|ふと}い{線|せん}が{入|はい}った{白|しろ}い{服|ふく}を{着|き}ていました。{今|いま}では「senator」は、アメリカなどで{上院|じょういん}に{選|えら}ばれた{政治家|せいじか}のことです。'})
fix('s.plebej.2', defSv='En person som man tycker är dum och inte vet mycket. Ordet är elakt.',
    defJa='{愚|おろ}かで{物|もの}を{知|し}らないと{思|おも}われている{人|ひと}。{人|ひと}をけなす{言葉|ことば}。')
fix('s.inbördeskrig.1', explanation={
    'sv': 'I ett inbördeskrig slåss människor från samma land mot varandra, till exempel landets ledare mot en annan grupp. Inbördeskrig kan pågå i många år och göra att många människor måste lämna sina hem.',
    'ja': '{内戦|ないせん}では、{例|たと}えば{国|くに}の{指導者|しどうしゃ}とほかのグループのように、{同|おな}じ{国|くに}の{人々|ひとびと}が{互|たが}いに{戦|たたか}います。{内戦|ないせん}は{何年|なんねん}も{続|つづ}くことがあり、{多|おお}くの{人|ひと}が{家|いえ}を{離|はな}れなければならなくなります。'})
fix('s.mörda.1', defSv='Döda en människa när man har bestämt sig för att göra det.', defJa='わざと{人|ひと}を{殺|ころ}す。{前|まえ}もって{決|き}めて{人|ひと}を{殺|ころ}す。')

reading = ('Från republik till kejsare', [
 'Folket i Rom var delat i två grupper. En patricier kom från en av de gamla, rika familjerna. Plebejerna var alla andra fria människor, till exempel bönder. I början hade patricierna nästan all makt, och de flesta senatorer var patricier.',
 'Efter lång tid fick plebejerna egna ledare, folktribuner. En folktribun hade vetorätt: han kunde ensam stoppa ett beslut från konsulerna eller senaten. Till slut fick plebejer också bli konsuler.',
 'Republiken växte. Länder utanför Italien blev provinser, som styrdes från Rom och betalade skatt. Men rika och starka män började slåss om makten, och Rom fick flera inbördeskrig, alltså krig mellan romare.',
 'En av dem som vann var Julius Caesar. År 44 före Kristus blev han ledare för resten av livet. Många senatorer var rädda att han ville bli kung. De gjorde en sammansvärjning, och samma år mördade de honom i Rom.',
 'Sedan kom nya inbördeskrig. Till slut vann Caesars släkting Octavianus. År 27 före Kristus fick han namnet Augustus, och han räknas som Roms första kejsare. Senaten fanns kvar, men nu var det kejsaren som hade den verkliga makten.'],
 [ch('q1', 'detail', 'Vad kunde en folktribun göra med sin vetorätt?', ['Stoppa ett beslut ensam', 'Välja en ny kejsare', 'Göra en provins till ett eget land', 'Bli konsul för hela livet'],
     'En folktribun hade vetorätt: han kunde ensam stoppa ett beslut från konsulerna eller senaten.', '{護民官|ごみんかん}には{拒否権|きょひけん}があり、{一人|ひとり}で{執政官|しっせいかん}や{元老院|げんろういん}の{決定|けってい}を{止|と}めることができました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Ett krig mellan grupper i samma land kallas …”', ['inbördeskrig', 'sammansvärjning', 'provins', 'vetorätt'],
     'Men rika och starka män började slåss om makten, och Rom fick flera inbördeskrig, alltså krig mellan romare.', '{同|おな}じ{国|くに}の{人々|ひとびと}どうしの{戦争|せんそう}は「inbördeskrig（{内戦|ないせん}）」です。'),
  tf('q3', 'detail', 'I början hade plebejerna nästan all makt i Rom.', False,
     'I början hade patricierna nästan all makt, och de flesta senatorer var patricier.', '{初|はじ}めはパトリキがほとんどの{権力|けんりょく}を{持|も}っていました。'),
  ch('q4', 'inference', 'Varför mördade senatorerna Caesar?', ['De var rädda att han ville bli kung', 'De ville att han skulle bli kejsare', 'Han var plebej', 'Han ville göra Rom till en provins'],
     'Många senatorer var rädda att han ville bli kung.', '{多|おお}くの{元老院議員|げんろういんぎいん}は、カエサルが{王|おう}になろうとしているのではないかと{恐|おそ}れていました。'),
  tf('q5', 'inference', 'När Augustus blev kejsare hade senaten fortfarande den verkliga makten.', False,
     'Senaten fanns kvar, men nu var det kejsaren som hade den verkliga makten.', '{元老院|げんろういん}は{残|のこ}っていましたが、{本当|ほんとう}の{権力|けんりょく}を{持|も}っていたのは{皇帝|こうてい}でした。')])
conv = ('Ni pratar om hur Rom gick från republik till kejsardöme.',
 ['Varför tror du att plebejerna ville ha egna ledare?', 'Finns det länder i dag där någon har vetorätt? Vad tycker du om det?',
  'Varför blir det ofta inbördeskrig när några få personer har mycket makt?', 'Vad är skillnaden mellan en kung och en kejsare, tror du?'])
gk(101, 'fran-republik-till-kejsardome', 'Från republik till kejsardöme', '{共和政|きょうわせい}から{帝政|ていせい}へ',
   'Lär dig hur makten delades mellan olika grupper i den romerska republiken, varför republiken fick inbördeskrig och hur Rom till slut fick en kejsare.',
   'ローマの{共和政|きょうわせい}で{権力|けんりょく}がさまざまなグループの{間|あいだ}でどう{分|わ}けられていたか、なぜ{共和政|きょうわせい}で{内戦|ないせん}が{起|お}きたか、そしてローマがどのようにして{皇帝|こうてい}を{持|も}つようになったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'rom'],
   factSources=[('Plebejerna fick folktribuner med vetorätt och fick senare rätt att bli konsuler.', 'Nationalencyklopedin, ”plebejer”, ”tribun”', 'aldrig'),
                ('Julius Caesar blev diktator på livstid och mördades av en sammansvärjning av senatorer år 44 f.Kr.', 'Nationalencyklopedin, ”Caesar, Gaius Julius”', 'aldrig'),
                ('Octavianus fick namnet Augustus år 27 f.Kr. och räknas som Roms förste kejsare.', 'Nationalencyklopedin, ”Augustus”', 'aldrig')])

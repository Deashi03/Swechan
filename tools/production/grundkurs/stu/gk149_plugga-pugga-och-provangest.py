import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.pugga.1', examples=[
 {'sv': 'Han puggar glosor hela kvällen.', 'ja': '{彼|かれ}は{一晩中|ひとばんじゅう}、{単語|たんご}を{丸暗記|まるあんき}しています。'},
 {'sv': 'Jag puggade fakta hela helgen, men glömde allt direkt efter provet.', 'ja': '{週末|しゅうまつ}ずっと{事実|じじつ}を{丸暗記|まるあんき}しましたが、{試験|しけん}のあとすぐに{全部|ぜんぶ}{忘|わす}れてしまいました。'}],
 explanation={
 'sv': 'Att pugga är ett vardagligt ord för att lära sig något utantill genom att läsa det många gånger. Ofta är det fakta som man ska kunna till ett prov, till exempel glosor eller viktiga år i historien. Ordet säger ibland att man inte förstår det man lär sig, bara kommer ihåg det.',
 'ja': '「pugga」は、{何度|なんど}も{読|よ}んで{暗記|あんき}することを{表|あらわ}すくだけた{言葉|ことば}です。{単語|たんご}や{歴史|れきし}の{大事|だいじ}な{年|とし}など、{試験|しけん}のために{覚|おぼ}える{事実|じじつ}によく{使|つか}います。{理解|りかい}しないでただ{覚|おぼ}えるだけ、という{意味|いみ}を{含|ふく}むこともあります。'})
fix('s.grundlig.1', usageNote={
 'sv': 'Grundlig handlar om att göra något helt, utan att hoppa över något, och noggrannhet är att göra det rätt. Den som dubbelkollar vill vara säker. Att vara grundlig är positivt, men den som bryr sig om för små saker är inte grundlig utan för noggrann.',
 'ja': 'grundlig は、{何|なに}も{飛|と}ばさずに{全部|ぜんぶ}することで、noggrannhet は{正|ただ}しくすることです。dubbelkolla する{人|ひと}は{確|たし}かめたいのです。grundlig はよい{意味|いみ}ですが、{細|こま}かすぎることを{気|き}にする{人|ひと}は grundlig ではなく、{細|こま}かすぎるのです。'})
# förväxlingsorden petig och perfektionist är okända på vägen: de nämns inte i texten utan länkas (K5)
fix('s.grundlig.1', synonyms=[{'senseId': 's.petig.1', 'relation': 'near'}, {'senseId': 's.perfektionist.1', 'relation': 'related'}])
fix('s.utan-och-innan.1', explanation={
 'sv': 'Att kunna något utan och innan betyder att man kan det helt, ända ner till de minsta delarna. Man kan till exempel kunna en sång, en stad eller ett spel utan och innan. Uttrycket används nästan alltid med verben kunna eller känna.',
 'ja': '「kunna 〜 utan och innan」は、{何|なに}かをいちばん{細|こま}かいところまで、{完全|かんぜん}に{知|し}っているという{意味|いみ}です。たとえば{歌|うた}・{町|まち}・ゲームなどを「utan och innan」{知|し}っています。ほとんどいつも{動詞|どうし}「kunna（できる）」か「känna（{知|し}っている）」といっしょに{使|つか}います。'})
fix('s.provångest.1', explanation={
 'sv': 'Provångest är mer än att vara lite nervös. Den som har provångest kan få ont i magen, sova dåligt och plötsligt inte komma ihåg något på provet, fast hen har pluggat. Det kan hjälpa att förbereda sig i god tid, göra övningsprov och vila ordentligt kvällen före. Många skolor har personal som man kan prata med om det.',
 'ja': '「provångest」は、{少|すこ}し{緊張|きんちょう}するよりもっと{強|つよ}い{不安|ふあん}です。{試験不安|しけんふあん}があると、おなかが{痛|いた}くなったり、よく{眠|ねむ}れなかったり、{勉強|べんきょう}したのに{試験|しけん}で{急|きゅう}に{何|なに}も{思|おも}い{出|だ}せなくなったりします。{早|はや}めに{準備|じゅんび}したり、{模擬試験|もぎしけん}を{受|う}けたり、{前|まえ}の{晩|ばん}にしっかり{休|やす}んだりすると{役立|やくだ}つことがあります。{多|おお}くの{学校|がっこう}には、{相談|そうだん}できる{職員|しょくいん}がいます。'})
fix('s.nervositet.1', explanation={
 'sv': 'Nervositet känner man ofta före något viktigt, till exempel ett prov eller ett tal. Man kan få ont i magen eller svettas. Det går oftast över när man har börjat.',
 'ja': '{試験|しけん}やスピーチなど、{大事|だいじ}なことの{前|まえ}によく{感|かん}じます。おなかが{痛|いた}くなったり、{汗|あせ}をかいたりすることがあります。{始|はじ}めてしまえば、たいてい{治|おさ}まります。'})
fix('s.andas-djupt.1', defSv='Dra in mycket luft genom näsan eller munnen.', defJa='{鼻|はな}や{口|くち}からたくさん{空気|くうき}を{吸|す}い{込|こ}む。')
fix('s.utvilad.1', defSv='Som har sovit och vilat tillräckligt och inte känner sig trött.', defJa='{十分|じゅうぶん}{眠|ねむ}って{休|やす}み、{疲|つか}れを{感|かん}じない。',
 explanation={'sv': 'Utvilad säger att man har sovit och vilat tillräckligt. Man känner sig stark och har kraft att göra saker. Motsatsen är trött.',
              'ja': '「utvilad」は、{十分|じゅうぶん}に{眠|ねむ}って{休|やす}んだことを{表|あらわ}します。{元気|げんき}で、{何|なに}かをする{力|ちから}がある{感|かん}じです。{反対|はんたい}は「trött（{疲|つか}れた）」です。'})
reading = ('Kenji och provet', [
 'Kenji har ett stort prov i ekonomi på måndag. Han pluggar med sin studiekamrat Lisa. De skriver egna provfrågor till varandra och svarar på dem utan att titta i boken.',
 'Kenji brukar pugga. Han läser samma sida många gånger, tills han kan den utantill. – Det räcker inte att plugga in fakta, säger Lisa. På provet måste du kunna förklara varför. Kenji håller med. Förra gången kunde han alla ord, men han förstod inte frågorna.',
 'Lisa är grundlig. Hon går igenom hela boken, ett kapitel varje dag, och skriver en kort sammanfattning av varje kapitel. Till slut kan hon de viktigaste delarna utan och innan.',
 'Kenji har också ett annat problem: provångest. Kvällen före ett prov kan han inte sova, och på provet glömmer han allt. Lisa säger att lite nervositet är normalt. Den kan till och med hjälpa en att tänka snabbare. Men när oron blir för stark behöver man hjälp.',
 'Kvällen före provet stänger Kenji boken tidigt och lägger sig. På morgonen är han utvilad. När han får provet känner han hjärtat slå, men han andas djupt några gånger. Sedan läser han den första frågan. Den kan han!'],
 [ch('q1', 'detail', 'Vad gör Kenji och Lisa när de pluggar tillsammans?', ['De skriver provfrågor till varandra', 'De läser högt för varandra', 'De tittar på film', 'De pratar med läraren'],
     'De skriver egna provfrågor till varandra och svarar på dem utan att titta i boken.', '{二人|ふたり}はお{互|たが}いに{試験問題|しけんもんだい}を{作|つく}って、{本|ほん}を{見|み}ないで{答|こた}えます。'),
  tf('q2', 'inference', 'Förra gången förstod Kenji frågorna, men han kunde inte orden.', False,
     'Förra gången kunde han alla ord, men han förstod inte frågorna.', '{前回|ぜんかい}は{単語|たんご}を{全部|ぜんぶ}{知|し}っていましたが、{問題|もんだい}の{意味|いみ}がわかりませんでした。'),
  ch('q3', 'usage', 'Vad betyder det att Lisa kan delarna utan och innan?', ['Hon kan dem mycket bra', 'Hon kan dem bara lite', 'Hon har glömt dem', 'Hon kan dem utantill utan att förstå'],
     'Till slut kan hon de viktigaste delarna utan och innan.', 'リサは{大事|だいじ}な{部分|ぶぶん}を{隅|すみ}から{隅|すみ}まで{完璧|かんぺき}に{知|し}っています。'),
  tf('q4', 'detail', 'Enligt Lisa är lite nervositet normalt.', True,
     'Lisa säger att lite nervositet är normalt.', 'リサは、{少|すこ}し{緊張|きんちょう}するのはふつうだと{言|い}います。'),
  ch('q5', 'usage', 'Vad gör Kenji när han känner hjärtat slå?', ['Han andas djupt några gånger', 'Han går hem', 'Han frågar Lisa', 'Han läser boken igen'],
     'När han får provet känner han hjärtat slå, men han andas djupt några gånger.', '{心臓|しんぞう}がどきどきしますが、{何度|なんど}か{深呼吸|しんこきゅう}します。')])
conv = ('Ni pratar om hur ni pluggar och hur ni känner er före ett prov.',
 ['Pluggar du hellre ensam eller med en studiekamrat? Varför?', 'Vad har du puggat utan att förstå?',
  'Vad gör du när du känner nervositet före ett prov?', 'Vad kan du utan och innan?'])
gk(149, 'plugga-pugga-och-provangest', 'Plugga, pugga och provångest', '{勉強|べんきょう}、{丸暗記|まるあんき}、{試験不安|しけんふあん}',
   'Lär dig skilja mellan att lära sig utantill och att förstå, och prata om oro före ett prov och vad som kan hjälpa.',
   '{丸暗記|まるあんき}と{理解|りかい}することの{違|ちが}いを{学|まな}び、{試験|しけん}の{前|まえ}の{不安|ふあん}と、それに{役立|やくだ}つことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['utbildning', 'studieteknik', 'prov'])

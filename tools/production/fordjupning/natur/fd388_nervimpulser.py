import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.axon.1', examples=[
 {'sv': 'Ett axon kan vara en meter långt, till exempel från ryggen ner till foten.', 'ja': '{軸索|じくさく}は、たとえば{背中|せなか}から{足|あし}まで、1メートルもの{長|なが}さになることがあります。'},
 {'sv': 'I slutet av axonet finns små blåsor med signalsubstans.', 'ja': '{軸索|じくさく}の{先|さき}には、{神経伝達物質|しんけいでんたつぶっしつ}の{入|はい}った{小|ちい}さな{袋|ふくろ}があります。'}],
 explanation={'sv': 'Axonet är nervcellens långa ”kabel”. Det leder nervimpulsen bort från cellen och fram till nästa nervcell eller till en muskel. Många axon har ett skydd av fett runt sig, och då går signalen mycket snabbare. Tusentals axon kan ligga tätt bredvid varandra, som trådarna i en tjock kabel.',
  'ja': '「axon」は、{神経細胞|しんけいさいぼう}の{長|なが}い「ケーブル」です。{細胞|さいぼう}から{神経|しんけい}インパルスを{運|はこ}び{出|だ}し、{次|つぎ}の{神経細胞|しんけいさいぼう}や{筋肉|きんにく}に{伝|つた}えます。{多|おお}くの{軸索|じくさく}は{脂肪|しぼう}でできた{膜|まく}に{包|つつ}まれていて、そのため{信号|しんごう}がずっと{速|はや}く{伝|つた}わります。{何千|なんぜん}もの{軸索|じくさく}が、{太|ふと}いケーブルの{線|せん}のようにぎっしり{並|なら}んでいることもあります。'})
reading = ('Kroppens snabba budbärare', [
 'Kroppen har ett eget system för att skicka meddelanden: nervsystemet. Det delas in i två delar. Centrala nervsystemet består av hjärnan och ryggmärgen, som går ner inne i ryggraden. Perifera nervsystemet är alla nerver som går ut från ryggmärgen och hjärnan till armar, ben, hud och organ.',
 'Nervsystemet är byggt av nervceller. En nervcell tar emot signaler från andra celler genom sina dendriter, korta delar med många grenar, som ser ut som ett litet träd. Signalen skickas sedan vidare genom axonet, nervcellens långa ”kabel”. Ett axon kan vara mer än en meter långt.',
 'Signalen som går längs en nervcell kallas nervimpuls. Det är en liten elektrisk signal, och de snabbaste nervimpulserna går mer än hundra meter i sekunden. En nerv består av tusentals axon som ligger tätt bredvid varandra.',
 'Där en nervcell möter nästa cell finns en synaps. Cellerna rör inte vid varandra, utan mellan dem finns en mycket smal springa. När nervimpulsen kommer fram till slutet av axonet, släpper cellen ut en signalsubstans. Det kemiska ämnet går över springan och ger signalen till nästa cell. När vi lär oss något nytt, bildas nya synapser i hjärnan.',
 'Ibland måste kroppen reagera snabbare än hjärnan hinner tänka. Om man råkar ta i en het platta på spisen, drar man bort handen innan man känner smärtan. Det är en reflex. Signalen går då bara till ryggmärgen och direkt tillbaka till musklerna, utan att gå via hjärnan först.'],
 [ch('q1', 'detail', 'Vad hör till centrala nervsystemet?', ['Hjärnan och ryggmärgen', 'Nerverna i armar och ben', 'Alla nervceller i huden', 'Musklerna'],
     'Centrala nervsystemet består av hjärnan och ryggmärgen, som går ner inne i ryggraden.', '{中枢神経系|ちゅうすうしんけいけい}は{脳|のう}と{脊髄|せきずい}からできています。'),
  ch('q2', 'usage', 'Vad gör dendriterna?', ['De tar emot signaler från andra celler', 'De skickar signalen vidare till nästa cell', 'De släpper ut signalsubstans', 'De skyddar ryggmärgen'],
     'En nervcell tar emot signaler från andra celler genom sina dendriter, korta delar med många grenar, som ser ut som ett litet träd.', '{神経細胞|しんけいさいぼう}は、{樹状突起|じゅじょうとっき}でほかの{細胞|さいぼう}からの{信号|しんごう}を{受|う}け{取|と}ります。'),
  tf('q3', 'detail', 'I en synaps rör två nervceller vid varandra.', False,
     'Cellerna rör inte vid varandra, utan mellan dem finns en mycket smal springa.', 'シナプスでは{細胞|さいぼう}どうしは{触|ふ}れ{合|あ}っておらず、ごく{細|ほそ}いすき{間|ま}があります。'),
  ch('q4', 'detail', 'Hur kommer signalen över springan i synapsen?', ['Med en signalsubstans', 'Med en elektrisk ström', 'Genom blodet', 'Genom ryggmärgen'],
     'När nervimpulsen kommer fram till slutet av axonet, släpper cellen ut en signalsubstans.', '{軸索|じくさく}の{先|さき}から{神経伝達物質|しんけいでんたつぶっしつ}が{出|で}て、すき{間|ま}を{越|こ}えて{信号|しんごう}を{伝|つた}えます。'),
  tf('q5', 'inference', 'Vid en reflex hinner hjärnan inte bestämma vad kroppen ska göra.', True,
     'Signalen går då bara till ryggmärgen och direkt tillbaka till musklerna, utan att gå via hjärnan först.', '{反射|はんしゃ}では、{信号|しんごう}は{脳|のう}を{通|とお}らず、{脊髄|せきずい}からすぐに{筋肉|きんにく}へ{戻|もど}ります。')])
conv = ('Ni pratar om nervsystemet och om att lära sig nya saker.',
 ['Kan du ge ett exempel på en reflex som du har haft?', 'Vad gör du för att komma ihåg nya ord, så att det bildas nya synapser?',
  'Varför tror du att det tar längre tid att lära sig något när man är trött?', 'Vad skulle du vilja veta mer om hjärnan?'])
fd(388, 'nervimpulser', 'Nervimpulser', '{神経|しんけい}インパルス',
   'Lär dig beskriva hur nervsystemet är byggt och förklara hur en signal går genom en nervcell och vidare till nästa cell.',
   '{神経系|しんけいけい}のつくりを{説明|せつめい}し、{信号|しんごう}がどのように{神経細胞|しんけいさいぼう}を{伝|つた}わり、{次|つぎ}の{細胞|さいぼう}へ{渡|わた}されるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['biologi', 'kroppen'])

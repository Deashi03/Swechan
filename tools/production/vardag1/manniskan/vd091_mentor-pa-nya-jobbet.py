import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.mentorskap.1', explanation={
    'sv': 'Mentorskap betyder att en person med mycket erfarenhet träffar en person som är ny inom ett område, ofta en gång i månaden under ett år. De pratar om problem, val och mål. På många svenska arbetsplatser, och för personer som är nya i Sverige, finns det mentorskap. Tanken är att båda ska lära sig av varandra.',
    'ja': '「mentorskap（メンター{制度|せいど}）」は、{経験|けいけん}の{豊富|ほうふ}な{人|ひと}が、その{分野|ぶんや}に{新|あたら}しく{入|はい}った{人|ひと}と、たとえば1{年間|ねんかん}{月|つき}に1{回|かい}{会|あ}うことです。{問題|もんだい}・{選択|せんたく}・{目標|もくひょう}について{話|はな}し{合|あ}います。スウェーデンの{多|おお}くの{職場|しょくば}や、スウェーデンに{来|き}たばかりの{人|ひと}のためのメンター{制度|せいど}があります。お{互|たが}いに{学|まな}び{合|あ}うという{考|かんが}え{方|かた}です。'})
fix('s.coacha.1', defSv='Hjälpa någon att bli bättre och nå sina mål, ofta genom att ställa frågor och stötta.',
    defJa='{質問|しつもん}をしたり{支|ささ}えたりしながら、{誰|だれ}かが{上達|じょうたつ}して{目標|もくひょう}を{達成|たっせい}するのを{助|たす}ける。',
    explanation={'sv': 'Den som coachar hjälper någon att nå sina mål, ofta genom att fråga och stötta. Ordet används i sport och på jobbet.',
                 'ja': '「coacha」する{人|ひと}は、{多|おお}くは{質問|しつもん}したり{支|ささ}えたりして、だれかが{目標|もくひょう}に{届|とど}くよう{手助|てだす}けします。スポーツや{職場|しょくば}で{使|つか}います。'})
fix('s.studiero.1', examples=[
    {'sv': 'I det tysta rummet på skolan finns det studiero.', 'ja': '{学校|がっこう}の{静|しず}かな{部屋|へや}では、{落|お}ち{着|つ}いて{勉強|べんきょう}に{集中|しゅうちゅう}できます。'},
    {'sv': 'Mobilerna stör studieron i klassrummet.', 'ja': '{携帯電話|けいたいでんわ}が{教室|きょうしつ}の{静|しず}かな{学習|がくしゅう}{環境|かんきょう}を{乱|みだ}しています。'}])
reading = ('Yuki får en mentor', [
 'Yuki har just börjat arbeta på ett stort företag i Göteborg. Hon är duktig, men hon är ny i Sverige och oerfaren i arbetslivet. Företaget har mentorskap för alla som är nya.',
 'Yukis mentor heter Ingrid. Hon är erfaren och har arbetat på företaget i tjugo år. De träffas en gång i månaden och dricker kaffe. Ingrid ger inte svar på allt. Hon ställer frågor och låter Yuki tänka själv.',
 '– Varför vill du vara mentor? frågar Yuki en dag. – Jag tycker om att lära ut, säger Ingrid. Och det är roligt att dela med sig av det man har lärt sig. Men jag lär mig också mycket av dig.',
 'Ingrid har två adepter i år. Den andra är Jonas. Han är också ung, men han har redan varit i Sverige i många år. På fritiden är han coach för ett lag med barn som spelar fotboll. Han coachar dem två gånger i veckan.',
 'Yuki berättar att det är svårt att arbeta i det öppna kontoret. Folk pratar hela tiden, och telefonerna ringer. – Du behöver studiero, säger Ingrid. Boka ett litet rum när du ska skriva. Nästa dag gör Yuki det, och hon får mycket gjort.'],
 [ch('q1', 'detail', 'Hur länge har Ingrid arbetat på företaget?', ['I tjugo år', 'I två år', 'I en månad', 'I tio år'],
     'Hon är erfaren och har arbetat på företaget i tjugo år.', 'イングリッドは20{年|ねん}その{会社|かいしゃ}で{働|はたら}いています。'),
  tf('q2', 'detail', 'Ingrid ger Yuki svar på alla frågor.', False,
     'Ingrid ger inte svar på allt.', 'イングリッドはすべてに{答|こた}えるわけではありません。{質問|しつもん}をして、ユキに{自分|じぶん}で{考|かんが}えさせます。'),
  ch('q3', 'usage', 'Ingrid har två ”adepter”. Vad betyder det?', ['Två personer som hon är mentor för', 'Två kollegor som är chefer', 'Två lag som hon coachar', 'Två rum på kontoret'],
     'Ingrid har två adepter i år.', '「adept」は、メンターの{指導|しどう}を{受|う}ける{人|ひと}のことです。イングリッドは{今年|ことし}2{人|ふたり}を{担当|たんとう}しています。'),
  ch('q4', 'detail', 'Vad gör Jonas på fritiden?', ['Han coachar ett lag med barn', 'Han är mentor', 'Han spelar fotboll med Yuki', 'Han pluggar svenska'],
     'Han coachar dem två gånger i veckan.', 'ヨナスは{週|しゅう}に2{回|かい}、{子|こ}どものサッカーチームのコーチをしています。'),
  tf('q5', 'inference', 'Det är lättare för Yuki att skriva i ett litet rum.', True,
     'Nästa dag gör Yuki det, och hon får mycket gjort.', '{小|ちい}さな{部屋|へや}で{書|か}いたら、ユキはたくさん{仕事|しごと}ができました。{静|しず}かな{場所|ばしょ}のほうが{集中|しゅうちゅう}できるのです。')])
conv = ('Ni pratar om att lära av någon som har mer erfarenhet.',
 ['Har du haft en mentor eller en coach? Vad lärde du dig?', 'Vad skulle du kunna lära ut till någon annan?', 'Var får du bäst studiero?', 'Finns det mentorskap på arbetsplatser i Japan?'])
vd(91, 'mentor-pa-nya-jobbet', 'En mentor på nya jobbet', '{新|あたら}しい{職場|しょくば}のメンター',
   'Lär dig prata om att få stöd av någon med mer erfarenhet och om att själv lära andra det du kan.',
   '{経験|けいけん}のある{人|ひと}に{支|ささ}えてもらうことや、{自分|じぶん}ができることをほかの{人|ひと}に{教|おし}えることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['arbete', 'lärande'])

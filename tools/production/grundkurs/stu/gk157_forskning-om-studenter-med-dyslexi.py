import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.talsyntes.1', defSv='Teknik som läser upp text med en röst, på en dator eller i en mobil.',
    defJa='パソコンやスマートフォンで、{文字|もじ}を{声|こえ}に{出|だ}して{読|よ}み{上|あ}げる{技術|ぎじゅつ}。')
fix('s.forskningsområde.1', explanation={
 'sv': 'Ett forskningsområde är ett ämne som många forskare studerar, till exempel klimat, minne eller barns språk. Ett stort ämne som medicin har många forskningsområden. När man presenterar sig som forskare säger man ofta vilket forskningsområde man har.',
 'ja': '「forskningsområde」は、{気候|きこう}、{記憶|きおく}、{子|こ}どもの{言語|げんご}など、{多|おお}くの{研究者|けんきゅうしゃ}が{研究|けんきゅう}しているテーマです。{医学|いがく}のような{大|おお}きな{分野|ぶんや}には、たくさんの{研究分野|けんきゅうぶんや}があります。{研究者|けんきゅうしゃ}は{自己紹介|じこしょうかい}のとき、よく{自分|じぶん}の{研究分野|けんきゅうぶんや}を{言|い}います。'})
fix('s.forskningsprojekt.1', defSv='Ett arbete där en eller flera forskare under en viss tid studerar något.',
    defJa='{一人|ひとり}または{複数|ふくすう}の{研究者|けんきゅうしゃ}が、{決|き}まった{期間|きかん}に{何|なに}かを{研究|けんきゅう}する{仕事|しごと}。',
    examples=[{'sv': 'Forskningsprojektet pågår i tre år.', 'ja': 'その{研究|けんきゅう}プロジェクトは3{年間|ねんかん}{続|つづ}きます。'},
              {'sv': 'Hon leder ett stort forskningsprojekt om barns språk.', 'ja': '{彼女|かのじょ}は{子|こ}どもの{言語|げんご}についての{大|おお}きな{研究|けんきゅう}プロジェクトを{率|ひき}いています。'}])
fix('s.samla-in.1', explanation={
 'sv': 'Man samlar in när man tar emot något från många, till exempel pengar för att hjälpa andra eller svar på frågor. Företag och appar samlar också in uppgifter om dem som använder dem.',
 'ja': 'たとえば、ほかの{人|ひと}を{助|たす}けるためのお{金|かね}や{質問|しつもん}への{答|こた}えのように、{多|おお}くの{人|ひと}から{何|なに}かを{受|う}け{取|と}るとき samla in と{言|い}います。{会社|かいしゃ}やアプリも、{使|つか}う{人|ひと}の{情報|じょうほう}を{集|あつ}めます。'})
reading = ('Hjälp för studenter med dyslexi', [
 'Sofia är forskare vid ett universitet. Hennes forskningsområde är hur vuxna med dyslexi studerar. Just nu leder hon ett forskningsprojekt om studenter med dyslexi. Projektet ska pågå i tre år.',
 'Först läste hon många studier för att förstå forskningsläget. Hon såg att forskarna vet mycket om barn med dyslexi i skolan. Om studenter på universitetet finns det mycket färre studier.',
 'Sedan började datainsamlingen. Sofia skickade en enkät till studenter med dyslexi på fem universitet. Hon samlade in svar från nästan fyrahundra personer. Senare pratade hon också länge med tjugo av dem.',
 'Svaren visar att många använder ljudböcker och talsyntes. Med talsyntes kan de lyssna på texter som inte finns som ljudbok, till exempel en artikel. Många skriver att de ofta ligger efter i början av terminen och behöver helgerna för att komma ikapp.',
 'En student skrev: ”Jag har lärt mig att sänka kraven. Mina anteckningar behöver inte vara perfekta.” Sofia hoppas att projektet ska hjälpa universiteten att ge studenterna rätt stöd.'],
 [ch('q1', 'detail', 'Vad handlar Sofias forskningsprojekt om?', ['Studenter med dyslexi', 'Barn som lär sig läsa', 'Lärare på universitetet', 'Ljudböcker för barn'],
     'Just nu leder hon ett forskningsprojekt om studenter med dyslexi.', 'ディスレクシアのある{大学生|だいがくせい}についての{研究|けんきゅう}プロジェクトです。'),
  tf('q2', 'inference', 'Det finns lika mycket forskning om studenter med dyslexi som om barn med dyslexi.', False,
     'Om studenter på universitetet finns det mycket färre studier.', '{大学生|だいがくせい}についての{研究|けんきゅう}は、{子|こ}どもについての{研究|けんきゅう}よりずっと{少|すく}ないです。'),
  ch('q3', 'usage', 'Hur samlade Sofia först in svar?', ['Med en enkät', 'Med ljudböcker', 'Med ett prov', 'Med talsyntes'],
     'Sofia skickade en enkät till studenter med dyslexi på fem universitet.', 'ソフィアは{五|いつ}つの{大学|だいがく}の{学生|がくせい}にアンケートを{送|おく}りました。'),
  tf('q4', 'detail', 'Med talsyntes kan studenterna lyssna på en artikel.', True,
     'Med talsyntes kan de lyssna på texter som inte finns som ljudbok, till exempel en artikel.', '{読|よ}み{上|あ}げ{機能|きのう}を{使|つか}えば、オーディオブックがない{文章|ぶんしょう}も{聞|き}くことができます。'),
  ch('q5', 'usage', 'Vad menar studenten med att hon har lärt sig att sänka kraven?', ['Att allt inte behöver vara perfekt', 'Att hon pluggar mer än förut', 'Att hon slutar plugga', 'Att hon vill ha högre betyg'],
     'Mina anteckningar behöver inte vara perfekta.', 'ノートは{完璧|かんぺき}でなくてもいい、という{意味|いみ}です。')])
conv = ('Ni pratar om hjälpmedel i studierna och om hur forskare tar reda på saker.',
 ['Brukar du lyssna på ljudböcker eller använda talsyntes? När?', 'Vad gör du för att komma ikapp när du ligger efter?',
  'Har du svarat på en enkät från en forskare? Vad handlade den om?', 'Vilket forskningsområde tycker du är mest intressant?'])
gk(157, 'forskning-om-studenter-med-dyslexi', 'Forskning om studenter med dyslexi', 'ディスレクシアのある{学生|がくせい}についての{研究|けんきゅう}',
   'Lär dig hur ett forskningsprojekt går till, från vad man redan vet till hur man samlar in svar, och vilka hjälpmedel som gör studierna lättare.',
   '{研究|けんきゅう}プロジェクトが、すでにわかっていることの{確認|かくにん}から{回答|かいとう}の{収集|しゅうしゅう}まで、どのように{進|すす}むのかを{学|まな}び、{勉強|べんきょう}を{楽|らく}にする{道具|どうぐ}についても{話|はな}せるようになります。',
   'B2', reading, conv, tags=['utbildning', 'forskning', 'stöd'])

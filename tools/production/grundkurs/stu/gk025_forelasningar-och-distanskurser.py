import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.föreläsare.1', defSv='En person som talar om ett ämne inför många människor, till exempel inför studenterna på ett universitet.',
    defJa='{大学|だいがく}の{学生|がくせい}など、{大勢|おおぜい}の{人|ひと}の{前|まえ}であるテーマについて{話|はな}す{人|ひと}。')
fix('s.föreläsningssal.1', defSv='Ett stort rum med många platser, där en föreläsare talar inför studenterna.',
    defJa='{講師|こうし}が{学生|がくせい}の{前|まえ}で{話|はな}す、{席|せき}がたくさんある{大|おお}きな{部屋|へや}。')
fix('s.bildspel.1',
 defSv='Många bilder som man visar efter varandra, till exempel på en vägg eller en dator.',
 defJa='{壁|かべ}やパソコンなどに{次々|つぎつぎ}と{映|うつ}す、たくさんの{写真|しゃしん}や{絵|え}。')
fix('s.hänvisning.1',
 explanation={'sv': 'En hänvisning är oftast kort. Den kan stå inom parentes i texten, med författarens namn och året, eller längst ner på sidan. Läsaren kan sedan hitta hela uppgiften om källan i listan över källor sist i texten.',
              'ja': '「hänvisning」はたいてい{短|みじか}いものです。{本文|ほんぶん}の{中|なか}にかっこで{著者名|ちょしゃめい}と{年|ねん}を{書|か}くか、ページのいちばん{下|した}に{書|か}きます。{読者|どくしゃ}は、{文章|ぶんしょう}の{最後|さいご}にある{参考文献|さんこうぶんけん}の{一覧|いちらん}で、その{情報源|じょうほうげん}の{詳|くわ}しい{情報|じょうほう}を{見|み}つけられます。'},
 usageNote={'sv': 'Hänvisning är substantivet till hänvisa. En referens är ofta både hänvisningen i texten och den fulla uppgiften i listan över källor sist i texten.',
            'ja': '「hänvisning」は「hänvisa（{参照|さんしょう}させる）」の{名詞|めいし}です。「referens」は、{本文|ほんぶん}の{中|なか}の{表示|ひょうじ}と、{文章|ぶんしょう}の{最後|さいご}の{参考文献一覧|さんこうぶんけんいちらん}にある{完全|かんぜん}な{情報|じょうほう}の{両方|りょうほう}を{指|さ}すことが{多|おお}いです。'})
reading = ('Olika sätt att lära sig', [
 'På universitetet lär man ofta ut genom att en lärare talar inför många studenter. En föreläsare står framför studenterna och talar om ett ämne. Det sker ofta i en stor föreläsningssal med plats för mer än hundra studenter. Många föreläsare visar ett bildspel med text och bilder medan de talar.',
 'Ibland kommer en gästföreläsare. Det är en person som inte arbetar på universitetet, till exempel en läkare eller en polis. Gästföreläsaren föreläser om något som hon kan mycket om från sitt arbete. Det ger studenterna en bild av hur ämnet används utanför universitetet.',
 'En bra föreläsare säger var uppgifterna kommer ifrån. Också i en text på universitetet ska man skriva en hänvisning efter det som man har tagit från en bok eller en artikel. Då kan läsaren själv kontrollera uppgiften.',
 'Alla kan inte komma till campus varje vecka. Då kan man läsa en distanskurs på nätet. Många distanskurser har ändå några kursträffar, när studenterna reser till universitetet och träffar läraren och varandra. På sommaren, när det inte är termin, kan man också läsa en sommarkurs.',
 'När en kurs är slut fyller studenterna i en kursutvärdering. Där skriver de vad de tyckte om kursen, till exempel om föreläsarna eller kurslitteraturen. Läraren läser svaren och försöker göra kursen bättre till nästa gång.'],
 [ch('q1', 'detail', 'Vad är en gästföreläsare?', ['En person som inte arbetar på universitetet', 'En student som visar ett bildspel', 'En lärare på en distanskurs', 'En person som läser kursutvärderingar'],
     'Det är en person som inte arbetar på universitetet, till exempel en läkare eller en polis.',
     'ゲスト{講師|こうし}は、その{大学|だいがく}で{働|はたら}いていない{人|ひと}です。'),
  tf('q2', 'detail', 'Studenter på en distanskurs träffas aldrig.', False,
     'Många distanskurser har ändå några kursträffar, när studenterna reser till universitetet och träffar läraren och varandra.',
     '{多|おお}くの{通信講座|つうしんこうざ}には、{大学|だいがく}で{会|あ}うスクーリングがあります。'),
  tf('q3', 'inference', 'Kursutvärderingen kan göra kursen bättre för nästa grupp studenter.', True,
     'Läraren läser svaren och försöker göra kursen bättre till nästa gång.',
     '{先生|せんせい}は{答|こた}えを{読|よ}んで{授業|じゅぎょう}をよくしようとするので、{次|つぎ}の{学生|がくせい}のためになります。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Efter citatet står en … till boken.”', ['hänvisning', 'kursträff', 'sommarkurs', 'föreläsningssal'],
     'Också i en text på universitetet ska man skriva en hänvisning efter det som man har tagit från en bok eller en artikel.',
     '{本|ほん}から{取|と}った{部分|ぶぶん}のあとには、{出典|しゅってん}の{表示|ひょうじ}（hänvisning）を{書|か}きます。'),
  ch('q5', 'usage', 'Vad gör en föreläsare?', ['Talar om ett ämne inför studenterna', 'Skriver hänvisningar åt studenterna', 'Läser alla kurser på sommaren', 'Reser till varje kursträff'],
     'En föreläsare står framför studenterna och talar om ett ämne.', '{講師|こうし}は{学生|がくせい}の{前|まえ}に{立|た}って、あるテーマについて{話|はな}します。')])
conv = ('Ni pratar om föreläsningar och om att studera på distans.',
 ['Lär du dig bäst på en föreläsning, på nätet eller ensam med en bok?', 'Har du läst en distanskurs eller en sommarkurs? Hur var det?',
  'Vad gör en föreläsning bra eller dålig?', 'Vad skulle du skriva i en kursutvärdering?'])
gk(25, 'forelasningar-och-distanskurser', 'Föreläsningar och distanskurser', '{講義|こうぎ}と{通信講座|つうしんこうざ}',
   'Lär dig hur undervisningen på ett universitet kan gå till, i en föreläsningssal eller på nätet, och hur studenterna säger vad de tycker om en kurs.',
   '{大学|だいがく}の{授業|じゅぎょう}が、{講義室|こうぎしつ}やインターネットでどのように{行|おこな}われるか、そして{学生|がくせい}が{科目|かもく}についての{意見|いけん}をどう{伝|つた}えるかを{学|まな}びます。',
   'B1', reading, conv, tags=['utbildning', 'universitet'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tillsätta.1', examples=[
    {'sv': 'Regeringen tillsatte en grupp som ska ta reda på fakta om skolan.', 'ja': '{政府|せいふ}は、{学校|がっこう}についての{事実|じじつ}を{調|しら}べるグループを{設置|せっち}しました。'},
    {'sv': 'En ny chef har tillsatts.', 'ja': '{新|あたら}しい{上司|じょうし}が{任命|にんめい}されました。'}],
    explanation={
    'sv': 'Att tillsätta betyder att man formellt ger en grupp eller en person ett uppdrag. Regeringen tillsätter grupper som ska ta reda på fakta, och en arbetsgivare tillsätter en tjänst när den har valt en person. Ordet är formellt och vanligt i nyheter om politik.',
    'ja': '「tillsätta」は、グループや{人|ひと}に{正式|せいしき}に{役目|やくめ}を{与|あた}えることです。{政府|せいふ}は{事実|じじつ}を{調|しら}べるグループを{設置|せっち}し、{雇|やと}い{主|ぬし}は{人|ひと}を{選|えら}んで{職|しょく}を{埋|う}めます。かたい{言葉|ことば}で、{政治|せいじ}のニュースでよく{使|つか}われます。'},
    frame={'subject': 'Regeringen', 'complement': 'en grupp'})
fix('s.utredning.1', examples=[
    {'sv': 'Hon är under utredning för att hon ofta har ont i huvudet.', 'ja': '{彼女|かのじょ}はよく{頭|あたま}が{痛|いた}くなるので、{詳|くわ}しく{検査|けんさ}を{受|う}けているところです。'},
    {'sv': 'Läkaren skickade honom på en utredning.', 'ja': '{医師|いし}は{彼|かれ}を{詳|くわ}しい{検査|けんさ}に{回|まわ}しました。'}])
fix('s.utredning.2', explanation={
 'sv': 'Innan regeringen föreslår en ny lag tillsätter den ofta en statlig utredning. Utredningen tar reda på fakta, ofta under ett eller två år, och skriver sedan ner sina förslag. Ordet utredning används också i vården och hos polisen.',
 'ja': '{政府|せいふ}は{新|あたら}しい{法律|ほうりつ}を{提案|ていあん}する{前|まえ}に、よく{国|くに}の{調査委員会|ちょうさいいんかい}を{設置|せっち}します。{委員会|いいんかい}は、たいてい1〜2{年|ねん}かけて{事実|じじつ}を{調|しら}べ、そのあと{提案|ていあん}を{書|か}きます。「utredning」は{医療|いりょう}や{警察|けいさつ}の{調査|ちょうさ}についても{使|つか}います。'})
fix('s.utredare.1', explanation={
    'sv': 'En utredare har ansvar för en statlig utredning eller arbetar i den. Ofta är det en person som kan mycket om frågan, eller en tidigare politiker. Utredaren får hjälp av andra som kan mycket och lämnar till slut sina förslag till regeringen. Polisen och socialtjänsten har också utredare.',
    'ja': '「utredare」は{国|くに}の{調査|ちょうさ}に{責任|せきにん}を{持|も}ったり、そこで{働|はたら}いたりする{人|ひと}です。その{問題|もんだい}にくわしい{人|ひと}や{元|もと}{政治家|せいじか}であることが{多|おお}いです。ほかのくわしい{人|ひと}たちの{助|たす}けを{借|か}りて、{最後|さいご}に{提案|ていあん}を{政府|せいふ}に{出|だ}します。{警察|けいさつ}や{社会福祉|しゃかいふくし}の{担当|たんとう}にも「utredare」がいます。'})
fix('s.anta.2', explanation={
    'sv': 'Att anta ett förslag betyder att man formellt säger ja till det, till exempel när riksdagen antar en lag. Motsatsen är att säga nej till förslaget.',
    'ja': '{案|あん}を anta するとは、たとえば{国会|こっかい}が{法律|ほうりつ}を{可決|かけつ}するときのように、{正式|せいしき}に{賛成|さんせい}することです。{反対|はんたい}は、{案|あん}に「いいえ」と{言|い}う（{否決|ひけつ}する）ことです。'})
fix('s.kryssa.1', defSv='Sätta ett tecken vid namnet på den person som man helst vill ha, på partiets lista i ett val.',
    defJa='{選挙|せんきょ}で、{政党|せいとう}の{名簿|めいぼ}の{中|なか}の{一番|いちばん}{選|えら}びたい{候補者|こうほしゃ}の{名前|なまえ}の{横|よこ}に{印|しるし}をつける。',
    examples=[{'sv': 'Jag kryssade en person från min stad.', 'ja': '{私|わたし}は{自分|じぶん}の{町|まち}の{候補者|こうほしゃ}に{印|しるし}をつけました。'}],
    frame={'subject': 'Hon', 'complement': 'en person på listan'})
fix('s.kryssa.2', defSv='Sätta ett tecken vid rätt svar eller rätt rad, till exempel på en blankett eller i ett test.',
    defJa='{用紙|ようし}やテストで、{正|ただ}しい{答|こた}えや{行|ぎょう}の{横|よこ}に{印|しるし}をつける。')

reading = ('Hur en lag blir till', [
 'En ny lag börjar ofta med en fråga som många tycker är viktig. Regeringen kan då tillsätta en utredning. En eller flera utredare tar under lång tid reda på fakta och skriver sedan förslag.',
 'När utredningen är klar skickas förslaget på remiss. Myndigheter, föreningar och andra får läsa det och säga vad de tycker. På så sätt får regeringen veta om förslaget är bra eller behöver ändras.',
 'Sedan skriver regeringen en proposition till riksdagen. I propositionen finns lagtexten, alltså de exakta orden i den nya lagen. Ibland är det en helt ny lag, men oftare är det en lagändring i en lag som redan finns.',
 'Även riksdagsledamöterna kan lämna in förslag. Ett sådant förslag kallas en motion. Varje höst kan de lämna in motioner om nästan vad som helst, och de kan också skriva motioner när regeringen har lagt fram en proposition.',
 'Till sist röstar riksdagen. Om mer än hälften säger ja, antar riksdagen förslaget, och det blir lag. Men vem sitter i riksdagen? Det bestämmer väljarna. I valet kan man också kryssa en person på partiets lista och på så sätt visa vem man helst vill ha i riksdagen.'],
 [ch('q1', 'detail', 'Vad gör en utredare?', ['Tar reda på fakta och skriver förslag', 'Röstar om nya lagar i riksdagen', 'Kryssar en person på listan', 'Skriver lagtexten i propositionen'],
     'En eller flera utredare tar under lång tid reda på fakta och skriver sedan förslag.', '{調査官|ちょうさかん}は{長|なが}い{時間|じかん}をかけて{事実|じじつ}を{調|しら}べ、{提案|ていあん}を{書|か}きます。'),
  ch('q2', 'usage', 'Vad betyder det att ett förslag skickas på remiss?', ['Andra får läsa förslaget och säga vad de tycker', 'Förslaget blir lag direkt', 'Förslaget skickas till en läkare', 'Riksdagen säger nej till förslaget'],
     'Myndigheter, föreningar och andra får läsa det och säga vad de tycker.', '{国|くに}の{機関|きかん}や{団体|だんたい}などが{案|あん}を{読|よ}んで、{意見|いけん}を{言|い}うことができます。'),
  tf('q3', 'detail', 'De flesta propositioner handlar om helt nya lagar.', False,
     'Ibland är det en helt ny lag, men oftare är det en lagändring i en lag som redan finns.', 'まったく{新|あたら}しい{法律|ほうりつ}のこともありますが、すでにある{法律|ほうりつ}を{変|か}える{法改正|ほうかいせい}のほうが{多|おお}いです。'),
  ch('q4', 'detail', 'Vad kallas ett förslag från en riksdagsledamot?', ['En motion', 'En proposition', 'En remiss', 'En utredning'],
     'Ett sådant förslag kallas en motion.', '{国会議員|こっかいぎいん}が{出|だ}す{提案|ていあん}は「motion」と{呼|よ}ばれます。'),
  tf('q5', 'inference', 'Väljarna kan påverka vilka personer som kommer in i riksdagen.', True,
     'I valet kan man också kryssa en person på partiets lista och på så sätt visa vem man helst vill ha i riksdagen.', '{選挙|せんきょ}では、{政党|せいとう}の{名簿|めいぼ}で{候補者|こうほしゃ}に{印|しるし}をつけて、{国会|こっかい}に{一番|いちばん}{入|はい}ってほしい{人|ひと}を{示|しめ}すこともできます。')])
conv = ('Ni pratar om hur nya lagar blir till.',
 ['Vilken lagändring skulle du vilja se i Sverige eller i Japan?', 'Vad är bra med att skicka förslag på remiss?',
  'Har du någon gång kryssat en person när du röstade? Varför?', 'Varför är lagtexter ofta svåra att läsa, tror du?'])
gk(192, 'hur-en-lag-blir-till', 'Hur en lag blir till', '{法律|ほうりつ}ができるまで',
   'Lär dig beskriva vägen från en fråga till en ny lag i Sverige, och hur både regeringen och riksdagsledamöterna kan föreslå nya lagar.',
   'スウェーデンで、ある{問題|もんだい}から{新|あたら}しい{法律|ほうりつ}ができるまでの{流|なが}れと、{政府|せいふ}と{国会議員|こっかいぎいん}がどのように{法律|ほうりつ}を{提案|ていあん}できるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'riksdag', 'lag'],
   factSources=[('Innan regeringen fattar beslut ska den i regel inhämta upplysningar och yttranden från berörda myndigheter och andra (remiss).', 'Regeringsformen 7 kap. 2 § (riksdagen.se)', 'årligen'),
                ('Riksdagsledamöterna kan väcka motioner under den allmänna motionstiden på hösten och med anledning av propositioner.', 'Riksdagsordningen 9 kap. (riksdagen.se)', 'årligen'),
                ('Väljare kan i riksdagsvalet markera en kandidat på valsedeln (personröst).', 'Vallagen (2005:837) och Valmyndigheten: Personröst (val.se)', 'årligen')])

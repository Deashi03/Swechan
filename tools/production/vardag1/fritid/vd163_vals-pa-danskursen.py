import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.danspartner.1', defSv='Den person som man dansar tillsammans med när man dansar i par.')
fix('s.föra.4', defSv='När man dansar i par: bestämma stegen och visa partnern vart man ska röra sig.',
    explanation={
    'sv': 'När man dansar i par finns det en som för och en som följer. Den som för bestämmer steg och riktning och visar det med händerna och kroppen.',
    'ja': 'ペアで{踊|おど}るときには、リードする{人|ひと}とついていく{人|ひと}がいます。リードする{人|ひと}はステップと{方向|ほうこう}を{決|き}め、それを{手|て}と{体|からだ}で{伝|つた}えます。'})
fix('s.vals.1', defSv='En dans i par i tretakt där paret snurrar runt medan det rör sig över golvet.')
fix('s.takt.1', examples=[{'sv': 'Alla dansar i takt med musiken.', 'ja': 'みんなが{音楽|おんがく}のリズムに{合|あ}わせて{踊|おど}っています。'}])
fix('s.i-otakt.1', examples=[{'sv': 'Han spelar alltid lite i otakt.', 'ja': '{彼|かれ}はいつも{少|すこ}しリズムがずれて{演奏|えんそう}します。'}],
    explanation={
    'sv': 'Den som spelar, sjunger eller dansar i otakt kommer på fel ställe i rytmen, för tidigt eller för sent. Motsatsen är i takt.',
    'ja': '「i otakt」で{演奏|えんそう}したり{歌|うた}ったり{踊|おど}ったりする{人|ひと}は、リズムの{違|ちが}う{所|ところ}、つまり{早|はや}すぎたり{遅|おそ}すぎたりする{所|ところ}に{入|はい}ってしまいます。{反対|はんたい}は「i takt（リズムに{合|あ}って）」です。'})
reading = ('Maria lär sig dansa', [
 'Maria är 65 år och har just slutat arbeta. Nu har hon tid för något nytt. I september börjar hon på en danskurs i sällskapsdans. Kursen är på tisdagar, och hon har ingen egen danspartner med sig.',
 '– Det gör inget, säger läraren Olle. Här byter alla danspartner efter varje låt. Först lär de sig vals. Olle förklarar att valsen går i tretakt: ett, två, tre, ett, två, tre.',
 'När man dansar i par finns det en som för och en som följer. Den som för visar med handen vart man ska gå. Maria följer, och i början tycker hon att det är svårt att hålla takten.',
 'En av hennes partner, Anders, kommer hela tiden i otakt. – Förlåt, säger han. Jag hör inte rytmen. Men Olle är lugn. – Lyssna på musiken och räkna tyst, säger han. Efter några låtar går det bättre.',
 'I december har kursen en fest. Maria står vid väggen när Anders kommer fram och bjuder upp henne. De dansar vals hela låten, nästan utan fel. – Nu är vi i takt, säger Anders och ler.'],
 [ch('q1', 'detail', 'När är danskursen?', ['På tisdagar', 'På lördagar', 'Varje kväll', 'Bara i december'],
     'Kursen är på tisdagar, och hon har ingen egen danspartner med sig.', 'ダンス{教室|きょうしつ}は{毎週|まいしゅう}{火曜日|かようび}です。'),
  ch('q2', 'usage', 'Vad gör den som för?', ['Visar med handen vart man ska gå', 'Följer den andra', 'Spelar musiken', 'Räknar högt'],
     'Den som för visar med handen vart man ska gå.', 'リードする{人|ひと}は、どこへ{進|すす}むかを{手|て}で{伝|つた}えます。'),
  tf('q3', 'inference', 'Maria måste ha en egen danspartner för att gå kursen.', False,
     'Här byter alla danspartner efter varje låt.', 'この{教室|きょうしつ}では{一曲|いっきょく}ごとにパートナーを{替|か}えるので、{自分|じぶん}のパートナーがいなくても{大丈夫|だいじょうぶ}です。'),
  ch('q4', 'detail', 'Varför kommer Anders i otakt?', ['Han hör inte rytmen', 'Han är trött', 'Han har fel skor', 'Musiken är för snabb'],
     'Jag hör inte rytmen.', 'アンデシュは「リズムが{聞|き}き{取|と}れない」と{言|い}っています。'),
  tf('q5', 'inference', 'På festen dansade Maria och Anders bättre än i början av kursen.', True,
     'De dansar vals hela låten, nästan utan fel.', '{二人|ふたり}は{一曲|いっきょく}ずっと、ほとんど{間違|まちが}えずにワルツを{踊|おど}りました。')])
conv = ('Ni pratar om dans och om att lära sig något nytt.',
 ['Har du dansat sällskapsdans någon gång?', 'Skulle du vilja gå en danskurs? Vilken dans skulle du välja?',
  'Är det lätt eller svårt för dig att hålla takten?', 'Hur bjuder man upp någon till dans i Japan?'])
vd(163, 'vals-pa-danskursen', 'Vals på danskursen', 'ダンス{教室|きょうしつ}でワルツを',
   'Lär dig att prata om en danskurs: hur man dansar i par, hur man följer musiken och hur man frågar någon om en dans.',
   'ダンス{教室|きょうしつ}について{話|はな}し、ペアでの{踊|おど}り{方|かた}、{音楽|おんがく}に{合|あ}わせること、{相手|あいて}をダンスに{誘|さそ}う{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'dans', 'musik'])

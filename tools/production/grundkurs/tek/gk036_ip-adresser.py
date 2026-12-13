import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.mobilt-bredband.1', explanation={
    'sv': 'I en sommarstuga utan kabel kan man ställa en liten router med ett simkort i fönstret, och då har man mobilt bredband: hela huset får wifi från mobilnätet. Det är vanligt på landsbygden, men det är inte alltid lika snabbt som fiber och kan fungera sämre. Surfzon är något annat: då är det mobilen själv som delar sin mobildata en stund.',
    'ja': 'ケーブルのない{別荘|べっそう}でも、SIMカードの{入|はい}った{小|ちい}さなルーターを{窓|まど}ぎわに{置|お}けば、モバイルブロードバンドが{使|つか}えます。{携帯電話|けいたいでんわ}の{回線|かいせん}から、{家|いえ}{全体|ぜんたい}にWi-Fiが{届|とど}くのです。{田舎|いなか}でよく{使|つか}われますが、{光回線|ひかりかいせん}ほど{速|はや}いとはかぎらず、{調子|ちょうし}が{悪|わる}いこともあります。「surfzon」は{別|べつ}のもので、スマホ{自体|じたい}がしばらくの{間|あいだ}モバイルデータを{分|わ}けることです。'})
fix('s.IP-adress.1', defSv='En rad siffror som visar var en dator, mobil eller annan maskin finns i ett nätverk, så att data hittar rätt.',
    examples=[{'sv': 'Varje dator i nätverket har en egen IP-adress.', 'ja': 'ネットワークのパソコンには、それぞれ{自分|じぶん}のIPアドレスがあります。'},
              {'sv': 'Skrivaren fick en ny IP-adress i går.', 'ja': '{昨日|きのう}、プリンターに{新|あたら}しいIPアドレスがつきました。'}],
    explanation={'sv': 'Skrivaren på kontoret kan till exempel ha IP-adressen 192.168.1.25, och det är med den som datorerna hittar den, ungefär som ett brev hittar fram med en adress. Hemma har varje dator och mobil en adress i nätverket hemma, och hela hemmet har en annan adress ut mot internet. En webbadress är något annat: den består av ord som man skriver i webbläsaren, och datorn översätter den till en IP-adress.',
                 'ja': 'たとえば{会社|かいしゃ}のプリンターに「192.168.1.25」というIPアドレスがあれば、パソコンはそれを{使|つか}ってプリンターを{見|み}つけます。{手紙|てがみ}が{住所|じゅうしょ}で{届|とど}くのと{似|に}ています。{家|いえ}ではパソコンやスマホごとに{家|いえ}のネットワークの{中|なか}のアドレスがあり、{家|いえ}{全体|ぜんたい}にはインターネット{向|む}けの{別|べつ}のアドレスがあります。「webbadress」は{別|べつ}のもので、ブラウザーに{入力|にゅうりょく}する{言葉|ことば}でできています。パソコンがそれをIPアドレスに{変換|へんかん}します。'})
fix('s.enhet.2', defSv='En dator, mobil eller annan maskin som kan kopplas till ett nätverk.',
    defJa='ネットワークにつなぐことができる、パソコン、スマホなどの{機械|きかい}。',
    explanation={'sv': 'Enhet är det ord som inställningar och texter om datorer använder för alla sorters datorer, mobiler och annat som kan kopplas upp: datorn, mobilen, skrivaren eller tv:n. I vardagen säger man oftare vad det är, till exempel mobilen.',
                 'ja': '「enhet」は、{設定|せってい}{画面|がめん}やパソコンについての{文章|ぶんしょう}で、ネットにつなげるすべての{機器|きき}（パソコン、スマホ、プリンター、テレビなど）を{指|さ}す{言葉|ことば}です。ふだんの{会話|かいわ}では、「mobilen」のように{具体的|ぐたいてき}な{名前|なまえ}で{言|い}うことのほうが{多|おお}いです。'})
fix('s.enhet.3', defSv='En del av en organisation, till exempel en del av ett sjukhus eller av en kommun.')
fix('s.datapaket.1', defSv='En liten del av data som skickas genom ett nätverk. Varje datapaket har en adress, så att det hittar fram.',
    examples=[{'sv': 'Ett mejl delas upp i många datapaket.', 'ja': 'メールは、たくさんのデータパケットに{分|わ}けられます。'},
              {'sv': 'Om några datapaket försvinner på vägen hackar ljudet i samtalet.', 'ja': '{途中|とちゅう}でデータパケットがいくつか{失|うしな}われると、{通話|つうわ}の{音|おと}が{途切|とぎ}れ{途切|とぎ}れになります。'}],
    explanation={'sv': 'Ett foto som du skickar från mobilen åker inte iväg i ett enda stycke: det delas upp i hundratals små datapaket. Varje datapaket har IP-adressen till den som tar emot det och till den som skickade det, och datapaketen kan ta olika vägar och sätts ihop igen när de har kommit fram. Datapaket finns bara inne i nätverket.',
                 'ja': 'スマホから{送|おく}った{写真|しゃしん}は、{一|ひと}つのかたまりのまま{届|とど}くわけではなく、{何百|なんびゃく}もの{小|ちい}さなデータパケットに{分|わ}けられます。それぞれのパケットには{受|う}け{取|と}る{人|ひと}と{送|おく}った{人|ひと}のIPアドレスがついていて、{別々|べつべつ}の{道|みち}を{通|とお}り、{届|とど}いてからまた{一|ひと}つにまとめられます。データパケットはネットワークの{中|なか}にしかありません。'})
fix('s.mottagare.1', defSv='Den som får ett brev eller något annat som någon har skickat.', defJa='{手紙|てがみ}など、{送|おく}られたものを{受|う}け{取|と}る{人|ひと}。')
fix('s.mottagare.2', defSv='En maskin som tar emot radiovågor, till exempel en radio eller en mobil.')
fix('s.spåra.1', defSv='Följa var något som man har skickat eller beställt är.', defJa='{送|おく}ったものや{注文|ちゅうもん}したものがどこにあるかを{追|お}う。',
    examples=[{'sv': 'Du kan spåra det du har beställt i appen.', 'ja': '{注文|ちゅうもん}したものはアプリで{追跡|ついせき}できます。'}])

reading = ('Hur data hittar fram', [
 'Alla enheter som är kopplade till internet har en IP-adress. Det är en rad siffror, till exempel 85.24.130.7. Adressen fungerar ungefär som adressen på ett brev: den visar vart data ska skickas. I ett nätverk måste varje adress vara unik, annars vet routern inte vilken enhet den ska skicka till.',
 'Hemma finns ofta ett lokalt nätverk. Det är alla enheter som är kopplade till samma router, till exempel datorn, mobilen och skrivaren. Routern ger varje enhet en egen adress i det lokala nätverket, ofta en som börjar med 192.168. Hela hemmet har sedan en annan adress ut mot internet. Den kommer från internetleverantören, genom fiber eller till exempel mobilt bredband.',
 'När du skickar ett foto delas det upp i många små datapaket. Varje datapaket har IP-adressen till mottagaren och till den som skickade det. Datapaketen kan ta olika vägar genom nätet och sätts ihop igen hos mottagaren.',
 'Kan man identifiera en person med en IP-adress? Inte direkt. En webbplats kan se ungefär var du är, men inte vem du är. Internetleverantören kan däremot ofta se vilken kund som hade en viss adress vid en viss tid. Därför kan polisen ibland spåra ett brott till en bostad.'],
 [ch('q1', 'detail', 'Vad har varje datapaket?', ['IP-adressen till mottagaren', 'Ett eget simkort', 'Namnet på routern', 'Ett lösenord'],
     'Varje datapaket har IP-adressen till mottagaren och till den som skickade det.', 'それぞれのデータパケットには、{受取人|うけとりにん}と{送|おく}った{人|ひと}のIPアドレスがついています。'),
  tf('q2', 'detail', 'Två enheter i samma nätverk kan ha samma adress.', False,
     'I ett nätverk måste varje adress vara unik, annars vet routern inte vilken enhet den ska skicka till.', '{同|おな}じネットワークの{中|なか}では、アドレスはそれぞれ{違|ちが}わなければなりません。'),
  ch('q3', 'usage', 'Vad kallas alla enheter hemma som är kopplade till samma router?', ['Ett lokalt nätverk', 'Mobilt bredband', 'Ett datapaket', 'En mottagare'],
     'Det är alla enheter som är kopplade till samma router, till exempel datorn, mobilen och skrivaren.', '{同|おな}じルーターにつながっている{機器|きき}は、ローカルネットワーク（lokalt nätverk）を{作|つく}っています。'),
  tf('q4', 'inference', 'En webbplats kan se namnet på den som besöker den, bara med hjälp av IP-adressen.', False,
     'En webbplats kan se ungefär var du är, men inte vem du är.', 'ウェブサイトにわかるのはだいたいの{場所|ばしょ}だけで、{誰|だれ}なのかはわかりません。'),
  ch('q5', 'inference', 'Varför kan polisen ibland spåra ett brott till en bostad?', ['Internetleverantören vet vilken kund som hade adressen', 'Varje datapaket har ett namn', 'Webbplatsen vet vem man är', 'Skrivaren sparar allt'],
     'Internetleverantören kan däremot ofta se vilken kund som hade en viss adress vid en viss tid.', 'プロバイダーは、ある{時間|じかん}にどの{客|きゃく}がそのアドレスを{使|つか}っていたかがわかることが{多|おお}いからです。')])
conv = ('Ni pratar om vad som händer med data när ni använder internet, och vad andra kan se om er.',
 ['Hur många enheter är kopplade till nätverket hemma hos dig?', 'Hur skulle du förklara ett datapaket för någon som inte kan något om datorer?',
  'Är det bra eller dåligt att polisen kan spåra en IP-adress? Varför?', 'Vilka uppgifter om dig tror du att en webbplats kan se?'])
gk(36, 'ip-adresser', 'IP-adresser', 'IPアドレス',
   'Lär dig förklara hur datorer och mobiler hittar varandra i ett nätverk, hur information skickas i små delar och vad en adress på nätet kan visa om en person.',
   'ネットワークでパソコンやスマホがどうやってお{互|たが}いを{見|み}つけるか、{情報|じょうほう}がどのように{小|ちい}さく{分|わ}けて{送|おく}られるか、そしてネット{上|じょう}のアドレスから{人|ひと}について{何|なに}がわかるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['datorer', 'internet', 'nätverk'])

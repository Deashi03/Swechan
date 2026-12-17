import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.ansvarsfriskrivning.1',
    examples=[{'sv': 'Före klättringen fick alla skriva under en ansvarsfriskrivning.', 'ja': 'クライミングの{前|まえ}に、{全員|ぜんいん}が{免責同意書|めんせきどういしょ}に{署名|しょめい}しました。'},
              {'sv': 'Har du läst ansvarsfriskrivningen innan du skrev under?', 'ja': '{署名|しょめい}する{前|まえ}に{免責同意書|めんせきどういしょ}を{読|よ}みましたか。'}],
    explanation={'sv': 'En ansvarsfriskrivning är ofta ett papper eller ett formulär på nätet som man skriver under innan man får vara med, till exempel när man paddlar kajak eller klättrar. I texten står det att man vet att aktiviteten har risker. Läs alltid igenom texten innan du skriver under, och fråga om det är något som du inte förstår.',
                 'ja': '「ansvarsfriskrivning」は、カヤックやクライミングなどに{参加|さんか}する{前|まえ}に{署名|しょめい}する{紙|かみ}やオンラインの{書類|しょるい}であることが{多|おお}いです。その{活動|かつどう}に{危険|きけん}があることを{知|し}っている、と{書|か}かれています。{署名|しょめい}する{前|まえ}に{必|かなら}ず{読|よ}み、わからないことがあれば{質問|しつもん}しましょう。'})
fix('s.nedkyld.1',
    synonyms=[{'senseId': 's.huttra.1', 'relation': 'near'}],
    explanation={'sv': 'Den som är nedkyld har varit ute i kyla eller kallt vatten så länge att kroppstemperaturen har gått ner. Man skakar av kyla, blir trött och kan till slut få svårt att tänka. Det kan vara farligt. Man ska då ta av blöta kläder, få filtar och något varmt att dricka. I Sverige är det vanligt att varna för detta när man badar i kalla sjöar.',
                 'ja': '「nedkyld」の{人|ひと}は、{寒|さむ}さや{冷|つめ}たい{水|みず}の{中|なか}に{長|なが}くいて、{体温|たいおん}が{下|さ}がっています。{寒|さむ}さで{体|からだ}が{震|ふる}え、{疲|つか}れ、やがて{考|かんが}えるのが{難|むずか}しくなることもあり、{危険|きけん}です。そのときは{濡|ぬ}れた{服|ふく}を{脱|ぬ}ぎ、{毛布|もうふ}にくるまり、{温|あたた}かい{飲|の}み{物|もの}を{飲|の}みます。スウェーデンでは、{冷|つめ}たい{湖|みずうみ}で{泳|およ}ぐときによくこのことが{注意|ちゅうい}されます。'},
    usageNote={'sv': 'Nedkyld är allvarligare än att frysa om händerna eller att skaka lite av kyla: hela kroppen har blivit för kall. Motsatsen är överhettad, när kroppen har blivit för varm.',
               'ja': '「nedkyld」は、{手|て}が{冷|つめ}たいとか、{寒|さむ}さで{少|すこ}し{震|ふる}えるとかいうよりも{深刻|しんこく}で、{体全体|からだぜんたい}が{冷|ひ}えすぎた{状態|じょうたい}です。{反対|はんたい}は「överhettad」で、{体|からだ}が{熱|あつ}くなりすぎた{状態|じょうたい}です。'})
reading = ('Takeshi hos familjen Berg', [
 'Takeshi läser svenska i Umeå i en termin. Skolan hjälpte honom att hitta inackordering hos familjen Berg, och nu är de hans värdfamilj. Han har ett eget rum med utsikt över en park.',
 'Första kvällen gick Lena Berg igenom husreglerna: man tar av sig skorna i hallen, man duschar inte för länge på morgonen, och alla turas om att diska.',
 'Takeshi ville inte vara till besvär. Han höll ordning i sitt rum och hjälpte alltid till med disken. – Du behöver inte vara så noga, sa Lena. Vi vill att du ska känna dig hemma.',
 'En lördag i september tog familjen med honom på en kajaktur. Innan de fick börja skrev alla under en ansvarsfriskrivning, och guiden delade ut säkerhetsutrustning: flytvästar och hjälmar. – Vattnet är bara tio grader, sa hon. Den som ramlar i kan få köldchock och få svårt att andas. Försök att vara lugn och håll i kajaken.',
 'Ingen ramlade i, men på eftermiddagen började det regna, och alla blev blöta. Lena var rädd att den yngsta, Elsa, skulle bli nedkyld, så hon fick en varm dusch direkt. På kvällen lagade Takeshi sushi åt familjen och berättade om Japan. Det blev ett riktigt kulturutbyte: barnen lärde sig att äta med pinnar, och Takeshi lärde sig att baka kanelbullar. Nu trivs han bra.'],
 [ch('q1', 'detail', 'Vem hjälpte Takeshi att hitta familjen Berg?', ['Skolan', 'En vän i Japan', 'Lena Bergs chef', 'Guiden'],
     'Skolan hjälpte honom att hitta inackordering hos familjen Berg, och nu är de hans värdfamilj.', '{学校|がっこう}が、ベリさん{一家|いっか}のところの{下宿|げしゅく}を{見|み}つけるのを{手伝|てつだ}いました。'),
  tf('q2', 'inference', 'Takeshi höll ordning i rummet eftersom han inte ville vara till besvär.', True,
     'Takeshi ville inte vara till besvär.', 'タケシは{迷惑|めいわく}をかけたくなかったので、{部屋|へや}をきちんと{片付|かたづ}けていました。'),
  ch('q3', 'detail', 'Vad fick alla av guiden?', ['Flytvästar och hjälmar', 'Filtar och choklad', 'Kartor och kompasser', 'Varma kläder'],
     'Innan de fick börja skrev alla under en ansvarsfriskrivning, och guiden delade ut säkerhetsutrustning: flytvästar och hjälmar.', 'ガイドは{安全装備|あんぜんそうび}として、{救命胴衣|きゅうめいどうい}とヘルメットを{配|くば}りました。'),
  tf('q4', 'detail', 'Guiden säger att den som får köldchock kan få svårt att andas.', True,
     'Den som ramlar i kan få köldchock och få svårt att andas.', '{冷|つめ}たい{水|みず}に{落|お}ちると{寒冷|かんれい}ショックで{息|いき}がしにくくなる、とガイドは{言|い}っています。'),
  ch('q5', 'usage', 'Vad menar texten med att middagen blev ett kulturutbyte?', ['De lärde sig av varandras kultur', 'De bytte mat med grannarna', 'Takeshi betalade för maten', 'De åt på en japansk restaurang'],
     'Det blev ett riktigt kulturutbyte: barnen lärde sig att äta med pinnar, och Takeshi lärde sig att baka kanelbullar.', 'お{互|たが}いの{文化|ぶんか}を{学|まな}び{合|あ}ったという{意味|いみ}です。{子|こ}どもたちは{箸|はし}の{使|つか}い{方|かた}を、タケシはシナモンロールの{焼|や}き{方|かた}を{覚|おぼ}えました。')])
conv = ('Ni pratar om att bo hos en värdfamilj och om att göra något spännande i naturen tillsammans.',
 ['Skulle du vilja bo hos en värdfamilj? Varför eller varför inte?', 'Vilka husregler har ni hemma?',
  'Har du skrivit under en ansvarsfriskrivning? Läste du den först?', 'Hur skyddar man sig när man är ute på kallt vatten?'])
v4(85, 'en-vardfamilj-och-en-kajaktur', 'En värdfamilj och en kajaktur', 'ホストファミリーとカヤックツアー',
   'Lär dig berätta hur det är att bo hos en värdfamilj och hur man förbereder sig och håller sig säker på en tur i kallt vatten.',
   'ホストファミリーの{家|いえ}で{暮|く}らすのがどんな{感|かん}じかを{話|はな}し、{冷|つめ}たい{水|みず}の{上|うえ}でのツアーにどう{準備|じゅんび}し、どう{安全|あんぜん}を{守|まも}るかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['resor', 'kultur', 'boende', 'friluftsliv'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.vingla.1', examples=[{'sv': 'Han vinglade till på den smala bryggan.', 'ja': '{彼|かれ}は{狭|せま}い{桟橋|さんばし}の{上|うえ}でよろめきました。'}])
fix('s.fallskyddssele.1', defSv='Remmar runt kroppen som man sätter fast i något stabilt, så att man inte faller ner om man tappar balansen.')
fix('s.hjullastare.1', examples=[
 {'sv': 'Hjullastaren fyller lastbilen med sand.', 'ja': 'ホイールローダーがトラックに{砂|すな}を{積|つ}んでいます。'},
 {'sv': 'På natten röjer hjullastarna snö på torget.', 'ja': '{夜|よる}の{間|あいだ}に、ホイールローダーが{広場|ひろば}の{雪|ゆき}を{片付|かたづ}けます。'}],
 explanation={'sv': 'En hjullastare kör på fyra stora hjul och har en skopa framtill som den lyfter med armarna. Den lyfter och flyttar material men gräver inte djupa hål. En grävmaskin har en lång arm och står ofta på band; den används när man ska gräva. På vintern ser man hjullastare som tar bort snö på gator och parkeringar.',
  'ja': 'ホイールローダーは4つの{大|おお}きなタイヤで{走|はし}り、{前|まえ}にあるバケットをアームで{持|も}ち{上|あ}げます。{材料|ざいりょう}を{持|も}ち{上|あ}げて{運|はこ}びますが、{深|ふか}い{穴|あな}は{掘|ほ}りません。ショベルカー（grävmaskin）は{長|なが}いアームを{持|も}ち、たいていキャタピラで{動|うご}き、{掘|ほ}るときに{使|つか}います。{冬|ふゆ}には、{道路|どうろ}や{駐車場|ちゅうしゃじょう}の{雪|ゆき}を{取|と}り{除|のぞ}くホイールローダーが{見|み}られます。'})
fix('s.tippa.2', defSv='Tömma en lastbil eller en vagn genom att luta den del där lasten ligger, så att allt glider ut.')
fix('s.dumper.1', defSv='En kraftig bil med en stor öppen låda bak, som kör jord och sten på ett bygge och kan tippa ut den.')
reading = ('Tunga maskiner och säkert arbete', [
 'På ett stort bygge används många maskiner. De gör det tunga arbetet, men de kan också vara farliga. Därför måste alla som arbetar där veta hur maskinerna fungerar och hur man skyddar sig.',
 'När grunden ska göras måste man först flytta stora mängder jord och sten. En hjullastare har en bred skopa framtill och kan lyfta jord, sand och snö. Den fyller en dumper, en kraftig bil med en stor öppen låda bak. Dumpern kör jorden till en annan del av bygget och tippar den där. Den är byggd för att köra på ojämn och lerig mark.',
 'Tunga delar, som balkar och stora fönster, lyfter man med en kran. En mobilkran sitter på en stor bil och kan köra från plats till plats. Den används när man bara behöver en kran under en kort tid, till exempel för att lyfta upp något på ett tak.',
 'En av de största riskerna på ett bygge är fallrisk, alltså risken att någon faller från en höjd. På ställningar och tak sätter man upp skyddsräcken, och under platser där man arbetar högt upp kan man sätta upp ett skyddsnät som tar emot människor och saker som faller.',
 'Där det inte går att sätta upp räcken måste man ha fallskyddssele. Det är remmar runt kroppen som sitter fast i något stabilt med ett rep. Om man vinglar och tappar balansen faller man inte ner. Ett skyddsräcke skyddar alla på platsen, men en fallskyddssele skyddar bara den som har den på sig.'],
 [ch('q1', 'detail', 'Vad gör en dumper?', ['Den kör jord till en annan del av bygget och tippar den', 'Den lyfter balkar upp på taket', 'Den tar emot människor som faller', 'Den gräver djupa hål'],
     'Dumpern kör jorden till en annan del av bygget och tippar den där.', 'ダンプは{土|つち}を{現場|げんば}のほかの{場所|ばしょ}まで{運|はこ}び、そこで{荷台|にだい}を{傾|かたむ}けて{下|お}ろします。'),
  tf('q2', 'detail', 'En mobilkran sitter på en stor bil.', True,
     'En mobilkran sitter på en stor bil och kan köra från plats till plats.', '{移動式|いどうしき}クレーンは{大|おお}きな{車|くるま}の{上|うえ}についていて、{場所|ばしょ}から{場所|ばしょ}へ{移動|いどう}できます。'),
  ch('q3', 'usage', 'Vilket ord passar? Lastbilen … sanden bakom huset.', ['tippar', 'lyfter', 'vinglar', 'klättrar'],
     'Dumpern kör jorden till en annan del av bygget och tippar den där.', '「tippa」は、{荷台|にだい}を{傾|かたむ}けて{荷|に}を{下|お}ろすことです。'),
  tf('q4', 'inference', 'En fallskyddssele skyddar alla som arbetar på taket.', False,
     'Ett skyddsräcke skyddar alla på platsen, men en fallskyddssele skyddar bara den som har den på sig.', '{安全帯|あんぜんたい}が{守|まも}るのは、それをつけている{人|ひと}だけです。'),
  ch('q5', 'inference', 'När behöver man fallskyddssele?', ['När det inte går att sätta upp räcken', 'När man kör en dumper', 'När man arbetar på marken', 'När det redan finns ett skyddsräcke'],
     'Där det inte går att sätta upp räcken måste man ha fallskyddssele.', '{手|て}すりをつけられない{場所|ばしょ}では、{安全帯|あんぜんたい}をつけなければなりません。')])
conv = ('Ni pratar om maskiner och säkerhet på byggen.',
 ['Vilken maskin på ett bygge skulle du vilja köra?', 'Finns det ett bygge nära där du bor? Vad ser och hör du?',
  'Har du varit rädd för att falla någon gång? Var?', 'Vem tycker du har ansvar för säkerheten på ett bygge?'])
fd(74, 'maskiner-och-skydd-pa-bygget', 'Maskiner och skydd på bygget', '{建設|けんせつ}{現場|げんば}の{機械|きかい}と{安全対策|あんぜんたいさく}',
   'Lär dig beskriva vad de vanligaste maskinerna på ett bygge gör och hur man skyddar sig mot att falla när man arbetar högt upp.',
   '{建設|けんせつ}{現場|げんば}でよく{使|つか}われる{機械|きかい}の{役割|やくわり}と、{高|たか}いところで{働|はたら}くときに{落|お}ちないように{身|み}を{守|まも}る{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['byggteknik', 'maskiner'])

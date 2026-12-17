import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.infartsparkering.1', defSv='En parkering en bit utanför centrum, där man ställer bilen och sedan åker buss eller tåg in till centrum.',
    defJa='{町|まち}の{中心|ちゅうしん}から{少|すこ}し{離|はな}れた{駐車場|ちゅうしゃじょう}。そこに{車|くるま}を{止|と}めて、バスや{電車|でんしゃ}で{中心部|ちゅうしんぶ}へ{行|い}く。')
fix('s.gångfartsområde.1', explanation={'sv': 'I ett gångfartsområde ska bilar och cyklar låta dem som går komma först. Bilar och cyklar får köra, men bara i gångfart, alltså lika långsamt som en människa går. Barn får leka på gatan. Sådana områden finns ofta där folk bor, och skylten visar en bil, ett hus och människor.',
    'ja': '「gångfartsområde」では{歩行者|ほこうしゃ}に{優先権|ゆうせんけん}があります。{車|くるま}や{自転車|じてんしゃ}も{通|とお}れますが、{人|ひと}の{歩|ある}く{速|はや}さでしか{走|はし}れません。{子|こ}どもは{道|みち}で{遊|あそ}んでもかまいません。このような{区域|くいき}は{住宅地|じゅうたくち}によくあり、{標識|ひょうしき}には{車|くるま}・{家|いえ}・{人|ひと}が{描|えが}かれています。'})
fix('s.trängselskatt.1', explanation={'sv': 'Trängselskatt finns i Stockholm sedan 2007 och i Göteborg sedan 2013. Kameror tar bilder av bilarnas nummer, och ägaren får en räkning. Skatten är högst i rusningstrafiken. Tanken är att färre ska ta bilen och att det ska gå lättare för bussar och för dem som måste köra.',
    'ja': '{混雑税|こんざつぜい}は、ストックホルムでは2007{年|ねん}から、ヨーテボリでは2013{年|ねん}からあります。カメラが{車|くるま}のナンバーを{撮影|さつえい}し、{持|も}ち{主|ぬし}に{請求書|せいきゅうしょ}が{届|とど}きます。ラッシュアワーの{税額|ぜいがく}がいちばん{高|たか}くなっています。{車|くるま}を{使|つか}う{人|ひと}を{減|へ}らし、バスやどうしても{車|くるま}が{必要|ひつよう}な{人|ひと}が{通|とお}りやすくなるようにするのが{目的|もくてき}です。'})
fix('s.exploatera.1', explanation={'sv': 'Att exploatera mark betyder att man bygger på den, så att den inte längre är skog, åker eller äng. Ordet är vanligt i planering och i debatter om natur. Exploatera kan också betyda att använda någon på ett orättvist sätt, men här handlar det om mark.',
    'ja': '「exploatera」は、{森|もり}や{畑|はたけ}、{草原|そうげん}だった{土地|とち}に{建物|たてもの}を{建|た}てることです。{都市計画|としけいかく}や{自然|しぜん}についての{議論|ぎろん}でよく{使|つか}われます。「{人|ひと}を{不当|ふとう}に{利用|りよう}する」という{意味|いみ}もありますが、ここでは{土地|とち}について{使|つか}います。'})
fix('s.exploatera.2', defSv='Använda någon på ett orättvist sätt, till exempel låta någon arbeta mycket för lite pengar.',
    defJa='{少|すく}ないお{金|かね}でたくさん{働|はたら}かせるなど、{人|ひと}を{不公平|ふこうへい}なやり{方|かた}で{利用|りよう}する。')
reading = ('En ny stadsdel växer fram', [
 'I många svenska städer behövs fler bostäder. Därför vill kommunerna öka bostadsbyggandet. Ofta handlar det om att exploatera mark som tidigare har varit åker eller skog. Det kan leda till debatt, eftersom en del vill bevara naturen.',
 'Vid en nybyggnation är det byggherren som beställer och betalar bygget och som ansvarar för att reglerna följs. Byggherren kan vara ett bostadsföretag, en privatperson eller kommunen själv. Lägenheter i nyproduktion är ofta dyra, eftersom det kostar mycket att bygga nytt.',
 'När en ny stadsdel planeras måste man också tänka på trafiken. Trafiksäkerheten är viktig, särskilt där barn bor. På de minsta gatorna kan det bli gångfartsområde, där bilar bara får köra lika långsamt som någon går och där barnen får leka på gatan.',
 'Kommunen vill också att färre ska ta bilen. Vid stationen byggs en stor cykelparkering. En bit utanför centrum finns en infartsparkering, där de som bor på landet kan ställa bilen och åka vidare med buss eller tåg.',
 'I Stockholm och Göteborg finns dessutom trängselskatt. Den som kör in i centrum vid vissa tider måste betala, och mest kostar det i rusningstrafiken. Tanken är att det ska bli lättare för bussarna att komma fram.'],
 [ch('q1', 'detail', 'Vem ansvarar för att reglerna följs vid ett bygge?', ['Byggherren', 'Grannarna', 'De som ska bo där', 'Trafikplanerarna'],
     'Vid en nybyggnation är det byggherren som beställer och betalar bygget och som ansvarar för att reglerna följs.', '{規則|きそく}が{守|まも}られるように{責任|せきにん}をもつのは{建築主|けんちくぬし}です。'),
  tf('q2', 'inference', 'Det kan bli debatt när kommunen vill exploatera skog.', True,
     'Det kan leda till debatt, eftersom en del vill bevara naturen.', '{自然|しぜん}を{守|まも}りたい{人|ひと}もいるので、{議論|ぎろん}になることがあります。'),
  ch('q3', 'usage', 'Vad får barnen göra i ett gångfartsområde?', ['Leka på gatan', 'Parkera cykeln var som helst', 'Köra bil', 'Bygga hus'],
     'På de minsta gatorna kan det bli gångfartsområde, där bilar bara får köra lika långsamt som någon går och där barnen får leka på gatan.', '{歩行者|ほこうしゃ}{優先|ゆうせん}{区域|くいき}では、{子|こ}どもは{道|みち}で{遊|あそ}んでもかまいません。'),
  ch('q4', 'detail', 'Vem är infartsparkeringen till för?', ['De som bor på landet och åker vidare med buss eller tåg', 'De som bor i centrum', 'De som cyklar till stationen', 'Byggherren'],
     'En bit utanför centrum finns en infartsparkering, där de som bor på landet kan ställa bilen och åka vidare med buss eller tåg.', '{田舎|いなか}に{住|す}んでいて、そこからバスや{電車|でんしゃ}に{乗|の}り{継|つ}ぐ{人|ひと}のためのものです。'),
  tf('q5', 'detail', 'Trängselskatten kostar lika mycket hela dagen.', False,
     'Den som kör in i centrum vid vissa tider måste betala, och mest kostar det i rusningstrafiken.', '{混雑税|こんざつぜい}はラッシュアワーにいちばん{高|たか}くなります。')])
conv = ('Ni funderar på att flytta till en ny stadsdel och diskuterar vad som är viktigt.',
 ['Skulle du hellre bo i nyproduktion eller i ett äldre hus? Varför?', 'Är det rätt att bygga bostäder där det förut var skog?',
  'Vad tycker du om trängselskatt?', 'Vad gör en stadsdel trygg för barn?'])
fo(220, 'nya-bostader-och-trygg-trafik', 'Nya bostäder och trygg trafik', '{新|あたら}しい{住宅|じゅうたく}と{安全|あんぜん}な{交通|こうつう}',
   'Lär dig beskriva hur en ny stadsdel byggs och hur kommunen planerar trafiken där.',
   '{新|あたら}しい{地区|ちく}がどのように{作|つく}られ、{自治体|じちたい}がそこの{交通|こうつう}をどう{計画|けいかく}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kommun', 'boende', 'trafik'])

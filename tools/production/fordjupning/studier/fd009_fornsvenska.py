import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.språkhistoria.1', explanation={
    'sv': 'Språkhistoria handlar om hur ett språk har sett ut och låtit förr, och varför det ser ut som det gör i dag. Svensk språkhistoria börjar med de gamla tecknen på stenar och slutar med dagens nyord. Man kan läsa en kurs i språkhistoria eller se något som ett viktigt steg i språkhistorien.',
    'ja': '「språkhistoria」は、ある{言語|げんご}が{昔|むかし}どのような{形|かたち}や{音|おと}だったのか、そしてなぜ{今|いま}のような{形|かたち}になったのかを{扱|あつか}います。スウェーデン{語|ご}の{言語史|げんごし}は、{石|いし}に{刻|きざ}まれた{古|ふる}い{文字|もじ}から{始|はじ}まり、{今|いま}の{新語|しんご}まで{続|つづ}きます。「{言語史|げんごし}の{授業|じゅぎょう}を{取|と}る」、「{言語史|げんごし}における{重要|じゅうよう}な{一歩|いっぽ}」のように{使|つか}います。'})
fix('s.språkfamilj.1', explanation={
    'sv': 'En språkfamilj är som ett släktträd för språk: språken i familjen har samma ”förälder”, ett mycket gammalt språk. Svenska hör till den största språkfamiljen i världen, tillsammans med till exempel engelska, tyska och många språk i Iran och Indien. Man säger att två språk i samma familj är släkt med varandra.',
    'ja': '「språkfamilj」は{言語|げんご}の{家系図|かけいず}のようなもので、{同|おな}じ{語族|ごぞく}の{言語|げんご}には{共通|きょうつう}の「{親|おや}」、つまりとても{古|ふる}い{言語|げんご}があります。スウェーデン{語|ご}は、{英語|えいご}やドイツ{語|ご}、イランやインドの{多|おお}くの{言語|げんご}とともに、{世界|せかい}で{最|もっと}も{大|おお}きな{語族|ごぞく}に{属|ぞく}しています。{同|おな}じ{語族|ごぞく}の{二|ふた}つの{言語|げんご}は「{親戚|しんせき}どうし」だと{言|い}います。'})

reading = ('Kenji och svenskans rötter', [
 'Kenji läser svenska på en kurs för vuxna. I dag börjar hans lärare Karin en ny del av kursen: svensk språkhistoria. – Varför ska vi lära oss gammal svenska? frågar Kenji. – För att språkhistorien förklarar mycket av dagens svenska, svarar Karin.',
 'Karin visar en karta över Europas språk. Svenska hör till en stor språkfamilj med språk från Island till Indien. Det är ett germanskt språk, precis som tyska och engelska. De nordiska språken är nära släkt med varandra. – Japanskan härstammar inte från samma språk, säger Kenji. – Nej, japanskan har en helt egen historia, svarar Karin.',
 'På vikingatiden talade man fornnordiska i hela Norden. Ibland ristade man runor i sten, ofta till minne av en död släkting. Det finns mer än 2 000 runstenar i Sverige, och de flesta är från 1000-talet.',
 'Man kan se runstenarna som tidens medier. De stod vid vägar där många gick förbi, och de berättade om män och kvinnor som var kända i området, alltså en sorts offentliga personer. Men det fanns ingen skvallerpress: stenarna säger nästan aldrig något om människornas privatliv.',
 'Svenskan under medeltiden kallas fornsvenska. Då skrev man de första lagarna på svenska, landskapslagarna. Den äldsta handskriften med en sådan lag är Västgötalagen från slutet av 1200-talet. Fornsvenskan hade fler former av varje ord än dagens svenska, och orden hade många olika ändelser.',
 'Karin läser en mening på fornsvenska högt. Den låter mycket gammal, men Kenji känner igen några ord. – De flesta av de gamla ändelserna har försvunnit, säger Karin. Språket förändras hela tiden. – Precis som japanskan, säger Kenji. Min farfar använder ord som jag aldrig säger.',
 ], [
  ch('q1', 'detail', 'Vilka språk är germanska, enligt Karin?', ['Svenska, tyska och engelska', 'Bara svenska och japanska', 'Alla språk i Europa', 'Bara gamla språk'],
     'Det är ett germanskt språk, precis som tyska och engelska.', 'スウェーデン{語|ご}、ドイツ{語|ご}、{英語|えいご}がゲルマン{語派|ごは}の{言語|げんご}です。'),
  ch('q2', 'detail', 'Vilket språk talade man i Norden på vikingatiden?', ['Fornnordiska', 'Fornsvenska', 'Engelska', 'Tyska'],
     'På vikingatiden talade man fornnordiska i hela Norden.', 'ヴァイキング{時代|じだい}には{古|こ}ノルド{語|ご}が{話|はな}されていました。'),
  tf('q3', 'detail', 'De flesta runstenar i Sverige är från 1000-talet.', True,
     'Det finns mer än 2 000 runstenar i Sverige, och de flesta är från 1000-talet.', 'ほとんどのルーン{石碑|せきひ}は1000{年代|ねんだい}のものです。'),
  ch('q4', 'usage', 'Vad menar Karin med att svenska hör till en stor språkfamilj?', ['Svenska har utvecklats ur samma gamla språk som många andra språk', 'Svenska talas av många familjer', 'Svenska är det äldsta språket i Europa', 'Svenska har många ord för släktingar'],
     'Svenska hör till en stor språkfamilj med språk från Island till Indien.', 'スウェーデン{語|ご}は、アイスランドからインドまでの{多|おお}くの{言語|げんご}と{同|おな}じ{古|ふる}い{言語|げんご}から{発展|はってん}したという{意味|いみ}です。'),
  tf('q5', 'inference', 'Enligt Karin är svenskan i dag likadan som på medeltiden.', False,
     'Språket förändras hela tiden.', 'カーリンは「{言語|げんご}はいつも{変化|へんか}している」と{言|い}っています。'),
 ])
conv = ('Ni pratar om ert eget språks historia och om gamla ord.',
 ['Vilken språkfamilj hör ditt modersmål till?', 'Finns det gamla texter på ditt språk som är svåra att läsa i dag?', 'Känner du till några ord som har dött ut?', 'Vilka ord använder dina föräldrar eller far- och morföräldrar som du inte säger?'])
fd(9, 'fornsvenska', 'Fornsvenska', '{古|こ}スウェーデン{語|ご}',
   'Lär dig förklara hur svenskan har utvecklats från vikingatidens runor till medeltidens fornsvenska och hur språk är släkt med varandra.',
   'スウェーデン{語|ご}がヴァイキング{時代|じだい}のルーン{文字|もじ}から{中世|ちゅうせい}の{古|こ}スウェーデン{語|ご}へとどう{発展|はってん}したか、また{言語|げんご}どうしがどのように{親戚関係|しんせきかんけい}にあるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['språk', 'språkhistoria'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.porös.1', explanation={
 'sv': 'Något som är poröst har många små hål eller mellanrum, ofta så små att man inte ser dem. Därför kan vatten komma in. Sandsten, tegel och vissa sorters bröd är porösa. Motsatsen är tät.',
 'ja': '「porös」なものには、{目|め}に{見|み}えないほど{小|ちい}さな{穴|あな}やすき{間|ま}がたくさんあります。そのため{水|みず}が{入|はい}りこみます。{砂岩|さがん}やれんが、ある{種|しゅ}のパンは{多孔質|たこうしつ}です。{反対|はんたい}は「tät」です。'})
fix('s.gnejs.1', explanation={
 'sv': 'Gnejs är en av de vanligaste bergarterna i Sverige. Den har ofta varit granit, men högt tryck har ordnat kornen i ljusa och mörka band. Därför ser gnejs ut att ha ränder, och ibland är den veckad.',
 'ja': '「gnejs（{片麻岩|へんまがん}）」は、スウェーデンでもっとも{多|おお}い{岩石|がんせき}の{一|ひと}つです。もとは{花崗岩|かこうがん}だったことが{多|おお}く、{高|たか}い{圧力|あつりょく}で{粒|つぶ}が{明|あか}るい{縞|しま}と{暗|くら}い{縞|しま}に{並|なら}びました。そのため{縞模様|しまもよう}に{見|み}え、{褶曲|しゅうきょく}していることもあります。'})
reading = ('Stenar som har förändrats', [
 'Sedimentära bergarter bildas av små delar som har samlats i lager. Ett konglomerat består av runda stenar som sitter fast i sand eller lera. Stenarna har blivit runda av vatten i en flod eller på en strand. Sandsten är ofta porös, alltså full av små hål, så att vatten kan komma in i den. Förr gjorde man slipstenar av sandsten för att göra knivar och yxor vassa.',
 'Kalksten bildas ofta av skal och koraller som har samlats på havets botten. Även kol har bildats i lager. Det kommer från växter som levde i stora skogar för hundratals miljoner år sedan. Förr eldade man med kol i fabriker och hus.',
 'Djupt nere i jorden är det mycket hett, och trycket är högt. Där kan en bergart förändras, utan att smälta. Den blir då en metamorf bergart. Kalksten blir till exempel marmor, och lera kan bli skiffer.',
 'Gnejs är en av de vanligaste bergarterna i Sverige. Den har ofta varit granit, men det höga trycket har ordnat kornen i ljusa och mörka band. Ibland är banden veckade, som om någon hade tryckt ihop en duk på ett bord.',
 'Skiffer är lätt att klyva i tunna, platta skivor. Därför har man länge lagt skiffer på tak och golv. Ett tak av skiffer kan hålla i mer än hundra år.'],
 [ch('q1', 'detail', 'Hur har stenarna i ett konglomerat blivit runda?', ['Av vatten i en flod eller på en strand', 'Av stark hetta', 'Av människor med verktyg', 'Av vinden i öknen'],
     'Stenarna har blivit runda av vatten i en flod eller på en strand.', '{礫岩|れきがん}の{石|いし}は、{川|かわ}や{浜辺|はまべ}の{水|みず}で{丸|まる}くなりました。'),
  ch('q2', 'usage', 'Vilket ord beskriver en sten med många små hål?', ['Porös', 'Veckad', 'Metamorf', 'Blank'],
     'Sandsten är ofta porös, alltså full av små hål, så att vatten kan komma in i den.', '{小|ちい}さな{穴|あな}がたくさんある{石|いし}は「porös（{多孔質|たこうしつ}の）」と{言|い}います。'),
  tf('q3', 'detail', 'En metamorf bergart har först smält och sedan stelnat igen.', False,
     'Där kan en bergart förändras, utan att smälta.', '{変成岩|へんせいがん}は、{溶|と}けずに{形|かたち}を{変|か}えた{岩石|がんせき}です。'),
  tf('q4', 'inference', 'Gnejs kan en gång ha varit granit.', True,
     'Den har ofta varit granit, men det höga trycket har ordnat kornen i ljusa och mörka band.', '{片麻岩|へんまがん}は、もとは{花崗岩|かこうがん}だったことが{多|おお}いです。'),
  ch('q5', 'inference', 'Varför använder man skiffer på tak?', ['Den kan klyvas i tunna, platta skivor', 'Den är porös', 'Man kan elda med den', 'Den är full av koraller'],
     'Därför har man länge lagt skiffer på tak och golv.', 'スレートは{薄|うす}く{平|たい}らな{板|いた}に{割|わ}れるので、{屋根|やね}や{床|ゆか}に{使|つか}われてきました。')])
conv = ('Ni pratar om stenar i naturen och i hus.',
 ['Har du sett ett tak av skiffer eller ett golv av sten? Var?', 'Har du sett koraller i havet eller på ett museum?',
  'Vad tycker du om att man förr eldade med kol?', 'Hur gör du dina knivar vassa hemma?'])
fd(121, 'metamorfa-bergarter', 'Metamorfa bergarter', '{変成岩|へんせいがん}',
   'Lär dig förklara hur bergarter bildas i lager och hur hetta och högt tryck kan förändra dem, och känna igen några vanliga stenar.',
   '{岩石|がんせき}が{層|そう}になってどのようにできるか、{熱|ねつ}と{高|たか}い{圧力|あつりょく}がそれをどう{変|か}えるかを{説明|せつめい}し、よく{見|み}られる{石|いし}を{見分|みわ}けられるようになります。',
   'B2', reading, conv, tags=['natur', 'geologi', 'bergarter'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.natriumklorid.1', explanation={'sv': 'Natriumklorid är det som vi i vardagen kallar salt eller koksalt. Det består av positiva joner av en metall och negativa joner av klor som sitter i ett ordnat mönster. Det finns också i havsvatten, och man kan få fram det genom att värma havsvatten tills allt vatten har försvunnit.',
 'ja': '「natriumklorid（{塩化|えんか}ナトリウム）」は、ふだん「salt」や「koksalt（{食塩|しょくえん}）」と{呼|よ}んでいるものです。プラスのナトリウムイオンとマイナスの{塩化物|えんかぶつ}イオンが、{規則正|きそくただ}しく{並|なら}んでできています。{海水|かいすい}にも{含|ふく}まれていて、{海水|かいすい}を{温|あたた}めて{水|みず}をすっかりなくすと{取|と}り{出|だ}せます。'})
fix('s.kristall.2', defSv='Ett tungt och klart glas som ofta är slipat så att det skiner i ljuset.',
 defJa='{重|おも}くて{透明|とうめい}な、よくカットされて{光|ひかり}を{受|う}けると{輝|かがや}くガラス。')
fix('s.gitter.1', examples=[
 {'sv': 'I ett saltkorn sitter jonerna i ett gitter.', 'ja': '{塩|しお}の{粒|つぶ}では、イオンが{格子|こうし}の{形|かたち}に{並|なら}んでいます。'},
 {'sv': 'I ett gitter kommer samma mönster igen åt alla håll.', 'ja': '{格子|こうし}では、{同|おな}じ{模様|もよう}があらゆる{方向|ほうこう}にくり{返|かえ}し{現|あらわ}れます。'}],
 explanation={'sv': 'Ett gitter är ett mönster som kommer igen om och om igen, som rutorna i ett rutat papper men åt alla håll. I natriumklorid sitter det varannan gång en positiv och en negativ jon. Därför får saltkorn ofta formen av små kuber.',
  'ja': '「gitter（{格子|こうし}）」は、{方眼紙|ほうがんし}のマス{目|め}のように、あらゆる{方向|ほうこう}に{何度|なんど}もくり{返|かえ}される{模様|もよう}です。{塩化|えんか}ナトリウムでは、ナトリウムイオンと{塩化物|えんかぶつ}イオンが{交互|こうご}に{並|なら}んでいます。そのため、{塩|しお}の{粒|つぶ}は{小|ちい}さな{立方体|りっぽうたい}の{形|かたち}になることが{多|おお}いのです。'})
reading = ('Joner som håller ihop', [
 'En atom har lika många protoner som elektroner, och därför är den inte laddad. Men atomer kan lämna ifrån sig eller ta emot elektroner. Då blir de laddade och kallas joner.',
 'En atom som lämnar ifrån sig en elektron får fler protoner än elektroner. Den blir en positiv jon. Metaller, som natrium och järn, bildar ofta positiva joner. En atom som tar emot en elektron blir i stället en negativ jon. Det gör ofta ämnen som inte är metaller, till exempel klor och fluor.',
 'Positiva och negativa joner dras till varandra, eftersom de har olika laddning. Det kallas jonbindning. Ett välkänt exempel är natriumklorid, alltså vanligt salt. I saltet sitter positiva joner av natrium och negativa joner av klor varannan gång i ett gitter, ett ordnat mönster åt alla håll. Därför bildar salt små kristaller som ser ut som kuber.',
 'Jonbindningar är starka. Det krävs mycket energi för att skilja jonerna från varandra. Därför har salt en hög smältpunkt, ungefär 800 grader. I en vanlig kastrull smälter saltet aldrig.',
 'Joner finns också i badrummet. I tandkräm finns ofta fluorid, en negativ jon av fluor. Fluorid gör tänderna starkare och skyddar dem mot hål.'],
 [ch('q1', 'detail', 'Vad händer med en atom som lämnar ifrån sig en elektron?', ['Den blir en positiv jon', 'Den blir en negativ jon', 'Den blir en ädelgas', 'Den får fler elektroner'],
     'Den blir en positiv jon.', '{電子|でんし}を{手放|てばな}した{原子|げんし}は{陽|よう}イオンになります。'),
  ch('q2', 'usage', 'Varför dras positiva och negativa joner till varandra?', ['De har olika laddning', 'De har samma laddning', 'De är metaller', 'De är kristaller'],
     'Positiva och negativa joner dras till varandra, eftersom de har olika laddning.', '{陽|よう}イオンと{陰|いん}イオンは{電荷|でんか}が{違|ちが}うので、{引|ひ}き{合|あ}います。'),
  tf('q3', 'detail', 'Salt smälter lätt i en vanlig kastrull.', False,
     'I en vanlig kastrull smälter saltet aldrig.', '{塩|しお}の{融点|ゆうてん}は{約|やく}800{度|ど}なので、ふつうの{鍋|なべ}では{溶|と}けません。'),
  tf('q4', 'inference', 'Fluorid har fler elektroner än protoner.', True,
     'I tandkräm finns ofta fluorid, en negativ jon av fluor.', 'フッ{化物|かぶつ}イオンは{陰|いん}イオンなので、{陽子|ようし}より{電子|でんし}が{多|おお}いです。'),
  ch('q5', 'detail', 'Varför ser saltkorn ut som små kuber?', ['Jonerna sitter i ett ordnat mönster', 'Salt är en metall', 'Salt har en låg smältpunkt', 'Salt innehåller fluorid'],
     'Därför bildar salt små kristaller som ser ut som kuber.', 'イオンが{格子|こうし}の{形|かたち}に{規則正|きそくただ}しく{並|なら}んでいるので、{塩|しお}は{立方体|りっぽうたい}のような{結晶|けっしょう}になります。')])
conv = ('Ni pratar om kemi i köket och i badrummet.',
 ['Vilka sorters salt har du hemma?', 'Har du tittat på saltkorn eller andra kristaller på nära håll?',
  'Använder du tandkräm med fluor? Är det vanligt i Japan också?', 'Vilka andra ämnen med joner känner du till från vardagen?'])
fo(160, 'joner-och-jonbindning', 'Joner och jonbindning', 'イオンとイオン{結合|けつごう}',
   'Lär dig förklara hur atomer blir positiva eller negativa joner och varför salt bildar kristaller med hög smältpunkt.',
   '{原子|げんし}がどのように{陽|よう}イオンや{陰|いん}イオンになるか、そしてなぜ{塩|しお}が{融点|ゆうてん}の{高|たか}い{結晶|けっしょう}をつくるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'joner'])

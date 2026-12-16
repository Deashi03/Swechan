import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.bygglov.1', explanation={'sv': 'För att bygga ett hus, bygga till eller ibland bara ändra fasaden behöver man oftast bygglov. Man ansöker hos kommunen, och en tjänsteman eller en grupp politiker i kommunen beslutar. Det nya ska följa detaljplanen.',
    'ja': '{家|いえ}を{建|た}てる、{増築|ぞうちく}する、ときには{外観|がいかん}を{変|か}えるだけでも、たいてい「bygglov」が{必要|ひつよう}です。{自治体|じちたい}に{申請|しんせい}し、{職員|しょくいん}か{自治体|じちたい}の{政治家|せいじか}のグループが{決定|けってい}します。{新|あたら}しい{建物|たてもの}は{地区|ちく}{詳細|しょうさい}{計画|けいかく}に{従|したが}わなければなりません。'})
fix('s.byggnadsnämnd.1', defSv='Den grupp av politiker i en kommun som beslutar om vad och var man får bygga.',
    defJa='{何|なに}をどこに{建|た}ててよいかを{決|き}める、{自治体|じちたい}の{政治家|せいじか}のグループ（{委員会|いいんかい}）。')
reading = ('Från plan till bygglov', [
 'I Sverige är det kommunen som bestämmer hur marken får användas. Varje kommun har en översiktsplan som visar hur hela kommunen ska växa, till exempel var det ska finnas bostäder, vägar och natur. Översiktsplanen ger riktningen, men den är inte bindande.',
 'För ett mindre område gör kommunen en detaljplan. Den visar var hus, gator och parker får ligga, och ofta också den högsta tillåtna byggnadshöjden. Innan planen antas har kommunen ett samråd, där invånare och andra som berörs kan lämna synpunkter.',
 'Den som vill bygga ett nytt hus eller göra en tillbyggnad behöver oftast bygglov. Man skickar en ansökan med ritningar till stadsbyggnadskontoret. Där kontrollerar tjänstemän att bygget följer detaljplanen. Enkla ärenden beslutar tjänstemännen själva, men svåra frågor går till byggnadsnämnden.',
 'Om en tillbyggnad blir högre än planen tillåter kan det ändå bli ett ja, men då måste grannarna först få säga vad de tycker. Den som inte är nöjd med beslutet kan överklaga det.',
 'Vissa små hus får man bygga utan bygglov. Länge talade man om friggebodar, som fick vara högst 15 kvadratmeter, och sedan 2014 om attefallshus, som får vara större. Båda orden kommer från namnen på de ministrar som skrev reglerna. Orden står inte längre i lagen, men många använder dem fortfarande.'],
 [ch('q1', 'detail', 'Vad gäller för översiktsplanen?', ['Den är inte bindande', 'Den gäller bara en tomt', 'Den måste följas exakt', 'Den görs av staten'],
     'Översiktsplanen ger riktningen, men den är inte bindande.', '{総合|そうごう}{計画|けいかく}は{方向|ほうこう}を{示|しめ}すだけで、{拘束力|こうそくりょく}はありません。'),
  tf('q2', 'detail', 'Invånarna kan lämna synpunkter på en detaljplan innan den antas.', True,
     'Innan planen antas har kommunen ett samråd, där invånare och andra som berörs kan lämna synpunkter.', '{計画|けいかく}が{決|き}まる{前|まえ}に{説明会|せつめいかい}があり、{住民|じゅうみん}は{意見|いけん}を{出|だ}せます。'),
  ch('q3', 'usage', 'Vart skickar man en ansökan om bygglov med ritningar?', ['Till stadsbyggnadskontoret', 'Till riksdagen', 'Till grannarna', 'Till översiktsplanen'],
     'Man skickar en ansökan med ritningar till stadsbyggnadskontoret.', '{建築許可|けんちくきょか}の{申請|しんせい}は{都市計画局|としけいかくきょく}に{送|おく}ります。'),
  tf('q4', 'inference', 'Byggnadsnämnden tar ställning till alla ansökningar om bygglov.', False,
     'Enkla ärenden beslutar tjänstemännen själva, men svåra frågor går till byggnadsnämnden.', '{簡単|かんたん}な{案件|あんけん}は{職員|しょくいん}が{決|き}めるので、すべてが{委員会|いいんかい}に{行|い}くわけではありません。'),
  ch('q5', 'inference', 'Varför heter de små husen friggebod och attefallshus?', ['Orden kommer från namnen på ministrar', 'Orden kommer från två städer', 'Det är namnen på två byggföretag', 'Lagen kallar dem så i dag'],
     'Båda orden kommer från namnen på de ministrar som skrev reglerna.', 'どちらの{言葉|ことば}も、{規則|きそく}を{作|つく}った{大臣|だいじん}の{名前|なまえ}から{来|き}ています。')])
conv = ('Din vän vill bygga ett litet hus i trädgården och frågar dig hur man gör.',
 ['Vad ska vännen göra först?', 'Är det bra att grannarna får säga vad de tycker om ett bygge? Varför?',
  'Hur bestäms det i ditt land vad man får bygga?', 'Skulle du vilja bo i ett litet hus på 30 kvadratmeter?'])
fo(88, 'detaljplan-och-bygglov', 'Detaljplan och bygglov', '{地区|ちく}{詳細|しょうさい}{計画|けいかく}と{建築|けんちく}{許可|きょか}',
   'Lär dig förklara hur kommunen planerar marken och vad som krävs för att få bygga.',
   '{自治体|じちたい}が{土地|とち}の{使|つか}い{方|かた}をどう{計画|けいかく}し、{建物|たてもの}を{建|た}てるには{何|なに}が{必要|ひつよう}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kommun', 'boende'])

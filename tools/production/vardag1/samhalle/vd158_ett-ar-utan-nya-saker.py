import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.avvägning.1', defSv='När man jämför det som är bra och det som är dåligt med olika val för att bestämma sig.',
    examples=[{'sv': 'Det är en avvägning mellan pris och hur länge saken håller.', 'ja': '{値段|ねだん}と、どれくらい{長持|ながも}ちするかの{兼|か}ね{合|あ}いです。'},
              {'sv': 'Vi måste göra en avvägning: en ny bil eller en lång resa.', 'ja': '{新|あたら}しい{車|くるま}か{長|なが}い{旅行|りょこう}か、よく{考|かんが}えて{決|き}めなければなりません。'}])
fix('s.hushålla.1', examples=[{'sv': 'Vi måste hushålla med pengarna den här månaden.', 'ja': '{今月|こんげつ}はお{金|かね}をやりくりしなければなりません。'},
              {'sv': 'När vi var ute i skogen fick vi hushålla med vattnet.', 'ja': '{森|もり}にいたとき、{水|みず}を{大切|たいせつ}に{使|つか}わなければなりませんでした。'}])
fix('s.levnadsstandard.1', explanation={
    'sv': 'Levnadsstandard handlar om hur bra människor har det när det gäller pengar och saker: bostad, mat, saker och möjligheter att resa. Man kan säga att levnadsstandarden har gått upp eller ner, eller att någon har en hög eller låg levnadsstandard.',
    'ja': '「levnadsstandard」は、{住居|じゅうきょ}、{食|た}べ{物|もの}、{持|も}ち{物|もの}、{旅行|りょこう}できるかどうかなど、お{金|かね}や{物|もの}の{面|めん}でどれだけ{豊|ゆた}かかということです。「{生活水準|せいかつすいじゅん}が{上|あ}がった・{下|さ}がった」「{生活水準|せいかつすいじゅん}が{高|たか}い・{低|ひく}い」のように{言|い}います。'})
reading = ('Mitt år med köpstopp', [
 'Förra januari bestämde jag mig för att ha köpstopp i ett år. Jag heter Daniel och är 35 år. Jag hade märkt att jag köpte saker varje vecka, fast jag inte behövde dem. Jag ville konsumera mindre, både för miljön och för min egen ekonomi.',
 'Reglerna var enkla. Mat och andra nödvändigheter fick jag köpa. Om något gick sönder skulle jag först försöka laga det. Om det inte gick, skulle jag köpa begagnat. Så fick jag till exempel en bra cykel för en tredjedel av priset.',
 'Det svåraste var att inte köpa nya kläder. Ibland stod jag i en butik och gjorde en avvägning: behöver jag verkligen den här tröjan? Nästan alltid var svaret nej. Jag lärde mig att hushålla med det jag redan hade.',
 'Ett köpstopp betyder inte att man aldrig ska ha roligt. Man måste unna sig något ibland. En gång i månaden åt jag middag med vänner på en restaurang. Eftersom jag köpte så lite annat fanns det ekonomiskt utrymme för det.',
 'Efter ett år hade jag sparat mycket pengar. Min levnadsstandard blev inte sämre, tvärtom. Jag har mer tid och mindre saker att ta hand om. Nu tänker jag mer på min konsumtion, även när köpstoppet är slut.'],
 [ch('q1', 'detail', 'Varför bestämde sig Daniel för att ha köpstopp?', ['Han ville konsumera mindre', 'Han hade förlorat sitt jobb', 'Han skulle flytta', 'Hans vänner bad honom'],
     'Jag ville konsumera mindre, både för miljön och för min egen ekonomi.', '{環境|かんきょう}のためにも{自分|じぶん}の{家計|かけい}のためにも、{消費|しょうひ}を{減|へ}らしたかったからです。'),
  ch('q2', 'detail', 'Vad gjorde Daniel om något gick sönder?', ['Han försökte först laga det', 'Han köpte en ny sak direkt', 'Han slängde det', 'Han frågade sina vänner'],
     'Om något gick sönder skulle jag först försöka laga det.', '{壊|こわ}れたら、まず{直|なお}してみることにしていました。'),
  tf('q3', 'usage', 'Daniels cykel var helt ny.', False,
     'Om det inte gick, skulle jag köpa begagnat.', 'ダニエルは{中古|ちゅうこ}の{自転車|じてんしゃ}を、{値段|ねだん}の3{分|ぶん}の1で{買|か}いました。'),
  ch('q4', 'inference', 'Varför kunde Daniel äta middag med vänner varje månad?', ['Han köpte så lite annat', 'Vännerna betalade', 'Han fick mer lön', 'Middagen var gratis'],
     'Eftersom jag köpte så lite annat fanns det ekonomiskt utrymme för det.', 'ほかのものをほとんど{買|か}わなかったので、そのためのお{金|かね}の{余裕|よゆう}がありました。'),
  tf('q5', 'inference', 'Daniel tycker att han har det sämre efter köpstoppet.', False,
     'Min levnadsstandard blev inte sämre, tvärtom.', 'ダニエルの{生活水準|せいかつすいじゅん}は{下|さ}がらず、むしろよくなったと{感|かん}じています。')])
conv = ('Ni pratar om att köpa saker och om att spara.',
 ['Skulle du kunna ha köpstopp i ett år? På vad?', 'Vad är en nödvändighet för dig, och vad är inte det?',
  'Köper du begagnat? Vad brukar du köpa?', 'Hur brukar du unna dig något när du har haft en lång vecka?'])
vd(158, 'ett-ar-utan-nya-saker', 'Ett år utan nya saker', '{新|あたら}しい{物|もの}を{買|か}わない{一年|いちねん}',
   'Lär dig prata om vad du verkligen behöver, hur du väljer när pengarna inte räcker till allt och hur du kan köpa mindre.',
   '{本当|ほんとう}に{必要|ひつよう}なものは{何|なに}か、お{金|かね}が{全部|ぜんぶ}には{足|た}りないときにどう{選|えら}ぶか、どうすれば{買|か}う{量|りょう}を{減|へ}らせるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['samhälle', 'ekonomi', 'konsumtion'])

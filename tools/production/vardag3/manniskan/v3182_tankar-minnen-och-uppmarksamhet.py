import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ändra-sig.1', explanation={
    'sv': 'Ändra sig betyder att man byter åsikt eller beslut. Den som ändrar sig hela tiden har svårt att bestämma sig, och det kan göra andra irriterade.',
    'ja': '「ändra sig」は、{意見|いけん}や{決定|けってい}を{変|か}えることです。いつも{気|き}が{変|か}わる{人|ひと}はなかなか{決|き}められず、まわりの{人|ひと}をいらいらさせることもあります。'})
reading = ('Kvällen före provet', [
 'Det är kvällen före Hiroshis stora prov i svenska. Han sitter vid köksbordet och biter på naglarna. Han har försökt plugga i flera timmar, men han kan inte vara fokuserad. Tankarna flyger hela tiden iväg.',
 'Hans rumskamrat Jonas kommer in och börjar prata om sina planer. Han ska starta ett företag, köpa ett hus vid havet och resa jorden runt. – Du bygger luftslott igen, säger Hiroshi. Jag måste plugga nu.',
 'Jonas blir sur. – Det var okänsligt sagt, säger han. Hiroshi ber om ursäkt. Han förstår att han var trött och stressad.',
 'Hiroshi tittar på en bild från sin första vecka i Sverige. Den är en erinran om hur lite svenska han kunde då. Han får återuppleva hur svårt allt var. Nu klarar han nästan allt. Det ger honom nytt mod.',
 'Han hade tänkt plugga hela natten, men han ändrar sig och går och lägger sig. På morgonen dricker han kaffe och känner sig skärpt. Skolan har beslutat att alla mobiler ska ligga i en låda under provet, så han kan inte titta på den. Han är vaksam på varje fråga och läser noga.',
 ], [
  ch('q1', 'detail', 'Vad gör Hiroshi när han sitter vid köksbordet?', ['Han biter på naglarna.', 'Han lagar mat.', 'Han ringer Jonas.', 'Han tittar på tv.'],
     'Han sitter vid köksbordet och biter på naglarna.', '{台所|だいどころ}のテーブルで{爪|つめ}を{噛|か}んでいます。'),
  ch('q2', 'usage', 'Vad menar Hiroshi med att Jonas bygger luftslott?', ['Jonas har planer som inte kan bli verklighet.', 'Jonas bygger ett nytt hus.', 'Jonas pratar för högt.', 'Jonas ska bli byggare.'],
     '– Du bygger luftslott igen, säger Hiroshi.', '「bygga luftslott」は、{実現|じつげん}できない{大|おお}きな{夢|ゆめ}を{思|おも}い{描|えが}くことです。'),
  tf('q3', 'detail', 'Hiroshi pluggar hela natten.', False,
     'Han hade tänkt plugga hela natten, men han ändrar sig och går och lägger sig.', '{気|き}が{変|か}わって、{寝|ね}ることにしました。'),
  tf('q4', 'inference', 'Bilden får Hiroshi att se att han har blivit bättre på svenska.', True,
     'Nu klarar han nästan allt.', '{昔|むかし}の{写真|しゃしん}を{見|み}て、{今|いま}はほとんど{何|なん}でもできるようになったと{気|き}づきました。'),
  ch('q5', 'detail', 'Vad har skolan beslutat?', ['Att alla mobiler ska ligga i en låda', 'Att provet ska vara på kvällen', 'Att eleverna får dricka kaffe', 'Att provet blir lättare'],
     'Skolan har beslutat att alla mobiler ska ligga i en låda under provet, så han kan inte titta på den.', '{試験中|しけんちゅう}は{携帯|けいたい}を{全部|ぜんぶ}{箱|はこ}に{入|い}れることに{決|き}まりました。'),
 ])
conv = ('Ni pratar om tankar, minnen och om att koncentrera sig.',
 ['Vad gör du när du har svårt att vara fokuserad?', 'Har du någon ovana när du är nervös?', 'Vilken sak är en fin erinran om något för dig?', 'Bygger du ibland luftslott? Om vad?'])
v3(182, 'tankar-minnen-och-uppmarksamhet', 'Tankar, minnen och uppmärksamhet', '{考|かんが}え、{思|おも}い{出|で}、{注意|ちゅうい}',
   'Lär dig beskriva hur du tänker och koncentrerar dig, berätta om minnen som kommer tillbaka och prata om beslut som man ändrar.',
   '{考|かんが}え{方|かた}や{集中|しゅうちゅう}のしかたを{表|あらわ}し、よみがえる{思|おも}い{出|で}について{話|はな}し、{変|か}わる{決定|けってい}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['tankar', 'minnen', 'människan'])

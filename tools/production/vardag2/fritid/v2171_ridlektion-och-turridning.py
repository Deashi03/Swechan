import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ponny.1', defSv='En liten sorts häst som ofta är lugn och passar för barn och nybörjare.',
    defJa='{小|ちい}さな{種類|しゅるい}の{馬|うま}。おとなしいことが{多|おお}く、{子|こ}どもや{初心者|しょしんしゃ}に{向|む}いている。')
fix('s.galopp.2', defSv='Tävlingar där hästar springer i galopp med en person på ryggen.',
    defJa='{人|ひと}を{背中|せなか}に{乗|の}せた{馬|うま}が{駆歩|かけあし}で{走|はし}る{競走|きょうそう}。')

reading = ('På hästryggen', [
 'Yuki har aldrig ridit förut. I september bokar hon en lektion för nybörjare på en ridskola. Där får hon låna en hjälm. – Hjälm har alla på sig när de rider, säger instruktören Lena.',
 'I stallet står hästar och ponnyer. – Säg något till hästen innan du går fram, så att den vet att du kommer, säger Lena. Yuki får borsta en lugn häst som heter Silver. Sedan lägger Lena på sadeln.',
 'Yuki sitter upp från hästens vänstra sida. Först rider de i skritt runt banan. Sedan prövar de trav, och Yuki studsar upp och ner i sadeln. Galopp får hon vänta med till en annan gång.',
 'Helgen efter följer Yuki med Anna på en turridning i skogen. Guiden rider först, och de andra kommer efter på rad. – Vi rider aldrig i galopp hem mot stallet, säger guiden. Då vill hästarna bara springa fort.',
 'Efter tre timmar stannar de och ger hästarna vatten. Yuki har ont i benen och i ryggen, men hon ler. – Nästa gång vill jag prova galopp, säger hon.',
 ], [
  ch('q1', 'detail', 'Vad får Yuki låna på ridskolan?', ['En hjälm', 'En häst att ta hem', 'Ett par skor', 'En sadel till cykeln'],
     'Där får hon låna en hjälm.', '{乗馬|じょうば}クラブでヘルメットを{借|か}ります。'),
  ch('q2', 'detail', 'Vad ska man göra innan man går fram till en häst?', ['Säga något till den', 'Springa fram snabbt', 'Ge den mat', 'Sitta upp direkt'],
     '– Säg något till hästen innan du går fram, så att den vet att du kommer, säger Lena.', '{近|ちか}づく{前|まえ}に、{馬|うま}に{声|こえ}をかけます。'),
  ch('q3', 'usage', 'Hur rider Yuki på lektionen?', ['Först i skritt och sedan i trav', 'Bara i galopp', 'Först i galopp och sedan i trav', 'I skritt, trav och galopp'],
     'Först rider de i skritt runt banan.', '{最初|さいしょ}は{常歩|なみあし}、そのあと{速歩|はやあし}で{乗|の}ります。{駆歩|かけあし}はまだです。'),
  tf('q4', 'detail', 'På turridningen rider guiden sist.', False,
     'Guiden rider först, och de andra kommer efter på rad.', 'ガイドが{先頭|せんとう}を{行|い}きます。'),
  tf('q5', 'inference', 'Yuki tyckte om turridningen.', True,
     'Yuki har ont i benen och i ryggen, men hon ler.', '{体|からだ}は{痛|いた}いけれど、ユキは{笑顔|えがお}で、また{乗|の}りたいと{言|い}っています。'),
 ])
conv = ('Ni pratar om hästar och om att rida.',
 ['Har du ridit någon gång? Hur kändes det?', 'Vad tror du är svårast för en nybörjare: att sitta upp, trav eller galopp?', 'Skulle du vilja göra en turridning? Var i så fall?', 'Är hästar vanliga i ditt land? Vad används de till?'])
v2(171, 'ridlektion-och-turridning', 'Ridlektion och turridning', '{乗馬|じょうば}レッスンとトレッキング',
   'Lär dig berätta om en första ridlektion och en tur i skogen: hur man går fram till en häst, sitter upp och rider i olika tempo.',
   '{初|はじ}めての{乗馬|じょうば}レッスンと{森|もり}でのトレッキングについて、{馬|うま}への{近|ちか}づき{方|かた}、{乗|の}り{方|かた}、いろいろな{速|はや}さでの{乗|の}り{方|かた}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'djur', 'ridning'],
   factSources=[('Man ska göra hästen uppmärksam innan man går in till den. När man rider ut bör man inte rida i galopp mot stallet.', 'Svenska Ridsportförbundet: Säker med häst', 'årligen')])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Presenter till Japan', [
 'Om en vecka ska Hiroshi åka hem till Japan över jul. Han vill ha med sig presenter till familjen, så en lördag går han och hans kollega Maria på stan i Lund.',
 'Först går de till en bokhandel. Hiroshis syster läser mycket, och han vill ge bort en svensk deckare. Den finns som pocketbok och som inbunden bok. – Den inbundna är dyrare, men den är finare som present, säger Maria. – Annars får du vänta till bokrean i februari.',
 'Sedan går de in i en liten presentbutik. Där finns glas, ljus och trähästar från Dalarna. Hiroshi köper en röd häst till sin mamma. – Det är en riktig souvenir från Sverige, säger Maria.',
 'Till sin pappa köper han en liten prydnad av glas, en fågel som kan stå på hyllan. – Har ni presentinslagning? frågar han. – Ja, det är gratis i december, svarar kvinnan i kassan.',
 'Boken får han slå in själv. På vägen hem köper han presentpapper och band i en annan butik. På kvällen sitter han vid köksbordet och slår in boken, och han är nöjd med dagen.',
 ], [
  ch('q1', 'detail', 'Vem ska få boken?', ['Hiroshis syster', 'Hiroshis mamma', 'Hiroshis pappa', 'Maria'],
     'Hiroshis syster läser mycket, och han vill ge bort en svensk deckare.', 'ヒロシは、{本|ほん}をよく{読|よ}む{姉|あね}にスウェーデンのミステリーをあげたいと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad är skillnaden mellan pocketboken och den inbundna boken?', ['Den inbundna är dyrare och finare.', 'Pocketboken är större.', 'Den inbundna är billigare.', 'Pocketboken har hårda pärmar.'],
     '– Den inbundna är dyrare, men den är finare som present, säger Maria.', 'ハードカバーの{本|ほん}は{高|たか}いですが、プレゼントとしてはより{立派|りっぱ}です。'),
  tf('q3', 'detail', 'Hiroshi köper en trähäst till sin mamma.', True,
     'Hiroshi köper en röd häst till sin mamma.', 'ヒロシはお{母|かあ}さんに{赤|あか}い{木|き}の{馬|うま}を{買|か}います。'),
  tf('q4', 'detail', 'Presentinslagning kostar extra i december.', False,
     '– Ja, det är gratis i december, svarar kvinnan i kassan.', '12{月|がつ}はギフト{包装|ほうそう}が{無料|むりょう}です。'),
  ch('q5', 'inference', 'Varför köper Hiroshi presentpapper?', ['Han måste slå in boken själv.', 'Han vill sälja det i Japan.', 'Han har glömt fågeln.', 'Presentbutiken var stängd.'],
     'Boken får han slå in själv.', '{本屋|ほんや}では{包|つつ}んでもらえなかったので、{自分|じぶん}で{包|つつ}むために{包装紙|ほうそうし}を{買|か}います。'),
 ])
conv = ('Ni pratar om att köpa böcker och presenter.',
 ['Läser du hellre pocketböcker eller inbundna böcker?', 'Vilken souvenir skulle du köpa från Sverige till någon i Japan?', 'Har du några prydnader hemma? Vilka?', 'Är det viktigt hur en present är inslagen i Japan och i Sverige?'])
v3(210, 'bokhandlar-och-presentbutiker', 'Bokhandlar och presentbutiker', '{書店|しょてん}とギフトショップ',
   'Lär dig fråga och berätta när du köper böcker och presenter, och be butiken slå in det du köper.',
   '{本|ほん}やプレゼントを{買|か}うときに{質問|しつもん}したり{話|はな}したりし、{包装|ほうそう}を{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['vardag', 'handla', 'presenter'])

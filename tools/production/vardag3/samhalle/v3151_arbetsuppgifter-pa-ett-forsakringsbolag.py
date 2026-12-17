import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Första veckan på försäkringsbolaget', [
 'Sara har fått ett nytt jobb på ett försäkringsbolag. Företaget har fyrtio medarbetare på kontoret. Den första dagen träffar hon sin närmaste chef, Per. Han ger henne en arbetsbeskrivning och förklarar hennes arbetsuppgifter.',
 '– Du ska svara på kundernas frågor i telefon och i chatten, säger Per. Om en kund är arg eller om något har blivit fel, ska du rapportera det till mig. Hennes kollega Karin har hand om frågor om försäkringar för hus och båtar.',
 'Många kunder ringer om bilförsäkringar. Sara förklarar att alla bilar som används måste ha trafikförsäkring enligt lag. Den betalar för skador på människor och på andras saker. En halvförsäkring betalar också vid stöld, brand och trasiga rutor. Helförsäkringen betalar dessutom om man själv kör på något och skadar sin bil.',
 'Andra kunder är föräldrar som vill teckna en barnförsäkring. Sara berättar att den gäller dygnet runt, inte bara i skolan. Många familjer vill veta vad den kostar och vad den betalar för.',
 'Efter några veckor har Sara mycket att göra, men hon klarar jobbet. Hon tycker om att hjälpa folk och ha ansvar. Per säger att hon gör ett bra arbete.'],
 [ch('q1', 'detail', 'Vem är Saras närmaste chef?', ['Per', 'Karin', 'En kund', 'Ingen'],
     'Den första dagen träffar hon sin närmaste chef, Per.', 'サラの{直属|ちょくぞく}の{上司|じょうし}はペールです。'),
  ch('q2', 'usage', 'Vad ska Sara göra om en kund är arg?', ['Rapportera det till Per', 'Ringa polisen', 'Avsluta samtalet', 'Ge kunden pengar'],
     'Om en kund är arg eller om något har blivit fel, ska du rapportera det till mig.', 'お{客|きゃく}さんが{怒|おこ}っているときや{何|なに}か{間違|まちが}いがあったときは、ペールに{報告|ほうこく}します。'),
  tf('q3', 'detail', 'Trafikförsäkringen betalar för skador på den egna bilen.', False,
     'Den betalar för skador på människor och på andras saker.', '{自賠責保険|じばいせきほけん}は、{人|ひと}のけがやほかの{人|ひと}の{物|もの}の{損害|そんがい}を{補償|ほしょう}しますが、{自分|じぶん}の{車|くるま}は{補償|ほしょう}しません。'),
  ch('q4', 'inference', 'Vilken försäkring behöver den som vill få pengar när hen själv har kört på något?', ['Helförsäkring', 'Trafikförsäkring', 'Halvförsäkring', 'Barnförsäkring'],
     'Helförsäkringen betalar dessutom om man själv kör på något och skadar sin bil.', '{車両保険|しゃりょうほけん}{付|つ}きの{保険|ほけん}なら、{自分|じぶん}でぶつけた{場合|ばあい}も{補償|ほしょう}されます。'),
  tf('q5', 'detail', 'Barnförsäkringen gäller bara under skoltid.', False,
     'Sara berättar att den gäller dygnet runt, inte bara i skolan.', '{子|こ}どもの{保険|ほけん}は{学校|がっこう}の{時間|じかん}だけでなく、{一日中|いちにちじゅう}{有効|ゆうこう}です。')])
conv = ('Ni pratar om arbetsuppgifter och ansvar på en arbetsplats, och om försäkringar.',
 ['Vilka arbetsuppgifter har du, eller vilka har du haft?', 'Vad gör du om du inte vet hur du ska göra på jobbet?',
  'Vilken bilförsäkring skulle du välja för en gammal bil?', 'Är barnförsäkring vanligt i ditt land?'])
v3(151, 'arbetsuppgifter-pa-ett-forsakringsbolag', 'Arbetsuppgifter på ett försäkringsbolag', '{保険会社|ほけんがいしゃ}での{仕事|しごと}',
   'Lär dig prata om dina arbetsuppgifter och vem du frågar på jobbet, och förklara skillnaden mellan olika bilförsäkringar.',
   '{職場|しょくば}での{自分|じぶん}の{仕事|しごと}や、{誰|だれ}に{相談|そうだん}するかについて{話|はな}し、いろいろな{自動車保険|じどうしゃほけん}の{違|ちが}いを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'arbete', 'försäkring'],
   factSources=[('Trafikförsäkring är obligatorisk för fordon i trafik och ersätter personskador och skador på annans egendom.', 'Trafikskadelagen (1975:1410)', 'aldrig')])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.utvecklingssamtal.1', usageNote={'sv': 'Ordet används på arbetsplatser, men också i skolan. Där har elever och föräldrar utvecklingssamtal med läraren.',
                                        'ja': 'この{言葉|ことば}は{職場|しょくば}で{使|つか}われますが、{学校|がっこう}でも{使|つか}われます。{学校|がっこう}では、{生徒|せいと}と{保護者|ほごしゃ}が{先生|せんせい}と「utvecklingssamtal（{三者面談|さんしゃめんだん}）」をします。'})
fix('s.kompetensutveckling.1', examples=[{'sv': 'Företaget lägger mycket pengar på kompetensutveckling.', 'ja': 'その{会社|かいしゃ}は{能力開発|のうりょくかいはつ}にたくさんのお{金|かね}をかけています。'},
                                         {'sv': 'I utvecklingssamtalet pratade vi om vilken kompetensutveckling jag behöver.', 'ja': '{評価面談|ひょうかめんだん}で、{私|わたし}にどんな{能力開発|のうりょくかいはつ}が{必要|ひつよう}かを{話|はな}し{合|あ}いました。'}])

reading = ('Utvecklingssamtalet på banken', [
 'Sofia har arbetat på en bank i Örebro i ett år. Hon svarar på kundernas frågor om sparande och lån. Nu ska hon ha sitt första utvecklingssamtal med chefen Anders.',
 'Anders börjar med att ge henne positiv feedback. – Kunderna tycker om dig, säger han. Du förklarar svåra saker på ett enkelt sätt. Förra veckan hörde jag hur du förklarade skillnaden mellan sparränta och låneränta för en ung kund.',
 'Sedan kommer lite kritik. Anders tycker att Sofia ibland är för långsam med sina rapporter. Han säger det på ett vänligt sätt och ger tips om hur hon kan göra.',
 'Många kunder är oroliga just nu. Matpriserna har gått upp, och inflationen gör att lönen inte räcker lika långt. Familjer med stora lån får högre räntekostnader när räntan går upp. Sofia vill gärna lära sig mer om lån, så att hon kan hjälpa dem bättre.',
 'Anders uppmuntrar henne att gå en kurs. Det blir hennes kompetensutveckling nästa år. Till sist skriver de en utvecklingsplan med tre mål. Om ett halvår ska de träffas igen. När Sofia går hem är hon glad.',
 ], [
  ch('q1', 'detail', 'Vad gör Sofia på banken?', ['Hon svarar på kundernas frågor om sparande och lån.', 'Hon är chef för de andra.', 'Hon skriver bara rapporter.', 'Hon städar kontoret.'],
     'Hon svarar på kundernas frågor om sparande och lån.', 'ソフィアは、{貯金|ちょきん}とローンについてのお{客|きゃく}さんの{質問|しつもん}に{答|こた}えています。'),
  ch('q2', 'detail', 'Vad tycker Anders att Sofia kan göra bättre?', ['Vara snabbare med sina rapporter', 'Vara vänligare mot kunderna', 'Komma i tid till jobbet', 'Prata mindre på möten'],
     'Anders tycker att Sofia ibland är för långsam med sina rapporter.', 'アンデシュは、ソフィアが{報告書|ほうこくしょ}を{書|か}くのが{時々|ときどき}{遅|おそ}すぎると{思|おも}っています。'),
  ch('q3', 'usage', 'Varför får familjer med stora lån det svårare?', ['Deras räntekostnader blir högre när räntan går upp.', 'Deras sparränta blir högre.', 'Banken ger dem mer pengar.', 'Matpriserna går ner.'],
     'Familjer med stora lån får högre räntekostnader när räntan går upp.', '{金利|きんり}が{上|あ}がると、{大|おお}きなローンのある{家族|かぞく}は{利息|りそく}の{支払|しはら}いが{増|ふ}えます。'),
  tf('q4', 'detail', 'Anders vill inte att Sofia går en kurs.', False,
     'Anders uppmuntrar henne att gå en kurs.', 'アンデシュはソフィアにコースを{受|う}けるよう{励|はげ}まします。'),
  tf('q5', 'inference', 'Sofia känner sig nöjd efter samtalet.', True,
     'När Sofia går hem är hon glad.', '{家|いえ}に{帰|かえ}るとき、ソフィアはうれしい{気持|きも}ちです。'),
 ])
conv = ('Ni pratar om samtal med chefen och om priser och räntor i vardagen.',
 ['Har du haft ett utvecklingssamtal? Hur gick det?', 'Hur vill du helst få feedback på ditt arbete?',
  'Vilka matpriser har gått upp mest där du bor?', 'Tycker du att det är lätt att förstå räntor och lån?'])
v2(111, 'utvecklingssamtal-rantor-och-priser', 'Utvecklingssamtal, räntor och priser', '{評価面談|ひょうかめんだん}、{金利|きんり}と{物価|ぶっか}',
   'Lär dig förstå ett samtal med chefen om ditt arbete och prata om hur räntor och stigande priser påverkar vardagen.',
   '{上司|じょうし}との{仕事|しごと}についての{面談|めんだん}を{理解|りかい}し、{金利|きんり}や{物価|ぶっか}の{上昇|じょうしょう}が{生活|せいかつ}にどう{影響|えいきょう}するかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['arbete', 'utveckling', 'ekonomi'])

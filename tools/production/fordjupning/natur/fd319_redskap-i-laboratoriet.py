import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Rätt redskap för rätt uppgift', [
 'I ett laboratorium finns många redskap, och varje redskap har sin uppgift. Den som ska arbeta noga måste veta vilket redskap som passar till vad. Ett mätinstrument, till exempel en våg eller en termometer, visar hur mycket eller hur varmt något är. Men även glaset kan användas för att mäta.',
 'Tänk dig att du ska göra en lösning med exakt rätt mängd salt. Först tar du upp saltet med en spatel och väger det. Sedan häller du saltet i en mätkolv. Mätkolven har en lång, smal hals med ett streck. Du fyller på vatten tills vätskan når strecket, och då har du exakt rätt volym. Till sist sätter du en gummipropp i kolven och vänder den några gånger, så att saltet löser sig.',
 'Andra kolvar har andra uppgifter. En erlenmeyerkolv är bred nedtill och smal upptill, så att vätskan inte skvätter ut när man skakar den. En rundkolv har rund botten och tål att man värmer den länge, till exempel när en vätska ska koka.',
 'För små mängder använder man en pipett. Med den kan man suga upp vätska och släppa ut den droppe för droppe. Om man vill veta om en vätska innehåller något fast ämne, kan man låta några droppar torka på ett urglas. När vattnet har försvunnit ligger ämnet kvar. När man blandar i en bägare rör man om med en glasstav, inte med en sked av metall, eftersom metallen kan reagera med ämnena.',
 'Efter arbetet ska allt diskas. Med en spolflaska kan man skölja glaset med en tunn stråle vatten, även inne i smala halsar. Rent glas är viktigt, för minsta lilla rest från förra försöket kan göra nästa resultat fel.'],
 [ch('q1', 'usage', 'Varför använder man en mätkolv?', ['För att få exakt rätt volym', 'För att värma en vätska länge', 'För att skaka utan att det skvätter', 'För att låta ett prov torka'],
     'Du fyller på vatten tills vätskan når strecket, och då har du exakt rätt volym.', '{線|せん}のところまで{水|みず}を{入|い}れると、ちょうど{正|ただ}しい{体積|たいせき}になります。'),
  ch('q2', 'detail', 'Vilken kolv tål att man värmer den länge?', ['Rundkolven', 'Mätkolven', 'Erlenmeyerkolven', 'Spolflaskan'],
     'En rundkolv har rund botten och tål att man värmer den länge, till exempel när en vätska ska koka.', '{丸底|まるぞこ}フラスコは{底|そこ}が{丸|まる}く、{液体|えきたい}を{沸騰|ふっとう}させるときなど、{長|なが}く{温|あたた}めても{大丈夫|だいじょうぶ}です。'),
  tf('q3', 'detail', 'Med en pipett kan man släppa ut vätska droppe för droppe.', True,
     'Med den kan man suga upp vätska och släppa ut den droppe för droppe.', 'ピペットで{液体|えきたい}を{吸|す}い{上|あ}げ、{一滴|いってき}ずつ{出|だ}すことができます。'),
  ch('q4', 'inference', 'Varför rör man om med en glasstav och inte med en sked av metall?', ['Metallen kan reagera med ämnena', 'Glas är billigare än metall', 'Glasstaven mäter volymen', 'Glasstaven håller vätskan varm'],
     'När man blandar i en bägare rör man om med en glasstav, inte med en sked av metall, eftersom metallen kan reagera med ämnena.', '{金属|きんぞく}は{物質|ぶっしつ}と{反応|はんのう}することがあるので、ビーカーで{混|ま}ぜるときは{金属|きんぞく}のスプーンではなくガラス{棒|ぼう}を{使|つか}います。'),
  tf('q5', 'inference', 'Det spelar ingen roll om glaset är lite smutsigt.', False,
     'Rent glas är viktigt, för minsta lilla rest från förra försöket kan göra nästa resultat fel.', '{前|まえ}の{実験|じっけん}のほんの{少|すこ}しの{残|のこ}りでも、{次|つぎ}の{結果|けっか}を{狂|くる}わせることがあるので、きれいなガラスが{大切|たいせつ}です。')])
conv = ('Ni pratar om att mäta och om att arbeta noga.',
 ['Vilka mätinstrument har du hemma?', 'Har du arbetat i ett laboratorium? Vad gjorde du där?',
  'När är det viktigt att mäta exakt i vardagen, till exempel i köket?', 'Vilket redskap i texten tycker du verkar mest praktiskt? Varför?'])
fd(319, 'redskap-i-laboratoriet', 'Redskap i laboratoriet', '{実験室|じっけんしつ}の{器具|きぐ}',
   'Lär dig beskriva vanliga redskap i ett laboratorium, vad de används till och hur man gör en lösning med exakt rätt volym.',
   '{実験室|じっけんしつ}でよく{使|つか}う{器具|きぐ}とその{使|つか}い{方|かた}、そして{正確|せいかく}な{体積|たいせき}の{溶液|ようえき}の{作|つく}り{方|かた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kemi', 'laboratorium'])

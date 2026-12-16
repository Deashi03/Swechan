import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.tranedans.1', defSv='När tranor hoppar, slår med vingarna och böjer sig mot varandra på våren.')
reading = ('Fåglarna kommer tillbaka', [
 'Sara är fågelskådare och har alltid en kikare i väskan. I april tar hon med sin kollega Hiroshi till Hornborgasjön i Västergötland. Där samlas tusentals tranor varje vår, och många människor kommer för att se tranedansen. Tranorna hoppar, slår med vingarna och ropar högt.',
 '– För mig är tranorna det bästa vårtecknet, säger Sara. När de kommer vet jag att vintern är slut. Tranor är flyttande fåglar som har varit i södra Europa under vintern. De är stora och har en vingbredd på omkring två meter.',
 'I maj åker de till en fågelstation längst ner på Öland. Där ringmärker man fåglar varje vår och höst. En ung forskare sätter en liten ring på benet på en fågel och släpper den sedan. – Om någon hittar den i Afrika vet vi att den har varit här, säger hon.',
 'På kvällen hör de göken i skogen. – Göken är en boparasit, berättar Sara. Den lägger sina ägg i andra fåglars bon, och de andra fåglarna föder upp ungen.',
 'I juni åker Sara och Hiroshi färja ut till en ö i Bohuslän. Plötsligt pekar Hiroshi mot vattnet. Tre små mörka valar simmar förbi. – Tumlare! säger Sara. Det är Sveriges enda val som lever här hela året.'],
 [ch('q1', 'detail', 'Var ser de tranedansen?', ['Vid Hornborgasjön', 'På Öland', 'I Bohuslän', 'I södra Europa'],
     'I april tar hon med sin kollega Hiroshi till Hornborgasjön i Västergötland.', '{二人|ふたり}はヴェステルヨートランドのホルンボルガ{湖|こ}でツルのダンスを{見|み}ます。'),
  ch('q2', 'usage', 'Varför kallar Sara tranorna ett vårtecken?', ['När de kommer vet hon att vintern är slut', 'De är de största fåglarna i Sverige', 'De dansar hela året', 'De lever i Sverige på vintern'],
     'När de kommer vet jag att vintern är slut.', 'ツルが{来|く}ると{冬|ふゆ}が{終|お}わったとわかるので、ツルは{春|はる}の{訪|おとず}れを{告|つ}げるものです。'),
  ch('q3', 'detail', 'Vad gör forskaren på fågelstationen?', ['Hon sätter en ring på en fågels ben', 'Hon matar tranorna', 'Hon säljer kikare', 'Hon bygger bon åt fåglarna'],
     'En ung forskare sätter en liten ring på benet på en fågel och släpper den sedan.', '{若|わか}い{研究者|けんきゅうしゃ}が{鳥|とり}の{足|あし}に{小|ちい}さな{輪|わ}をつけて、それから{放|はな}します。'),
  tf('q4', 'inference', 'Göken föder själv upp sina ungar.', False,
     'Den lägger sina ägg i andra fåglars bon, och de andra fåglarna föder upp ungen.', 'カッコウはほかの{鳥|とり}の{巣|す}に{卵|たまご}を{産|う}むので、{自分|じぶん}では{雛|ひな}を{育|そだ}てません。'),
  tf('q5', 'detail', 'Tumlaren lever i svenska hav hela året.', True,
     'Det är Sveriges enda val som lever här hela året.', 'ネズミイルカは、スウェーデンの{海|うみ}に{一年中|いちねんじゅう}すむ{唯一|ゆいいつ}のクジラです。')])
conv = ('Ni pratar om fåglar och om våren.',
 ['Vilket är ditt vårtecken? Hur vet du att våren har kommit?', 'Tycker du om att titta på fåglar? Vilka känner du igen?',
  'Vilka flyttfåglar finns i Japan?', 'Skulle du vilja se tranedansen eller besöka en fågelstation? Varför?'])
v3(267, 'flyttfaglar-och-vartecken', 'Flyttfåglar och vårtecken', '{渡|わた}り{鳥|どり}と{春|はる}の{訪|おとず}れ',
   'Lär dig berätta om fåglar som kommer tillbaka på våren, hur man följer deras resor och var man kan se dem i Sverige.',
   '{春|はる}に{戻|もど}ってくる{鳥|とり}について{話|はな}し、その{旅|たび}をどう{調|しら}べるか、スウェーデンのどこで{見|み}られるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'fåglar', 'våren'])

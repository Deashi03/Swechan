import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

fix('s.turtäthet.1', usageNote={
    'sv': 'Om bussen går var tionde minut är turtätheten hög. Om det bara går en buss i timmen är turtätheten låg.',
    'ja': 'バスが10{分|ぷん}ごと（var tionde minut）に{来|く}るなら、{運行本数|うんこうほんすう}は{多|おお}いです。1{時間|じかん}に1{本|ぽん}しかなければ、{運行本数|うんこうほんすう}は{少|すく}ないです。'},
    synonyms=[{'senseId': 's.gles.1', 'relation': 'related'}])
fix('s.förbudsskylt.1', usageNote={
    'sv': 'Trafikskylt är ordet för alla skyltar i trafiken. En förbudsskylt är en sorts trafikskylt, och en skylt som säger att man inte får parkera är ett exempel på en förbudsskylt.',
    'ja': '「trafikskylt」は{交通|こうつう}{標識|ひょうしき}すべてを{表|あらわ}す{言葉|ことば}です。「förbudsskylt」はその{一種|いっしゅ}で、{駐車|ちゅうしゃ}してはいけないことを{示|しめ}す{標識|ひょうしき}は「förbudsskylt」の{一例|いちれい}です。'},
    synonyms=[{'senseId': 's.infart-förbjuden.1', 'relation': 'related'}])

reading = ('Ny väg till jobbet', [
 'Oskar har flyttat från Linköping till en liten ort på landet. Han har inte bil, så första kvällen sitter han med tidtabellen i appen och planerar hur han ska ta sig till jobbet.',
 'I stan gick bussen var tionde minut, och han behövde aldrig titta i någon tidtabell. Här är turtätheten mycket lägre. Bussen går bara en gång i timmen, och på söndagar ännu mer sällan.',
 'Resan har ett byte. Först tar han bussen till stationen i nästa ort. Enligt tidtabellen ankommer bussen tolv minuter i åtta, och tåget går fem i. Bytestiden är alltså sju minuter. Ankomst till jobbet blir strax efter halv nio.',
 'Det finns också en direktbuss till stan, men den går bara två gånger om dagen. – Den tar jag om jag missar tåget, tänker Oskar.',
 'På morgonen cyklar han till hållplatsen. Vid en korsning ser han en förbudsskylt: man får inte köra in på gatan. Lite längre fram står en blå påbudsskylt med en vit cykel. Där måste han cykla på cykelbanan.',
 ], [
  ch('q1', 'detail', 'Hur ofta går bussen från orten där Oskar bor nu?', ['En gång i timmen', 'Var tionde minut', 'Två gånger om dagen', 'Var femte minut'],
     'Bussen går bara en gång i timmen, och på söndagar ännu mer sällan.', 'バスは1{時間|じかん}に1{本|ぽん}しかありません。'),
  ch('q2', 'usage', 'Vad betyder det att turtätheten är låg?', ['Bussarna går sällan.', 'Bussarna är sena.', 'Bussarna är fulla.', 'Bussarna är billiga.'],
     'Här är turtätheten mycket lägre.', '「turtäthet」が{低|ひく}いとは、バスがあまり{来|こ}ないという{意味|いみ}です。'),
  ch('q3', 'detail', 'Hur lång är bytestiden vid stationen?', ['Sju minuter', 'Tolv minuter', 'Fem minuter', 'En timme'],
     'Bytestiden är alltså sju minuter.', '{乗|の}り{換|か}え{時間|じかん}は7{分|ふん}です。'),
  tf('q4', 'inference', 'Direktbussen är Oskars vanliga sätt att åka till jobbet.', False,
     '– Den tar jag om jag missar tåget, tänker Oskar.', '{直行|ちょっこう}バスは、{電車|でんしゃ}に{乗|の}り{遅|おく}れたときだけ{使|つか}うつもりです。'),
  tf('q5', 'detail', 'Påbudsskylten visar att Oskar måste cykla på cykelbanan.', True,
     'Där måste han cykla på cykelbanan.', '{青|あお}い{指示|しじ}{標識|ひょうしき}は、{自転車|じてんしゃ}{道|どう}を{走|はし}らなければならないことを{示|しめ}しています。'),
 ])
conv = ('Ni pratar om bussar, tåg och tidtabeller.',
 ['Hur ofta går bussen eller tåget där du bor?', 'Hur mycket bytestid vill du ha när du byter?', 'Tittar du i tidtabellen, eller går du bara till hållplatsen?', 'Är turtätheten bättre i Japan än i Sverige på landet?'])
v3(261, 'tidtabeller-och-byten', 'Tidtabeller och byten', '{時刻表|じこくひょう}と{乗|の}り{換|か}え',
   'Lär dig läsa en tidtabell, planera en resa med byte och förstå skyltar på vägen.',
   '{時刻表|じこくひょう}を{読|よ}み、{乗|の}り{換|か}えのある{移動|いどう}を{計画|けいかく}し、{道|みち}の{標識|ひょうしき}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'kollektivtrafik', 'trafik'])

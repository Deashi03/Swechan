import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.öppet-intervall.1', explanation={
 'sv': 'I ett öppet intervall är ändpunkterna inte med. Man skriver det med <, eller i Sverige ofta med raka parenteser som pekar utåt: ]1, 3[. På en tallinje ritar man ändpunkterna som tomma ringar. I Japan skriver man oftare (1, 3).',
 'ja': '「öppet intervall」は、{両端|りょうはし}の{点|てん}を{含|ふく}まない{区間|くかん}です。< の{記号|きごう}を{使|つか}うか、スウェーデンでは ]1, 3[ のように{外|そと}{向|む}きの{角|かく}かっこで{書|か}くことがよくあります。{数直線|すうちょくせん}では、{端|はし}の{点|てん}を{白|しろ}い{丸|まる}で{表|あらわ}します。{日本|にほん}では (1, 3) と{書|か}くのがふつうです。'})
fix('s.sinus.1',
 defSv='En funktion som hör till vinklar. I en rätvinklig triangel får man sinus genom att dela kateten mitt emot vinkeln med hypotenusan.',
 explanation={
 'sv': 'Sinus är en av de viktigaste funktionerna för vinklar. Man skriver sin, till exempel sin 30° = 0,5. Grafen till sinus är en våg som går upp och ner mellan 1 och −1. Därför använder man sinus för saker som kommer tillbaka om och om igen, till exempel ljud, ljus och tidvatten.',
 'ja': '「sinus（サイン）」は、{角度|かくど}に{関係|かんけい}するいちばん{大切|たいせつ}な{関数|かんすう}の{一|ひと}つです。sin 30° = 0.5 のように sin と{書|か}きます。サインのグラフは 1 と −1 の{間|あいだ}を{上|あ}がったり{下|さ}がったりする{波|なみ}です。そのため、{音|おと}、{光|ひかり}、{潮|しお}の{満|み}ち{引|ひ}きのように、{何度|なんど}もくり{返|かえ}すものに{使|つか}われます。'})
fix('s.cosinus.1',
 defSv='En funktion som hör till vinklar. I en rätvinklig triangel får man cosinus genom att dela kateten som ligger vid vinkeln med hypotenusan.')
reading = ('Hur snabbt ändras en funktion?', [
 'Derivatan är ett av de viktigaste verktygen i matematiken. Den visar hur snabbt en funktion ändras i en viss punkt, alltså funktionens förändringshastighet i ett visst ögonblick. Om en funktion visar hur långt en bil har kört, är derivatan bilens hastighet just då.',
 'Man kan förstå derivatan med hjälp av en sekant. En sekant är en rät linje genom två punkter på grafen. Dess lutning visar hur mycket funktionen ändras i genomsnitt mellan punkterna. Om man flyttar punkterna närmare och närmare varandra, närmar sig sekanten tangenten. Tangentens lutning är derivatan.',
 'I praktiken deriverar man med regler. Derivatan av x³ är 3x², och derivatan av ett tal utan x är noll. Exponentialfunktionen eˣ är speciell, eftersom derivatan är samma funktion igen. Derivatan av sinus är cosinus, och derivatan av cosinus är minus sinus.',
 'När en funktion är en produkt av två funktioner, till exempel x · sin x, använder man produktregeln. Man deriverar en faktor i taget och lägger ihop: derivatan blir sin x plus x gånger cosinus för x. Ett vanligt fel är att bara ta de två derivatorna gånger varandra.',
 'Man måste också veta var en funktion kan deriveras. Ofta talar man om en funktion i ett öppet intervall, till exempel 0 < x < 1. Där är ändpunkterna inte med, och varje punkt har andra punkter nära sig på båda sidor.'],
 [ch('q1', 'detail', 'Vad är derivatan om funktionen visar hur långt en bil har kört?', ['Bilens hastighet just då', 'Hur långt bilen har kört', 'Hur lång tid resan tar', 'Bilens hastighet i genomsnitt'],
     'Om en funktion visar hur långt en bil har kört, är derivatan bilens hastighet just då.', '{走|はし}った{距離|きょり}を{表|あらわ}す{関数|かんすう}なら、{導関数|どうかんすう}はその{瞬間|しゅんかん}の{車|くるま}の{速|はや}さです。'),
  tf('q2', 'detail', 'En sekant går genom två punkter på grafen.', True,
     'En sekant är en rät linje genom två punkter på grafen.', '{割線|かっせん}はグラフ{上|じょう}の{二|ふた}つの{点|てん}を{通|とお}る{直線|ちょくせん}です。'),
  ch('q3', 'usage', 'Vilken funktion har sig själv som derivata?', ['eˣ', 'x³', 'sin x', '2x'],
     'Exponentialfunktionen eˣ är speciell, eftersom derivatan är samma funktion igen.', 'eˣ は{微分|びぶん}しても{同|おな}じ{関数|かんすう}になります。'),
  ch('q4', 'usage', 'Vilken regel använder man för att derivera x · sin x?', ['Produktregeln', 'Ingen regel behövs', 'Man tar derivatorna gånger varandra', 'Man deriverar bara sin x'],
     'När en funktion är en produkt av två funktioner, till exempel x · sin x, använder man produktregeln.', 'x · sin x は{二|ふた}つの{関数|かんすう}の{積|せき}なので、{積|せき}の{微分法|びぶんほう}を{使|つか}います。'),
  tf('q5', 'inference', 'Talet 1 finns med i intervallet 0 < x < 1.', False,
     'Där är ändpunkterna inte med, och varje punkt har andra punkter nära sig på båda sidor.', '{開区間|かいくかん}なので、{端|はし}の 0 と 1 は{含|ふく}まれません。')])
conv = ('Ni pratar om förändring och hastighet i vardagen och i matematiken.',
 ['Vad ändras snabbt och vad ändras långsamt i din vardag?', 'Hur skulle du förklara skillnaden mellan medelhastighet och hastighet i ett visst ögonblick?',
  'Vilka deriveringsregler tycker du är lättast att komma ihåg?', 'Var i naturen ser man saker som går upp och ner som en sinuskurva?'])
fo(30, 'derivata-och-deriveringsregler', 'Derivata och deriveringsregler', '{微分係数|びぶんけいすう}と{微分|びぶん}の{規則|きそく}',
   'Lär dig förklara vad derivatan säger om hur snabbt en funktion ändras och använda några vanliga regler för att räkna ut den.',
   '{導関数|どうかんすう}が{関数|かんすう}の{変化|へんか}の{速|はや}さについて{何|なに}を{示|しめ}すかを{説明|せつめい}し、よく{使|つか}う{規則|きそく}で{導関数|どうかんすう}を{計算|けいさん}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'analys'])

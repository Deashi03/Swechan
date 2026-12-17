import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.lättlärd.1', explanation={'sv': 'Ett lättlärt spel kan man börja spela efter några minuter. Motsatsen är ett spel som tar lång tid att lära sig.',
    'ja': '「lättlärd」なゲームは、{数分|すうふん}で{遊|あそ}び{始|はじ}められます。{反対|はんたい}は、{覚|おぼ}えるのに{長|なが}い{時間|じかん}がかかるゲームです。'})
fix('s.speltid.1', examples=[{'sv': 'Speltiden är två timmar med paus.', 'ja': '{上演時間|じょうえんじかん}は{休憩|きゅうけい}を{含|ふく}めて2{時間|じかん}です。'},
                             {'sv': 'Filmen har en speltid på nästan tre timmar.', 'ja': 'その{映画|えいが}の{上映時間|じょうえいじかん}は{約|やく}3{時間|じかん}です。'}])
fix('s.ligga-steget-före.1',
    examples=[{'sv': 'En bra spelare ligger alltid steget före.', 'ja': 'うまいプレーヤーは、いつも{一歩先|いっぽさき}を{行|い}っています。'},
              {'sv': 'Hon låg hela tiden steget före de andra spelarna.', 'ja': '{彼女|かのじょ}は{終始|しゅうし}、ほかのプレーヤーの{一歩先|いっぽさき}を{行|い}っていました。'}],
    explanation={'sv': 'Den som ligger steget före har redan tänkt på vad den andra ska göra och har ett svar klart. I ett spel betyder det att man har räknat ut motspelarens nästa drag. Uttrycket används också om företag, forskare och polis som är lite snabbare än andra. Man kan också säga ligga ett steg före. Det är inte samma sak som att leda: den som leder har flest poäng, men den som ligger steget före har tänkt längst.',
                 'ja': '「ligga steget före」の{人|ひと}は、{相手|あいて}が{何|なに}をするかをすでに{考|かんが}えていて、{答|こた}えを{用意|ようい}しています。ゲームでは、{相手|あいて}の{次|つぎ}の{手|て}を{読|よ}んでいるという{意味|いみ}です。ほかより{少|すこ}し{早|はや}い{会社|かいしゃ}や{研究者|けんきゅうしゃ}、{警察|けいさつ}についても{使|つか}います。「ligga ett steg före」とも{言|い}います。「leda（リードする）」とは{違|ちが}います。リードしている{人|ひと}はいちばん{点|てん}が{多|おお}い{人|ひと}ですが、「steget före」の{人|ひと}はいちばん{先|さき}まで{考|かんが}えている{人|ひと}です。'})

reading = ('Aiko förklarar karuta', [
 'Det är Aikos tur att välja spel. Hon plockar fram en låda med japanska kort. – Det här heter karuta, säger hon. Vill alla vara med? Jag ska förklara hur det går till.',
 '– Spelet går ut på att ta flest kort, säger Aiko. Grundreglerna är enkla. Korten med bilder ligger på bordet. Jag läser en text högt, och ni ska hitta rätt kort. Det gäller att vara snabb, för den som först lägger handen på kortet får det.',
 '– Det låter krångligt, säger Sara. Jag kan ju ingen japanska. – Ingen fara, det här är karuta för barn, säger Aiko. På varje kort finns en bild och ett tecken. Spelet är lättlärt, och nybörjare brukar hänga med direkt. Speltiden är bara tio minuter.',
 'Aiko går igenom reglerna steg för steg och sammanfattar: – Lyssna, leta och ta kortet. Vi börjar med en provomgång, så att alla förstår. Erik tar ett kort för tidigt. – Vänta, jag tar det från början, säger Aiko. Man får inte röra korten innan jag börjar läsa.',
 'Efter provomgången spelar de på riktigt. Kenji är erfaren och ligger steget före hela tiden: han vet var korten ligger innan Aiko har läst klart. – I Japan spelar många karuta på nyår, säger han. Det finns också en svår sort med hundra gamla texter, och i den har man stora tävlingar. – Den får du lära ut en annan gång, säger Erik.',
 ], [
  ch('q1', 'detail', 'Vad går karuta ut på?', ['Att ta flest kort', 'Att läsa snabbast', 'Att samla bilder av blommor', 'Att få minst poäng'],
     '– Spelet går ut på att ta flest kort, säger Aiko.', 'このゲームの{目的|もくてき}は、いちばん{多|おお}くの{札|ふだ}を{取|と}ることです。'),
  ch('q2', 'detail', 'Varför tycker Sara att spelet låter krångligt?', ['Hon kan ingen japanska', 'Reglerna är för många', 'Speltiden är för lång', 'Hon har aldrig spelat kort'],
     'Jag kan ju ingen japanska.', 'サラは{日本語|にほんご}がまったくわからないからです。'),
  ch('q3', 'usage', 'Varför börjar de med en provomgång?', ['Så att alla förstår', 'För att räkna poäng', 'För att Kenji är nybörjare', 'För att speltiden är kort'],
     'Vi börjar med en provomgång, så att alla förstår.', '{全員|ぜんいん}がわかるように、まず{練習|れんしゅう}ラウンドをします。'),
  tf('q4', 'detail', 'Man får röra korten innan Aiko börjar läsa.', False,
     'Man får inte röra korten innan jag börjar läsa.', 'アイコが{読|よ}み{始|はじ}める{前|まえ}に{札|ふだ}に{触|さわ}ってはいけません。'),
  tf('q5', 'inference', 'Kenji har spelat karuta många gånger förut.', True,
     'Kenji är erfaren och ligger steget före hela tiden: han vet var korten ligger innan Aiko har läst klart.', 'ケンジは{経験|けいけん}があり、アイコが{読|よ}み{終|お}わる{前|まえ}に{札|ふだ}の{場所|ばしょ}がわかっています。'),
 ])
conv = ('Ni förklarar ett spel för varandra.',
 ['Vilket spel från Japan eller Sverige skulle du vilja lära ut?', 'Vad går spelet ut på, och hur går det till?', 'Vad gör du om de andra inte hänger med?', 'Tycker du om lättlärda spel eller svåra spel?'])
v2(43, 'forklara-ett-spel', 'Förklara ett spel', 'ゲームを{説明|せつめい}する',
   'Lär dig förklara vad ett spel går ut på och hur det går till, och kontrollera att de andra hänger med.',
   'ゲームの{目的|もくてき}と{進|すす}め{方|かた}を{説明|せつめい}し、ほかの{人|ひと}がついてきているか{確|たし}かめられるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel', 'samtal'])

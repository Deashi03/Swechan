import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.konsistens.1', explanation={
    'sv': 'Konsistens är hur något känns, särskilt mat i munnen: till exempel hård, mjuk eller tjock. Man kan också prata om konsistensen på en sås eller en kräm.',
    'ja': '「konsistens」は、{特|とく}に{口|くち}の{中|なか}での{食|た}べ{物|もの}の{感触|かんしょく}で、{硬|かた}い・{柔|やわ}らかい・どろっとしたなどです。ソースやクリームの{濃|こ}さにも{使|つか}います。'})

reading = ('Middag med Kenji', [
 'Johan har bjudit sin japanske kollega Kenji på vanlig svensk mat. Han lagar kyckling med krämig sås och potatismos.',
 'Till moset väljer han mjölig potatis, för den går lätt att mosa. Han lägger i smör och mjölk och rör länge, tills moset är lent och inte har några klumpar.',
 'Kenji smakar. – Kycklingen är saftig, och såsen är jättegod, säger han. Johan blir glad. Förra gången han lagade kött blev det segt, och alla fick tugga länge.',
 'Sedan pratar de om mat i Japan. – Vi tycker mycket om att prata om konsistens, säger Kenji. Hur maten känns i munnen är lika viktigt som smaken.',
 '– Har du ätit natto? frågar han. – En gång, svarar Johan. Det var slemmigt, och jag tyckte inte om det. Kenji skrattar. – Många svenskar säger så.',
 'Efter maten tar Johan fram en påse tuggummi. – Vill du ha ett? – Nej tack, säger Kenji. Jag är så mätt att jag inte ens orkar tugga.',
 ], [
  ch('q1', 'detail', 'Varför väljer Johan mjölig potatis?', ['Den går lätt att mosa.', 'Den är billig.', 'Den är saftig.', 'Den är söt.'],
     'Till moset väljer han mjölig potatis, för den går lätt att mosa.', 'ほくほくしたじゃがいもはつぶしやすいので、マッシュポテトに{選|えら}びます。'),
  ch('q2', 'usage', 'Hur blir moset när Johan har rört länge?', ['Lent', 'Segt', 'Slemmigt', 'Torrt'],
     'Han lägger i smör och mjölk och rör länge, tills moset är lent och inte har några klumpar.', '{長|なが}く{混|ま}ぜると、だまのないなめらかなマッシュになります。'),
  tf('q3', 'detail', 'Köttet blev segt förra gången Johan lagade mat.', True,
     'Förra gången han lagade kött blev det segt, och alla fick tugga länge.', '{前回|ぜんかい}の{肉|にく}はかたくて、みんな{長|なが}くかまなければなりませんでした。'),
  ch('q4', 'inference', 'Vad menar Kenji med att konsistens är viktigt i Japan?', ['Hur maten känns i munnen betyder mycket.', 'Maten ska vara varm.', 'Maten ska vara söt.', 'Man ska äta långsamt.'],
     'Hur maten känns i munnen är lika viktigt som smaken.', '{日本|にほん}では、{口|くち}の{中|なか}の{食感|しょっかん}が{味|あじ}と{同|おな}じくらい{大切|たいせつ}だということです。'),
  tf('q5', 'detail', 'Johan tyckte om natto.', False,
     'Det var slemmigt, och jag tyckte inte om det.', 'ヨハンは{納豆|なっとう}がねばねばしていて、{好|す}きではありませんでした。'),
 ])
conv = ('Ni pratar om hur olika mat känns i munnen.',
 ['Vilken konsistens tycker du bäst om i mat?', 'Finns det mat som du tycker är för slemmig eller för seg?', 'Hur gör du potatismos?', 'Vilka japanska ord för konsistens skulle du vilja lära en svensk?'])
v2(239, 'hur-maten-kanns-i-munnen', 'Hur maten känns i munnen', '{口|くち}の{中|なか}の{食感|しょっかん}',
   'Lär dig beskriva hur mat känns i munnen och säga vad du tycker om olika konsistenser.',
   '{食|た}べ{物|もの}の{口|くち}の{中|なか}での{感|かん}じを{説明|せつめい}し、いろいろな{食感|しょっかん}についての{感想|かんそう}を{言|い}えるようになります。',
   'B1', reading, conv, tags=['mat', 'smak', 'konsistens'])

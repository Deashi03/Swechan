import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Middag hos Eriks föräldrar', [
 'Aiko äter middag hos Eriks föräldrar för första gången. Hon är lite nervös. – Vad är viktigt för svenskt bordsskick? frågade hon Erik i bilen. – Man väntar in alla innan man börjar äta, sa Erik. Och det är oartigt att ha armbågarna på bordet.',
 'När de kommer står Eriks mamma i köket. En stor gryta med soppa får sjuda på spisen. Hon smakar av och lägger i en tesked salt till. – Snart är det klart, säger hon.',
 'Vid bordet skålar Eriks pappa, som är värd. – Skål och välkommen, Aiko! Aiko vill ha lite mer salt. – Kan du skicka saltet? frågar hon.',
 'I Japan sörplar man nudlar, men här sörplar ingen soppan. Aiko äter tyst och smaskar inte. Efteråt tar hon en servett och torkar munnen.',
 'När de har ätit säger Aiko: – Tack för maten! Eriks mamma blir glad. – Du kan redan svenskt bordsskick, säger hon.',
 ], [
  ch('q1', 'detail', 'Vad ska man göra innan man börjar äta, enligt Erik?', ['Vänta in alla', 'Säga tack för maten', 'Skåla', 'Ta om'],
     '– Man väntar in alla innan man börjar äta, sa Erik.', '{全員|ぜんいん}がそろうまで{待|ま}つことです。'),
  ch('q2', 'usage', '”Kan du skicka saltet?” Vad vill Aiko?', ['Att någon ger henne saltet', 'Att någon köper salt', 'Att någon skickar salt med posten', 'Att någon tar bort saltet'],
     '– Kan du skicka saltet? frågar hon.', 'ここでの「skicka」は、{食卓|しょくたく}で{塩|しお}を{取|と}って{渡|わた}してもらうという{意味|いみ}です。'),
  tf('q3', 'detail', 'Vid middagen sörplar alla soppan.', False,
     'I Japan sörplar man nudlar, men här sörplar ingen soppan.', 'ここでは{誰|だれ}もスープをすすりません。'),
  ch('q4', 'detail', 'Hur lagar Eriks mamma soppan?', ['Den får koka lugnt på spisen', 'Den står i ugnen', 'Hon köper den färdig', 'Den kokar mycket kraftigt'],
     'En stor gryta med soppa får sjuda på spisen.', 'スープはコンロの{上|うえ}で{弱火|よわび}で{煮|に}ています。'),
  tf('q5', 'inference', 'Eriks mamma tycker om att Aiko säger tack för maten.', True,
     '– Du kan redan svenskt bordsskick, säger hon.', '{喜|よろこ}んで、もうスウェーデンのテーブルマナーがわかっていると{言|い}っています。'),
 ])
conv = ('Ni pratar om bordsskick och samtal vid matbordet: vad man säger och gör i Sverige och i Japan, vad som är oartigt, och vanliga samtalsämnen.',
 ['Vad säger man i Japan före och efter maten?', 'Vad är oartigt vid bordet i Japan men okej i Sverige, eller tvärtom?', 'Vad pratar man om vid middagen hemma hos dig?', 'Har du varit med om en pinsam situation vid ett matbord?'])
v2(269, 'samtal-vid-matbordet', 'Matbordets samtal', '{食卓|しょくたく}での{会話|かいわ}',
   'Lär dig vad man säger och gör vid ett svenskt matbord: be någon skicka något, tacka för maten och undvika det som är oartigt.',
   'スウェーデンの{食卓|しょくたく}で{言|い}うことやすることを{学|まな}び、{物|もの}を{取|と}ってもらったり、ごちそうさまと{言|い}ったり、{失礼|しつれい}なことを{避|さ}けたりできるようになります。',
   'B1', reading, conv, tags=['mat'])

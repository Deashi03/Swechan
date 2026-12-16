import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.helsyskon.1', explanation={'sv': 'Helsyskon är syskon som har samma mamma och samma pappa. Ordet används mest när man vill skilja dem från halvsyskon, som bara har en förälder gemensamt. I vardagen säger man oftast bara syskon, men i familjer där föräldrarna har fått barn med en ny partner kan det vara bra att kunna vara tydlig.',
    'ja': '「helsyskon」は、{母親|ははおや}も{父親|ちちおや}も{同|おな}じきょうだいのことです。{親|おや}が{一人|ひとり}だけ{共通|きょうつう}する「halvsyskon」と{区別|くべつ}したいときにおもに{使|つか}います。ふだんは{単|たん}に「syskon」と{言|い}いますが、{親|おや}が{新|あたら}しいパートナーとの{間|あいだ}にも{子|こ}どもがいる{家族|かぞく}では、はっきり{言|い}い{分|わ}けられると{便利|べんり}です。'})

reading = ('Fem syskon i ett hus', [
 'Lisa är nitton år och kommer från en stor syskonskara. Hon har en storasyster, Ida, och en lillasyster, Elin. De tre är helsyskon. Dessutom har hon två halvsyskon, eftersom hennes pappa har barn med sin nya fru.',
 'Det yngsta barnet, Albin, är bara fem år. Han är sladdbarn och föddes när Lisa var fjorton. Alla syskonen tycker mycket om honom, och han får nästan alltid som han vill.',
 'När alla är hemma på jul blir det ofta syskonbråk. Ida och Elin bråkar om vem som ska få sova i det största rummet. Albin springer till pappa och skvallrar när någon har tagit en pepparkaka för mycket.',
 '– Ni är som katt och hund, säger pappa och skakar på huvudet. Men Lisa vet att det också finns mycket syskonkärlek i familjen.',
 'När Lisa flyttade till Lund för att plugga hjälpte alla syskonen till. Ida bar lådor, Elin målade en tavla till hennes nya rum, och Albin gav henne sin bästa leksak. – Så att du inte blir ensam, sa han.',
 ], [
  ch('q1', 'detail', 'Hur många helsyskon har Lisa?', ['Två', 'Ett', 'Tre', 'Fyra'],
     'De tre är helsyskon.', 'リサとイーダとエリンの3{人|にん}は、{両親|りょうしん}が{同|おな}じきょうだいです。'),
  ch('q2', 'usage', 'Varför är Albin ett sladdbarn?', ['Han föddes många år efter de andra.', 'Han är äldst av alla.', 'Han har en annan mamma.', 'Han bor inte hemma.'],
     'Han är sladdbarn och föddes när Lisa var fjorton.', 'アルビンは、リサが14{歳|さい}のときに{生|う}まれた、{年|とし}の{離|はな}れた{末|すえ}っ{子|こ}です。'),
  tf('q3', 'detail', 'Ida och Elin bråkar om vem som ska få det största rummet.', True,
     'Ida och Elin bråkar om vem som ska få sova i det största rummet.', 'イーダとエリンは、{誰|だれ}がいちばん{大|おお}きい{部屋|へや}で{寝|ね}るかでけんかします。'),
  ch('q4', 'detail', 'Vad gör Albin när någon har tagit en pepparkaka för mycket?', ['Han skvallrar för pappa.', 'Han tar en själv.', 'Han börjar gråta.', 'Han säger ingenting.'],
     'Albin springer till pappa och skvallrar när någon har tagit en pepparkaka för mycket.', 'アルビンはお{父|とう}さんのところへ{走|はし}って{行|い}き、{告|つ}げ{口|ぐち}します。'),
  tf('q5', 'inference', 'Syskonen bryr sig om varandra trots att de bråkar.', True,
     'Men Lisa vet att det också finns mycket syskonkärlek i familjen.', 'けんかはしても、{家族|かぞく}にはきょうだい{愛|あい}がたくさんあります。'),
 ])
conv = ('Ni pratar om syskon och om hur det är att växa upp med eller utan syskon.',
 ['Har du syskon? Är du äldst, yngst eller mittemellan?', 'Vad bråkade du och dina syskon om när ni var små?', 'Skvallrade du för dina föräldrar som barn?', 'Är stora syskonskaror vanliga i Japan i dag?'])
v2(68, 'syskon-och-syskonbrak', 'Syskon och syskonbråk', 'きょうだいときょうだいげんか',
   'Lär dig berätta om dina syskon, om ni har samma föräldrar och om hur ni bråkar och tycker om varandra.',
   '{自分|じぶん}のきょうだいについて、{両親|りょうしん}が{同|おな}じかどうか、どんなふうにけんかしたり{仲|なか}よくしたりするかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'familj', 'syskon'])

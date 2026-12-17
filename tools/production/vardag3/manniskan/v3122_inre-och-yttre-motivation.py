import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.uppvarvad.1', usageNote={'sv': 'Uppvarvad handlar om för mycket energi i kroppen, ofta efter något roligt eller spännande. Nervositet är mer en oro inför något som ska hända. Att stressa upp sig betyder att man blir stressad, ofta mer än det behövs.', 'ja': 'uppvarvad は、{楽|たの}しいことやわくわくすることの{後|あと}などに、{体|からだ}にエネルギーがありすぎる{状態|じょうたい}です。nervositet は、これから{起|お}こることへの{不安|ふあん}です。stressa upp sig は、{必要|ひつよう}{以上|いじょう}にあせることです。'}, synonyms=[{'senseId': 's.stresspåslag.1', 'relation': 'near'}])
reading = ('Varför svenska?', [
 'Varför lär sig Aiko svenska? När hon kom till Sverige var hennes motivation mest yttre motivation: hon behövde språket för att få jobb.',
 'Men nu är det annorlunda. Hon har inre motivation. Hon är nyfiken på kulturen, och hennes nyfikenhet gör att hon vill lära sig mer. Att läsa svenska böcker har blivit lustfyllt.',
 'Hennes lärare säger att inre motivation är den starkaste drivkraften. – Den som drivs av glädje och intresse orkar längre än den som bara vill ha betyg eller pengar.',
 'Ibland är Aiko omotiverad, till exempel när det är mycket att plugga. Då brukar Erik påminna henne om hur långt hon har kommit, och det kan sporra henne att fortsätta.',
 'Inför det stora provet i maj pluggar hon för mycket. På kvällarna är hon så uppvarvad att hon inte kan somna. Hon är lättirriterad och blir arg på barnen för små saker. – Du är irritabel för att du är trött, säger Erik. Ta en paus i kväll.',
 'Aiko lyssnar på honom. Hon går en lång promenad och sover gott. Dagen efter är hon glad igen. – Jag brinner för språk, säger hon. Men jag behöver vila också.'],
 [ch('q1', 'detail', 'Vad var Aikos motivation när hon kom till Sverige?', ['Hon behövde språket för att få jobb', 'Hon ville läsa böcker', 'Hon tyckte om svensk musik', 'Hennes mamma ville det'],
     'När hon kom till Sverige var hennes motivation mest yttre motivation: hon behövde språket för att få jobb.', 'スウェーデンに{来|き}たときは、{仕事|しごと}を{得|え}るために{言葉|ことば}が{必要|ひつよう}だったので、{外発的|がいはつてき}な{動機|どうき}でした。'),
  tf('q2', 'detail', 'Aiko har bara yttre motivation nu.', False,
     'Hon har inre motivation.', '{今|いま}のアイコには{内発的|ないはつてき}な{動機|どうき}があります。'),
  ch('q3', 'detail', 'Vad säger läraren är den starkaste drivkraften?', ['Inre motivation', 'Pengar', 'Betyg', 'Rädsla'],
     'Hennes lärare säger att inre motivation är den starkaste drivkraften.', '{先生|せんせい}は、{内発的|ないはつてき}な{動機|どうき}が{一番|いちばん}{強|つよ}い{原動力|げんどうりょく}だと{言|い}います。'),
  ch('q4', 'usage', 'Vad betyder det att Aiko är uppvarvad på kvällarna?', ['Hon har för mycket energi och kan inte bli lugn', 'Hon är mycket trött', 'Hon fryser', 'Hon är hungrig'],
     'På kvällarna är hon så uppvarvad att hon inte kan somna.', '「uppvarvad」は、{興奮|こうふん}してエネルギーがありすぎ、{落|お}ち{着|つ}けない{状態|じょうたい}です。'),
  tf('q5', 'inference', 'Aiko blir irritabel för att hon pluggar för mycket.', True,
     '– Du är irritabel för att du är trött, säger Erik.', '{勉強|べんきょう}しすぎて{疲|つか}れているので、アイコはいらいらしています。')])
conv = ('Ni pratar om motivation och om att orka.',
 ['Varför lär du dig svenska?', 'Vad är din största drivkraft?', 'Vad gör du när du känner dig omotiverad?',
  'Blir du lättirriterad när du är trött eller stressad?'])
v3(122, 'inre-och-yttre-motivation', 'Inre och yttre motivation', '{内発的|ないはつてき}・{外発的動機|がいはつてきどうき}づけ',
   'Lär dig prata om vad som får dig att vilja göra saker, om skillnaden mellan att göra något för sin egen skull och för en belöning, och om hur trötthet påverkar humöret.',
   '{何|なに}が{自分|じぶん}をやる{気|き}にさせるのか、{自分|じぶん}のためにすることとごほうびのためにすることの{違|ちが}い、そして{疲|つか}れが{気分|きぶん}にどう{影響|えいきょう}するかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['motivation', 'stress'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.attraktion.1', usageNote={'sv': 'Attraktion är att man dras till någon. Att vara förälskad är starkare: då är man kär och tänker på personen hela tiden.',
    'ja': '「attraktion」は{誰|だれ}かに{惹|ひ}かれることです。「förälskad（{恋|こい}をしている）」はもっと{強|つよ}く、{恋|こい}をしてその{人|ひと}のことをずっと{考|かんが}えている{状態|じょうたい}です。'},
    synonyms=[{'senseId': 's.förälskelse.1', 'relation': 'near'}])

reading = ('Emma och Oskar', [
 'Emma är sexton år. Hon har en storebror och en lillasyster, så hon är mellanbarn. Hemma är det ofta mycket ljud, och Emma pratar helst med sin bästa vän Sara.',
 'I höstas började en ny kille i Emmas klass. Han heter Oskar. Han är inte bara attraktiv. Han har också en varm utstrålning, och alla i klassen tycker om honom.',
 '– Jag tror att jag har blivit kär, säger Emma till Sara en dag. Jag får fjärilar i magen när han tittar på mig. Sara skrattar. – Så Oskar är din crush? Var det kärlek vid första ögonkastet?',
 '– Nej, säger Emma. Först tyckte jag bara att han var trevlig. Men sedan hörde jag honom sjunga i skolan. Jag föll för honom på en gång. Nu är jag helt förälskad.',
 'Sara har sett hur Oskar tittar på Emma i pausen. – Jag tror att det finns en attraktion åt båda hållen, säger hon. Du borde prata med honom. Emma blir röd i ansiktet, men hon ler.',
 ], [
  ch('q1', 'detail', 'Varför är Emma mellanbarn?', ['Hon har en äldre och en yngre syster eller bror.', 'Hon har två äldre bröder.', 'Hon har inga syskon.', 'Hon är äldst av tre.'],
     'Hon har en storebror och en lillasyster, så hon är mellanbarn.', 'エマには{兄|あに}と{妹|いもうと}がいるので、{真|ま}ん{中|なか}の{子|こ}です。'),
  ch('q2', 'usage', 'Vad betyder det att Oskar har en varm utstrålning?', ['Andra känner sig glada och trygga nära honom.', 'Han har alltid varma kläder.', 'Han är ofta sjuk.', 'Han tycker om sol.'],
     'Han har också en varm utstrålning, och alla i klassen tycker om honom.', 'オスカルには{温|あたた}かい{雰囲気|ふんいき}があり、クラスのみんなが{彼|かれ}を{好|す}きです。'),
  tf('q3', 'detail', 'Emma blev kär i Oskar så fort hon såg honom.', False,
     'Först tyckte jag bara att han var trevlig.', 'エマは{最初|さいしょ}、オスカルをただ{感|かん}じのいい{人|ひと}だと{思|おも}っていました。{一目|ひとめ}ぼれではありません。'),
  ch('q4', 'detail', 'När föll Emma för Oskar?', ['När hon hörde honom sjunga.', 'När han kom till klassen.', 'När han sa hej till henne.', 'När de åt lunch.'],
     'Men sedan hörde jag honom sjunga i skolan.', 'オスカルが{学校|がっこう}で{歌|うた}うのを{聞|き}いて、エマは{彼|かれ}を{好|す}きになりました。'),
  tf('q5', 'inference', 'Sara tror att Oskar också tycker om Emma.', True,
     '– Jag tror att det finns en attraktion åt båda hållen, säger hon.', 'サラは、{二人|ふたり}がお{互|たが}いに{惹|ひ}かれ{合|あ}っていると{思|おも}っています。'),
 ])
conv = ('Ni pratar om att bli kär och om kärlek i filmer och i livet.',
 ['Tror du på kärlek vid första ögonkastet?', 'Hur märker man att man har blivit kär?', 'Vad gör att en person har en bra utstrålning?', 'Pratar unga om sin crush på samma sätt i Japan och i Sverige?'])
v2(9, 'att-bli-kar', 'Att bli kär', '{恋|こい}をする',
   'Lär dig berätta att du har blivit kär och beskriva hur det känns och vad du tycker om hos en person.',
   '{恋|こい}をしたことを{伝|つた}え、どんな{気持|きも}ちか、{相手|あいて}のどこが{好|す}きかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'känslor', 'relationer'])

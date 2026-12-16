import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.städskåp.1', examples=[{'sv': 'Dammsugaren står i städskåpet.', 'ja': '{掃除機|そうじき}は{掃除用具入|そうじようぐい}れにあります。'}])
reading = ('Städskåpet', [
 'Aiko och Erik ska storstäda hemma på lördag. De öppnar städskåpet för att se vad de har.',
 'Där finns gamla trasor, en dammtrasa för allt damm på hyllorna och en skurborste för golvet i badrummet.',
 'I köket finns en disktrasa och en diskborste vid diskbänken. – I Japan diskar vi ofta med en svamp, säger Aiko. Svenskar använder diskborste.',
 'Erik har köpt många olika rengöringsmedel. – Vi behöver inte så många, säger Aiko. Allrengöring räcker till det mesta, och diskmedel till disken.',
 'Medlet till toaletten är starkt. Aiko tar på sig gummihandskar innan hon använder det. Medlet till fönstren finns i en sprayflaska.',
 'Till sist torkar Erik bordsskivan på köksbordet med en blöt trasa. Efter tre timmar är allt rent. – Nu ska vi bara hålla det rent, säger han.'],
 [ch('q1', 'detail', 'Vad använder de till dammet på hyllorna?', ['En dammtrasa', 'En skurborste', 'Diskmedel', 'En sprayflaska'],
     'Där finns gamla trasor, en dammtrasa för allt damm på hyllorna och en skurborste för golvet i badrummet.', '{棚|たな}のほこりには、ほこり{取|と}りを{使|つか}います。'),
  ch('q2', 'detail', 'Vad diskar man ofta med i Japan, enligt Aiko?', ['En svamp', 'En diskborste', 'En skurborste', 'En dammtrasa'],
     '– I Japan diskar vi ofta med en svamp, säger Aiko.', 'アイコによると、{日本|にほん}ではスポンジで{食器|しょっき}を{洗|あら}うことが{多|おお}いです。'),
  tf('q3', 'detail', 'Aiko tycker att de behöver många olika rengöringsmedel.', False,
     'Allrengöring räcker till det mesta, och diskmedel till disken.', 'アイコは、たいていは{万能洗剤|ばんのうせんざい}で{十分|じゅうぶん}だと{言|い}っています。'),
  ch('q4', 'usage', 'Varför tar Aiko på sig gummihandskar?', ['För att skydda händerna mot det starka medlet', 'För att det är kallt', 'För att diska med svamp', 'För att torka damm'],
     'Aiko tar på sig gummihandskar innan hon använder det.', 'トイレ{用|よう}の{洗剤|せんざい}は{強|つよ}いので、ゴム{手袋|てぶくろ}で{手|て}を{守|まも}ります。'),
  tf('q5', 'inference', 'Det tog lång tid att städa.', True,
     'Efter tre timmar är allt rent.', '{掃除|そうじ}に3{時間|じかん}かかったので、{時間|じかん}がかかりました。')])
conv = ('Ni pratar om städredskap och rengöringsmedel: vad du använder, skillnader mellan Sverige och Japan, och miljövänlig städning.',
 ['Vilka städredskap har du hemma?', 'Diskar du med svamp eller diskborste?', 'Hur många rengöringsmedel har du? Behöver man så många?', 'Vad tycker du är jobbigast att städa?'])
v3(53, 'stadredskap-och-rengoringsmedel', 'Städredskap och rengöringsmedel', '{掃除道具|そうじどうぐ}と{洗剤|せんざい}',
   'Du lär dig vad städredskapen och rengöringsmedlen heter, vad man använder dem till och hur man hanterar starka medel på ett säkert sätt.',
   '{掃除道具|そうじどうぐ}と{洗剤|せんざい}の{名前|なまえ}、{何|なに}に{使|つか}うか、そして{強|つよ}い{洗剤|せんざい}を{安全|あんぜん}に{扱|あつか}う{方法|ほうほう}を{学|まな}びます。',
   'B1', reading, conv, tags=['hemmet', 'städning'])

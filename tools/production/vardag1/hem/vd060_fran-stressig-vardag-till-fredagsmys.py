import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.fredagsmys.1', examples=[{'sv': 'Vi har fredagsmys med tacos framför tv:n.', 'ja': 'テレビの{前|まえ}でタコスを{食|た}べて、{金曜日|きんようび}の{夜|よる}をくつろぎます。'}])
reading = ('En lång vecka', [
 'Jonas och Lisa har en stressig vecka. På morgnarna har de bara tid för en kopp snabbkaffe och en smörgås. Lisa lägger bröd i brödrosten, och Jonas letar efter sina nycklar.',
 'På kvällarna är de trötta, och ingen vill laga mat. – Ska vi ta hämtmat? frågar Jonas på torsdagen. Men Lisa vill vänta till fredag.',
 'På fredag kväll har de fredagsmys. De köper två pizzor och äter dem framför tv:n. Till kaffet tar Lisa en dammsugare, den gröna kakan med choklad.',
 'På lördag ska de äta ute med några vänner. Det är roligt att äta i sällskap, och alla pratar och skrattar.',
 'Men när Jonas berättar att han har köpt en hund, blir det tystnad vid bordet. Lisa visste ingenting. Sedan börjar hon skratta. – Då får vi ännu mer att göra på morgnarna, säger hon.'],
 [ch('q1', 'detail', 'Vad dricker Jonas och Lisa på morgnarna?', ['Snabbkaffe', 'Te', 'Mjölk', 'Vatten'],
     'På morgnarna har de bara tid för en kopp snabbkaffe och en smörgås.', '{朝|あさ}はインスタントコーヒーとサンドイッチの{時間|じかん}しかありません。'),
  tf('q2', 'usage', 'Jonas vill laga mat själv på torsdagen.', False,
     '– Ska vi ta hämtmat? frågar Jonas på torsdagen.', 'ヨナスは{料理|りょうり}をせず、{店|みせ}で{買|か}って{持|も}ち{帰|かえ}ろうと{言|い}っています。'),
  ch('q3', 'detail', 'Vad gör de på fredag kväll?', ['De äter pizza framför tv:n.', 'De äter ute med vänner.', 'De lagar mat tillsammans.', 'De går och lägger sig tidigt.'],
     'De köper två pizzor och äter dem framför tv:n.', 'ピザを2{枚|まい}{買|か}って、テレビの{前|まえ}で{食|た}べます。'),
  tf('q4', 'usage', 'Dammsugaren som Lisa tar till kaffet är en kaka.', True,
     'Till kaffet tar Lisa en dammsugare, den gröna kakan med choklad.', 'ここでの「dammsugare」は{掃除機|そうじき}ではなく、チョコレートのついた{緑|みどり}のお{菓子|かし}です。'),
  ch('q5', 'inference', 'Varför blir det tyst vid bordet?', ['Lisa visste inte om hunden.', 'Maten var inte god.', 'Alla var trötta.', 'Vännerna var arga.'],
     'Lisa visste ingenting.', 'リサは{犬|いぬ}のことを{何|なに}も{知|し}らなかったので、みんな{驚|おどろ}いて{黙|だま}ったのです。')])
conv = ('Ni pratar om stressiga vardagar och om hur man tar det lugnt i slutet av veckan.',
 ['Hur ser en stressig morgon ut för dig?', 'Vad äter du när du inte orkar laga mat?',
  'Har man något som liknar fredagsmys i Japan?', 'Äter du hellre ute med vänner eller hemma i lugn och ro?'])
vd(60, 'fran-stressig-vardag-till-fredagsmys', 'Från stressig vardag till fredagsmys', 'あわただしい{毎日|まいにち}から{金曜日|きんようび}のくつろぎへ',
   'Lär dig berätta om en stressig vecka, om att ta hämtmat och om att ha det skönt hemma eller äta ute med andra.',
   'あわただしい{一週間|いっしゅうかん}、テイクアウト、{家|いえ}でくつろぐことや{人|ひと}と{外食|がいしょく}することについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'vardag'])

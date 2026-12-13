import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.levande-ljus.1', defSv='Riktiga ljus som brinner, inte elektriska.')

reading = ('Middag på balkongen', [
 'Aiko och Erik har bjudit Karin och Johan på middag. De ska äta ute på balkongen, för kvällen är varm. Det finns sittplatser för sex, och Mia och Leo får hjälpa till att duka.',
 'Mia lägger ut tallrikarna. – Ska vi ha djupa eller flata tallrikar? frågar hon. – Flata, säger Erik. Vi ska äta fisk och potatis, inte soppa. Gaffeln ligger till vänster om tallriken och kniven till höger.',
 'Leo gör en bordsdekoration av blommor från balkongen. Aiko tänder två levande ljus. Brödet lägger hon på ett brödfat mitt på bordet.',
 'Karin och Johan kommer med sin dotter, som bara är två år. Aiko ser att flaskan med diskmedel står framme och ställer in den i ett barnsäkert skåp.',
 'Under middagen bränner sig Leo på ett av ljusen. Erik tar honom snabbt till köket och kyler ner fingret med kallt vatten. Sedan är allt bra igen, och alla äter vidare.',
 ], [
  ch('q1', 'detail', 'Var äter de middag?', ['På balkongen', 'I köket', 'I trädgården', 'På en restaurang'],
     'De ska äta ute på balkongen, för kvällen är varm.', '{夜|よる}が{暖|あたた}かいので、ベランダで{食|た}べます。'),
  ch('q2', 'usage', 'Varför vill Erik ha flata tallrikar?', ['De ska äta fisk och potatis, inte soppa.', 'Flata tallrikar är finare.', 'De har inga djupa tallrikar.', 'Barnen vill det.'],
     'Vi ska äta fisk och potatis, inte soppa.', 'スープではなく{魚|さかな}とじゃがいもを{食|た}べるので、{平|ひら}たい{皿|さら}を{使|つか}います。'),
  tf('q3', 'detail', 'Kniven ligger till vänster om tallriken.', False,
     'Gaffeln ligger till vänster om tallriken och kniven till höger.', 'フォークは{皿|さら}の{左|ひだり}、ナイフは{右|みぎ}です。'),
  ch('q4', 'inference', 'Varför ställer Aiko in flaskan i ett barnsäkert skåp?', ['Ett litet barn är på besök.', 'Skåpet är nytt.', 'Hon ska diska senare.', 'Flaskan är tom.'],
     'Aiko ser att flaskan med diskmedel står framme och ställer in den i ett barnsäkert skåp.', '2{歳|さい}の{子|こ}どもが{来|き}ているので、{洗剤|せんざい}をチャイルドロックつきの{戸棚|とだな}にしまいます。'),
  tf('q5', 'usage', 'Erik kyler ner Leos finger med kallt vatten.', True,
     'Erik tar honom snabbt till köket och kyler ner fingret med kallt vatten.', 'エリックはレオの{指|ゆび}を{冷|つめ}たい{水|みず}で{冷|ひ}やします。'),
 ])
conv = ('Ni pratar om att duka och bjuda gäster på middag.',
 ['Hur dukar man ett bord för gäster i Japan? Och i Sverige?', 'Brukar du ha levande ljus på bordet?', 'Vad gör du för att det ska vara säkert hemma när det kommer små barn?', 'Äter du gärna ute på en balkong eller i en trädgård?'])
v2(25, 'duka-till-middag-pa-balkongen', 'Duka till middag på balkongen', 'ベランダでの{夕食|ゆうしょく}の{食卓|しょくたく}の{準備|じゅんび}',
   'Lär dig berätta hur du dukar ett bord för gäster, säga var sakerna ska ligga och vad man gör för att det ska vara säkert.',
   'お{客|きゃく}さんのために{食卓|しょくたく}を{整|ととの}える{手順|てじゅん}を{話|はな}し、{物|もの}をどこに{置|お}くか、{安全|あんぜん}のために{何|なに}をするかを{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'hemmet', 'kök'])

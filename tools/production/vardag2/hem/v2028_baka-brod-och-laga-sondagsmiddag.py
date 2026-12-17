import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.filé.1', examples=[{'sv': 'Filén är mör och god.', 'ja': 'ヒレ{肉|にく}はやわらかくておいしいです。'}])

reading = ('En helg med mat', [
 'På lördag morgon bakar Erik bröd. Han blandar mjöl, vatten och jäst och låter degen jäsa i en timme. Sedan strör han sesam och linfrön över bröden innan de går in i ugnen.',
 'Aiko äter müsli till frukost. Hon tar en näve nötter och lägger i skålen. – Det blir godare så, säger hon.',
 'På söndag kommer Eriks föräldrar på middag. Erik funderar länge: ska han göra en stor stek eller en filé? Han väljer en filé, för den är mör och går snabbt att laga.',
 'Eriks mamma äter inte kött längre. Därför gör Aiko en rätt med bönor till henne. – Man kan ersätta kött med bönor i många rätter, säger Aiko.',
 'Innan föräldrarna åker hem säger Eriks pappa: – På torsdag får ni komma till oss. Då blir det ärtsoppa, som vanligt.',
 ], [
  ch('q1', 'detail', 'Hur länge får degen jäsa?', ['En timme', 'Tio minuter', 'En hel natt', 'Tre timmar'],
     'Han blandar mjöl, vatten och jäst och låter degen jäsa i en timme.', 'エリックは{生地|きじ}を1{時間|じかん}{発酵|はっこう}させます。'),
  ch('q2', 'usage', 'Vad gör Erik med sesam och linfrön?', ['Han strör dem över bröden.', 'Han äter dem till frukost.', 'Han kokar dem.', 'Han ger dem till Aiko.'],
     'Sedan strör han sesam och linfrön över bröden innan de går in i ugnen.', 'オーブンに{入|い}れる{前|まえ}に、パンの{上|うえ}にごまと{亜麻仁|あまに}をふりかけます。'),
  tf('q3', 'detail', 'Erik väljer att göra en stor stek.', False,
     'Han väljer en filé, för den är mör och går snabbt att laga.', 'エリックはやわらかくてすぐ{料理|りょうり}できるヒレ{肉|にく}を{選|えら}びます。'),
  ch('q4', 'inference', 'Varför gör Aiko en rätt med bönor?', ['Eriks mamma äter inte kött.', 'Bönor är billigare.', 'Erik tycker inte om filé.', 'Det finns inget kött i affären.'],
     'Eriks mamma äter inte kött längre.', 'エリックのお{母|かあ}さんはもう{肉|にく}を{食|た}べないので、アイコは{豆|まめ}の{料理|りょうり}を{作|つく}ります。'),
  tf('q5', 'inference', 'Eriks föräldrar brukar äta ärtsoppa på torsdagar.', True,
     'Då blir det ärtsoppa, som vanligt.', '「いつものように」と{言|い}っているので、{木曜日|もくようび}にはよくエンドウ{豆|まめ}のスープを{食|た}べています。'),
 ])
conv = ('Ni pratar om mat på helgen: att baka, laga middag och äta tillsammans med familjen.',
 ['Brukar du baka bröd? Vad har du i det?', 'Vad äter du till frukost en vanlig dag?', 'Vad lagar man i Japan när familjen kommer på middag?', 'Har du ätit ärtsoppa? Vad tycker du om den?'])
v2(28, 'baka-brod-och-laga-sondagsmiddag', 'Baka bröd och laga söndagsmiddag', 'パン{作|づく}りと{日曜日|にちようび}の{夕食|ゆうしょく}',
   'Lär dig berätta hur du bakar och lagar mat på helgen och hur du kan byta en sak mot en annan i en rätt.',
   '{週末|しゅうまつ}にパンを{焼|や}いたり{料理|りょうり}をしたりする{様子|ようす}を{話|はな}し、{料理|りょうり}の{材料|ざいりょう}をほかのものに{替|か}える{言|い}い{方|かた}を{学|まな}びます。',
   'B1', reading, conv, tags=['vardag', 'mat', 'matlagning'])

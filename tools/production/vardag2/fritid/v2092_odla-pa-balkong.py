import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.binda-upp.1', defSv='Sätta fast en växt vid en pinne eller ett snöre, så att den står upp och inte går sönder.',
    defJa='{植物|しょくぶつ}が{倒|たお}れたり{折|お}れたりしないように、{棒|ぼう}やひもに{結|むす}びつける。')

reading = ('En trädgård på sjätte våningen', [
 'Kenji och Saki bor i en lägenhet mitt i staden. De har ingen trädgård, men de har en liten balkong i söderläge. Där har de börjat odla. Balkongen är solig hela dagen, men den är också vindutsatt, eftersom den ligger på sjätte våningen.',
 'Längs räcket hänger balkonglådor med blommor och kryddor. Från taket hänger två amplar med små tomater som växer nedåt. I ett hörn står en odlingssäck med potatis. Krukorna är självbevattnande, så Kenji och Saki behöver bara vattna två gånger i veckan.',
 'Största delen av balkongen tar tomatplantorna. När de blev höga satte Saki en stödpinne bredvid varje planta och band upp dem med mjukt snöre. Annars hade vinden kunnat bryta dem. Kenji odlar också chili, som han förodlade under en växtlampa på fönsterbrädan redan i februari.',
 'Den bästa grönsaken på balkongen är plocksalladen. Kenji och Saki plockar några blad varje kväll, och nya blad växer hela sommaren. Bara i det skuggiga hörnet vid dörren vill ingenting växa.',
 'Stadsodling har blivit mycket populärt i Sverige. Nästa år vill Kenji och Saki också hyra en kolonilott. – Men balkongen behåller vi, säger Saki. Det är så skönt att sitta här bland växterna efter jobbet.',
 ], [
  ch('q1', 'usage', 'Varför är balkongen vindutsatt?', ['Den ligger på sjätte våningen', 'Den ligger i söderläge', 'Den har amplar', 'Den är skuggig'],
     'Balkongen är solig hela dagen, men den är också vindutsatt, eftersom den ligger på sjätte våningen.', '6{階|かい}にあるので、ベランダには{風|かぜ}が{強|つよ}く{当|あ}たります。'),
  ch('q2', 'detail', 'Varför behöver Kenji och Saki bara vattna två gånger i veckan?', ['Krukorna är självbevattnande', 'Det regnar varje dag', 'Växterna behöver inget vatten', 'Grannen vattnar åt dem'],
     'Krukorna är självbevattnande, så Kenji och Saki behöver bara vattna två gånger i veckan.', '{鉢|はち}が{底面給水式|ていめんきゅうすいしき}なので、{水|みず}やりは{週|しゅう}に{二回|にかい}だけで{済|す}みます。'),
  ch('q3', 'detail', 'Varför band Saki upp tomatplantorna?', ['Annars hade vinden kunnat bryta dem', 'De var sjuka', 'De behövde mer sol', 'Det var för kallt'],
     'Annars hade vinden kunnat bryta dem.', '{結|ゆ}わえなければ、{風|かぜ}で{折|お}れてしまったかもしれないからです。'),
  tf('q4', 'detail', 'Det växer bra i det skuggiga hörnet vid dörren.', False,
     'Bara i det skuggiga hörnet vid dörren vill ingenting växa.', 'ドアのそばの{日陰|ひかげ}の{隅|すみ}では、{何|なに}も{育|そだ}ちません。'),
  tf('q5', 'inference', 'Kenji och Saki tänker sluta odla på balkongen när de får en kolonilott.', False,
     '– Men balkongen behåller vi, säger Saki.', 'サキは、{市民農園|しみんのうえん}を{借|か}りてもベランダはそのまま{使|つか}うと{言|い}っています。'),
 ])
conv = ('Ni pratar om att odla på balkongen eller i fönstret.',
 ['Odlar du något hemma? Vad?', 'Vilka växter passar på en vindutsatt balkong?', 'Är det vanligt att odla på balkongen i Japan?', 'Vad skulle du vilja odla om du hade en kolonilott?'])
v2(92, 'odla-pa-balkong', 'Odla på balkong', 'ベランダ{菜園|さいえん}',
   'Lär dig berätta vad och hur du odlar på en balkong, och vad man gör när det blåser mycket eller är för varmt.',
   'ベランダで{何|なに}をどのように{育|そだ}てているか、{風|かぜ}が{強|つよ}いときや{暑|あつ}すぎるときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'odling', 'balkong'])

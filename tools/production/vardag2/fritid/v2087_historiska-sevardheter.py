import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.besöka.1', examples=[{'sv': 'I somras besökte vi en gammal borg.', 'ja': 'この{夏|なつ}、{私|わたし}たちは{古|ふる}いお{城|しろ}を{訪|おとず}れました。'},
                            {'sv': 'Hon besöker sin mormor varje söndag.', 'ja': '{彼女|かのじょ}は{毎週|まいしゅう}{日曜日|にちようび}におばあさんを{訪|たず}ねます。'}],
    frame={'subject': 'Vi', 'complement': 'en gammal kyrka'})
fix('s.turist.1', examples=[{'sv': 'På sommaren kommer många turister till ön.', 'ja': '{夏|なつ}には{多|おお}くの{観光客|かんこうきゃく}がその{島|しま}にやって{来|き}ます。'}])

reading = ('En dag i Visby', [
 'Kenji och Sara har semester på Gotland. I dag ska de besöka Visby. Staden är en av Sveriges mest berömda sevärdheter, och varje sommar kommer många turister hit.',
 'Visby är ett världsarv och en viktig del av Sveriges kulturarv. Runt den gamla staden går en lång ringmur från medeltiden. Muren är väl bevarad, och Sara tar många bilder av den.',
 'Inne i staden finns ruiner av flera medeltida kyrkor. Vid ruinerna står informationsskyltar som berättar om historiska händelser och om hur kyrkorna såg ut förr. Bara en av de gamla kyrkorna i staden används fortfarande.',
 'Klockan två går de på en guidad tur. Guiden berättar om hur människor bodde och arbetade i staden för länge sedan. Det är många besökare i gruppen, men alla hör vad guiden säger.',
 'På kvällen sitter Kenji och Sara på en bänk vid muren och tittar på solen. – Vi har upplevt så mycket i dag, säger Kenji. – Ja, och nästa gång vill jag se de gamla kyrkorna ute på landet, säger Sara.',
 ], [
  ch('q1', 'detail', 'Var har Kenji och Sara semester?', ['På Gotland', 'I Stockholm', 'På Öland', 'I Norrland'],
     'Kenji och Sara har semester på Gotland.', 'ケンジとサラはゴットランド{島|とう}で{休暇|きゅうか}を{過|す}ごしています。'),
  ch('q2', 'detail', 'Vad går runt den gamla staden?', ['En lång ringmur från medeltiden', 'En bred flod', 'En ny väg', 'En hög skog'],
     'Runt den gamla staden går en lång ringmur från medeltiden.', '{古|ふる}い{町|まち}の{周|まわ}りには、{中世|ちゅうせい}の{長|なが}い{城壁|じょうへき}があります。'),
  ch('q3', 'usage', 'Vad berättar informationsskyltarna om?', ['Om historiska händelser och om hur kyrkorna såg ut', 'Om vägen till hotellet', 'Om priset på den guidade turen', 'Om vädret i morgon'],
     'Vid ruinerna står informationsskyltar som berättar om historiska händelser och om hur kyrkorna såg ut förr.', '{説明|せつめい}パネルには、{歴史的|れきしてき}な{出来事|できごと}や、{昔|むかし}の{教会|きょうかい}の{様子|ようす}が{書|か}いてあります。'),
  tf('q4', 'detail', 'Kenji och Sara går runt i staden utan guide hela dagen.', False,
     'Klockan två går de på en guidad tur.', '2{時|じ}に{二人|ふたり}はガイドツアーに{参加|さんか}します。'),
  tf('q5', 'inference', 'Sara vill se fler historiska sevärdheter.', True,
     '– Ja, och nästa gång vill jag se de gamla kyrkorna ute på landet, säger Sara.', 'サラは{次|つぎ}に、{田舎|いなか}の{古|ふる}い{教会|きょうかい}を{見|み}たいと{言|い}っています。'),
 ])
conv = ('Ni pratar om historiska platser som ni har besökt eller vill besöka.',
 ['Vilken historisk plats har du besökt? Vad upplevde du där?', 'Vilka sevärdheter i Japan skulle du visa en svensk turist?', 'Tycker du om guidade turer, eller går du hellre själv?', 'Läser du informationsskyltar när du är på museum eller vid en sevärdhet?'])
v2(87, 'historiska-sevardheter', 'Historiska sevärdheter', '{歴史的|れきしてき}な{名所|めいしょ}',
   'Lär dig berätta om ett besök vid en historisk plats, vad du såg och upplevde, och förstå information för turister.',
   '{歴史的|れきしてき}な{場所|ばしょ}を{訪|おとず}れたときに{見|み}たことや{体験|たいけん}したことを{話|はな}し、{観光客|かんこうきゃく}{向|む}けの{案内|あんない}がわかるようになります。',
   'B1', reading, conv, tags=['fritid', 'resor', 'historia'])

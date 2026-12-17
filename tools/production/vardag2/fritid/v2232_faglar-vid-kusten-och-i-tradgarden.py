import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.svala.1', defSv='En liten snabb fågel med mörkblå rygg och lång kluven svans. Den fångar insekter i luften.',
    usageNote={'sv': 'Den vanligaste svalan i Sverige har röd hals och mycket lång svans.',
               'ja': 'スウェーデンで{最|もっと}も{多|おお}いツバメは、のどが{赤|あか}く、{尾|お}がとても{長|なが}いです。'})

reading = ('Hos mormor vid kusten', [
 'Naoko hälsar på Johans mormor Ingrid, som bor i ett litet hus vid kusten. Ingrid tycker mycket om fåglar, och på morgonen går de ner till hamnen.',
 'På bryggan sitter en mås och väntar på fisk. Bredvid den står en stor trut med en röd fläck på den gula näbben. – Trutarna är inte rädda för människor, säger Ingrid. De tar gärna en smörgås ur handen.',
 'Ute på en sten sitter tre svarta skarvar och torkar vingarna. Över vattnet flyger tärnor, och ibland dyker de rakt ner och kommer upp med en liten fisk. Längre ut ligger en lom djupt i vattnet.',
 'På en äng vid stranden betar en grupp grågäss. Naoko tittar på deras fötter. – De har simhud mellan tårna, som änderna, säger hon.',
 'När de kommer hem flyger svalorna lågt över gården. Ingrid visar fågelholken på björken, där talgoxar bor varje vår. – På vintern hänger jag upp talgbollar, säger hon. Då kommer småfåglarna hit varje dag.',
 ], [
  ch('q1', 'detail', 'Hur ser man att det är en trut och inte en vanlig mås?', ['Den har en röd fläck på näbben.', 'Den är helt svart.', 'Den har simhud.', 'Den sitter på en sten.'],
     'Bredvid den står en stor trut med en röd fläck på den gula näbben.', 'その{大|おお}きなカモメは、{黄色|きいろ}いくちばしに{赤|あか}い{斑点|はんてん}があります。'),
  ch('q2', 'detail', 'Vad gör skarvarna på stenen?', ['De torkar vingarna.', 'De bygger bo.', 'De äter gräs.', 'De sover.'],
     'Ute på en sten sitter tre svarta skarvar och torkar vingarna.', '{岩|いわ}の{上|うえ}で{翼|つばさ}を{乾|かわ}かしています。'),
  ch('q3', 'usage', 'Vad hjälper simhuden fåglarna med?', ['Att simma', 'Att flyga högt', 'Att se i mörkret', 'Att hålla sig varma'],
     '– De har simhud mellan tårna, som änderna, säger hon.', '{水|みず}かきは{泳|およ}ぐのに{役立|やくだ}ちます。'),
  tf('q4', 'detail', 'Grågässen betar på en äng vid stranden.', True,
     'På en äng vid stranden betar en grupp grågäss.', 'ハイイロガンの{群|む}れが{浜辺|はまべ}のそばの{草地|くさち}で{草|くさ}を{食|た}べています。'),
  tf('q5', 'inference', 'Ingrid hjälper småfåglarna att få mat på vintern.', True,
     '– På vintern hänger jag upp talgbollar, säger hon.', '{冬|ふゆ}に{脂肪|しぼう}の{玉|たま}をつるすので、{小鳥|ことり}たちは{餌|えさ}を{食|た}べられます。'),
 ])
conv = ('Ni pratar om fåglar vid havet och i trädgården.',
 ['Vilka fåglar ser du vid havet eller vid sjöar?', 'Vad tycker du om måsar och trutar i staden?', 'Har du en fågelholk eller ett fågelbord?', 'Vilka fåglar finns vid kusten i Japan?'])
v2(232, 'faglar-vid-kusten-och-i-tradgarden', 'Fåglar vid kusten och i trädgården', '{海岸|かいがん}と{庭|にわ}の{鳥|とり}',
   'Lär dig känna igen och berätta om vanliga fåglar vid havet och hur man kan hjälpa fåglarna i trädgården.',
   '{海辺|うみべ}でよく{見|み}かける{鳥|とり}を{見分|みわ}けて{説明|せつめい}し、{庭|にわ}で{鳥|とり}を{助|たす}ける{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'fåglar'],
   factSources=[('Skarvar sitter ofta med utbredda vingar efter att de har dykt, bland annat för att torka dem.', 'Nationalencyklopedin, ”skarvar”', 'aldrig'),
                ('Gråtruten har en röd fläck på näbben.', 'Nationalencyklopedin, ”gråtrut”', 'aldrig')])

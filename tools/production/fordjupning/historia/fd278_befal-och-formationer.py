import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att leda en armé', [
 'I en armé måste någon bestämma. Befälhavaren är den som har befälet och ger order till soldaterna. I äldre tider anförde kungen ofta själv armén i slaget, men senare blev det vanligare att en general tog befälet medan kungen stannade hemma.',
 'En befälhavare måste tänka på två sätt. Strategin är den stora planen för hela kriget: vilka mål man har, var man ska slåss och hur länge kriget får pågå. Taktiken handlar om hur man vinner varje enskild strid. Ibland gick det att vinna ett krig med en klok strategi, utan att vinna ett enda stort slag.',
 'På vägen marscherade armén i en lång kolonn. Det var snabbt, men farligt, eftersom soldaterna inte kunde slåss åt sidan. År 9 gick tre romerska legioner i ett bakhåll i en skog i det som i dag är Tyskland. Fienden låg gömd längs vägen och anföll den långa kolonnen från sidan. Nästan alla romare dog.',
 'Före ett slag ställde man därför upp soldaterna i en formation, till exempel i flera täta rader. En klok befälhavare höll också en del av armén i reserv bakom raderna och skickade in den först när striden var som svårast.',
 'Om slaget gick dåligt kunde armén retirera. Det behövde inte betyda att allt var förlorat: ibland retirerade man med flit för att locka fienden in i en fälla. Annars drog man sig tillbaka till en borg. Där var tornet ofta den starkaste byggnadsdelen, och dit gick försvararna allra sist.',
 ], [
  ch('q1', 'usage', 'Vad är skillnaden mellan strategi och taktik enligt texten?', ['Strategi är planen för hela kriget, taktik handlar om varje strid', 'Strategi handlar om varje strid, taktik om hela kriget', 'Det finns ingen skillnad', 'Strategi är bara för kungar'],
     'Strategin är den stora planen för hela kriget: vilka mål man har, var man ska slåss och hur länge kriget får pågå.', '{戦略|せんりゃく}は{戦争|せんそう}{全体|ぜんたい}の{大|おお}きな{計画|けいかく}で、{戦術|せんじゅつ}は{一|ひと}つ{一|ひと}つの{戦闘|せんとう}に{勝|か}つ{方法|ほうほう}です。'),
  ch('q2', 'detail', 'Varför var det farligt att marschera i en lång kolonn?', ['Soldaterna kunde inte slåss åt sidan', 'Det gick för långsamt', 'Soldaterna blev för trötta', 'Befälhavaren kunde inte se dem'],
     'Det var snabbt, men farligt, eftersom soldaterna inte kunde slåss åt sidan.', '{兵士|へいし}たちは{横|よこ}に{向|む}かって{戦|たたか}えなかったからです。'),
  tf('q3', 'detail', 'De romerska legionerna i skogen såg fienden långt innan den anföll.', False,
     'Fienden låg gömd längs vägen och anföll den långa kolonnen från sidan.', '{敵|てき}は{道|みち}に{沿|そ}って{隠|かく}れていて、{長|なが}い{縦隊|じゅうたい}を{横|よこ}から{攻撃|こうげき}しました。'),
  ch('q4', 'detail', 'När skickade en klok befälhavare in reserven?', ['När striden var som svårast', 'Före slaget', 'När armén marscherade', 'När kriget var slut'],
     'En klok befälhavare höll också en del av armén i reserv bakom raderna och skickade in den först när striden var som svårast.', '{賢|かしこ}い{指揮官|しきかん}は{軍|ぐん}の{一部|いちぶ}を{予備|よび}として{残|のこ}し、{戦|たたか}いがいちばん{苦|くる}しいときに{送|おく}り{込|こ}みました。'),
  tf('q5', 'inference', 'En armé som retirerar har inte alltid förlorat.', True,
     'Det behövde inte betyda att allt var förlorat: ibland retirerade man med flit för att locka fienden in i en fälla.', '{退却|たいきゃく}は{必|かなら}ずしも{負|ま}けを{意味|いみ}しません。{敵|てき}を{罠|わな}におびき{寄|よ}せるために、わざと{退却|たいきゃく}することもありました。'),
 ])
conv = ('Ni pratar om hur arméer leddes förr.',
 ['Känner du till något berömt bakhåll eller slag i Japans historia?', 'Tycker du att en kung skulle anföra sin armé själv? Varför?', 'Var använder man ordet strategi i vardagen i dag?', 'Vilka egenskaper tror du att en bra befälhavare behöver?'])
fd(278, 'befal-och-formationer', 'Befäl och formationer', '{指揮|しき}と{隊形|たいけい}',
   'Lär dig berätta hur en armé leddes och ställdes upp förr, från marschen till slaget och reträtten. Du kan också förklara på svenska skillnaden mellan strategi och taktik.',
   '{昔|むかし}の{軍隊|ぐんたい}が、{行進|こうしん}から{戦闘|せんとう}、{退却|たいきゃく}まで、どのように{指揮|しき}され、{並|なら}べられたかを{説明|せつめい}できるようになります。また、{戦略|せんりゃく}と{戦術|せんじゅつ}の{違|ちが}いを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'krig'])

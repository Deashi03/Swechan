import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.älg.1', defSv='Ett mycket stort djur med långa ben som lever i skogen. Det är Sveriges största vilda djur.',
    defJa='{森|もり}にすむ、{脚|あし}の{長|なが}いとても{大|おお}きな{動物|どうぶつ}。スウェーデン{最大|さいだい}の{野生|やせい}{動物|どうぶつ}。')
fix('s.rådjur.1', defSv='Ett ganska litet, brunt djur med smala ben och en vit fläck baktill. Det lever i skogen och på öppna platser nära skogen.',
    defJa='{脚|あし}が{細|ほそ}く、お{尻|しり}に{白|しろ}い{斑点|はんてん}がある、わりと{小|ちい}さな{茶色|ちゃいろ}の{動物|どうぶつ}。{森|もり}や、{森|もり}の{近|ちか}くの{開|ひら}けた{場所|ばしょ}にすむ。')
fix('s.hare.1', defSv='Ett snabbt djur med långa öron och långa, starka bakben. Det lever fritt i skogen och på öppna platser.',
    defJa='{長|なが}い{耳|みみ}と{長|なが}くて{強|つよ}い{後|うし}ろ{脚|あし}をもつ、{足|あし}の{速|はや}い{動物|どうぶつ}。{森|もり}や{開|ひら}けた{場所|ばしょ}で{野生|やせい}で{暮|く}らす。')
fix('s.björn.1', defSv='Ett mycket stort och starkt djur med tjockt, brunt hår. Det sover under vintern.')
fix('s.räv.1', examples=[{'sv': 'Räven sprang över åkern.', 'ja': 'キツネが{畑|はたけ}を{走|はし}って{横切|よこぎ}りました。'}])
fix('s.räv.2', defSv='En person som tänker snabbt och är bra på att få andra att tro något som inte är sant. Man säger ofta en gammal räv.',
    defJa='{頭|あたま}の{回転|かいてん}が{速|はや}く、ほんとうではないことを{人|ひと}に{信|しん}じさせるのが{上手|じょうず}な{人|ひと}。よく「en gammal räv（{古|ふる}ギツネ）」と{言|い}う。')
fix('s.fjällräv.1', defSv='En liten räv med små, runda öron som lever i fjällen. På vintern är den helt vit.',
    defJa='{山岳地帯|さんがくちたい}にすむ、{小|ちい}さな{丸|まる}い{耳|みみ}をもつ{小|ちい}さなキツネ。{冬|ふゆ}には{全身|ぜんしん}が{白|しろ}くなる。',
    examples=[{'sv': 'Det finns inte många fjällrävar kvar i Sverige.', 'ja': 'スウェーデンには、ホッキョクギツネはもうあまり{残|のこ}っていません。'}])
fix('s.däggdjur.1', defSv='Ett djur som föder sina små och ger dem mjölk. De flesta har hår på kroppen.')
reading = ('Djuren runt stugan', [
 'Aiko och Erik har en röd stuga vid en sjö i Värmland. Där finns många olika däggdjur, och Aiko, som kommer från Japan, vill lära sig deras svenska namn. Mia och Leo hjälper henne.',
 'En morgon står ett rådjur vid skogen och äter. Några minuter senare springer en hare förbi. En ekorre hoppar i träden ovanför stugan. – Den har en så stor svans! säger Leo.',
 'En kväll hör de ett ljud i trädgården. Det är en igelkott som letar efter mat. Grävlingen ser de aldrig, men Erik visar dem hål i marken där den bor. – Den kommer fram först när det är mörkt, säger han.',
 'En dag kör de hem på en liten väg i skogen. Plötsligt står en stor älg mitt på vägen. Erik stannar bilen, och älgen går lugnt in i skogen igen. På kvällen ser de en räv vid sjön.',
 '– Finns det björnar här? frågar Mia. – Ja, men inte så många, säger Erik. De flesta björnar finns längre norrut. Och högt uppe i fjällen bor fjällräven. Den är vit på vintern, så att man inte ser den i snön.'],
 [ch('q1', 'detail', 'Vilket djur hörde familjen i trädgården en kväll?', ['En igelkott', 'En älg', 'En björn', 'En fjällräv'],
     'Det är en igelkott som letar efter mat.', 'ハリネズミが{食|た}べ{物|もの}を{探|さが}していました。'),
  tf('q2', 'detail', 'Familjen såg grävlingen i trädgården.', False,
     'Grävlingen ser de aldrig, men Erik visar dem hål i marken där den bor.', 'アナグマは{一度|いちど}も{見|み}えませんでしたが、エリックがアナグマのすむ{穴|あな}を{見|み}せました。'),
  ch('q3', 'inference', 'Varför stannade Erik bilen?', ['En älg stod mitt på vägen', 'Han såg en räv vid sjön', 'Bilen var trasig', 'Mia ville gå ut'],
     'Plötsligt står en stor älg mitt på vägen.', '{道|みち}の{真|ま}ん{中|なか}に{大|おお}きなヘラジカが{立|た}っていたからです。'),
  ch('q4', 'usage', 'Vad har alla djuren i texten gemensamt?', ['De är däggdjur', 'De bor bara i fjällen', 'De är vita på vintern', 'De kommer fram bara när det är mörkt'],
     'Där finns många olika däggdjur, och Aiko, som kommer från Japan, vill lära sig deras svenska namn.', 'この{文章|ぶんしょう}の{動物|どうぶつ}はすべて{哺乳類|ほにゅうるい}です。'),
  tf('q5', 'inference', 'Fjällrävens vita färg gör att den syns dåligt i snön.', True,
     'Den är vit på vintern, så att man inte ser den i snön.', '{冬|ふゆ}は{白|しろ}いので、{雪|ゆき}の{中|なか}では{見|み}えにくいです。')])
conv = ('Ni pratar om vilda djur i Sverige och i Japan.',
 ['Vilka vilda djur har du sett i Sverige?', 'Vilka av djuren i texten finns också i Japan?',
  'Vad gör du om du ser en älg på vägen?', 'Vilket djur skulle du helst vilja se i naturen?'])
vd(175, 'djur-i-den-svenska-skogen', 'Djur i den svenska skogen', 'スウェーデンの{森|もり}の{動物|どうぶつ}',
   'Lär dig att berätta vilka vilda djur man kan se i Sverige, var de lever och när de kommer fram.',
   'スウェーデンで{見|み}られる{野生|やせい}の{動物|どうぶつ}について、どこにすんでいて、いつ{姿|すがた}を{見|み}せるかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['natur', 'djur'])

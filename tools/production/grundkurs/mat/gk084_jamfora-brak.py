import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.gemensam-nämnare.1 kommer före förlänga i modulen
fix('s.gemensam-nämnare.1', explanation={
    'sv': 'För att jämföra eller lägga ihop bråk som 1/2 och 1/3 behöver man en gemensam nämnare. Man tar täljaren och nämnaren i varje bråk gånger samma tal, så att bråken får samma nämnare: 1/2 blir 3/6 och 1/3 blir 2/6. Nu ser man direkt att 3/6 är större än 2/6.',
    'ja': '1/2 と 1/3 のような{分数|ぶんすう}を{比|くら}べたり{足|た}したりするには、{公分母|こうぶんぼ}が{必要|ひつよう}です。それぞれの{分数|ぶんすう}の{分子|ぶんし}と{分母|ぶんぼ}に{同|おな}じ{数|かず}を{掛|か}けて、{分母|ぶんぼ}をそろえます：1/2 は 3/6 に、1/3 は 2/6 になります。すると 3/6 のほうが{大|おお}きいことがすぐにわかります。'})
# s.förlänga.1 (från m.hyresavtal-och-hyresvard): utan kontraktet
fix('s.förlänga.1', examples=[{'sv': 'Vi vill förlänga semestern med en vecka.', 'ja': '{休暇|きゅうか}を1{週間|しゅうかん}{延|の}ばしたいです。'}])
# s.likvärdig.1 (från m.recept-och-apotek): utan läkemedel, apoteket, generika
fix('s.likvärdig.1',
    examples=[{'sv': 'Du kan få en billigare men likvärdig medicin.', 'ja': 'もっと{安|やす}いけれど{同等|どうとう}の{薬|くすり}をもらえます。'},
              {'sv': 'Alla elever ska få en likvärdig utbildning.', 'ja': 'すべての{生徒|せいと}が{同等|どうとう}の{教育|きょういく}を{受|う}けるべきです。'}],
    explanation={'sv': 'Likvärdig betyder att två saker är lika mycket värda eller fungerar lika bra, fast de inte är exakt samma. Om två mediciner har samma verksamma substans och samma effekt, säger man att de är likvärdiga. Ordet används också om skola och arbete, till exempel en likvärdig utbildning för alla.',
                 'ja': '「likvärdig」は、2つのものがまったく{同|おな}じではなくても、{同|おな}じ{価値|かち}がある、{同|おな}じようによく{働|はたら}くという{意味|いみ}です。2つの{薬|くすり}が{同|おな}じ{有効成分|ゆうこうせいぶん}と{同|おな}じ{効果|こうか}を{持|も}つとき、「likvärdiga」と{言|い}います。「すべての{人|ひと}に{同等|どうとう}の{教育|きょういく}を」のように、{学校|がっこう}や{仕事|しごと}についても{使|つか}います。'},
    usageNote={'sv': 'Likvärdig säger att två saker fungerar lika bra. En billigare medicin kan vara likvärdig med en dyrare.',
               'ja': '「likvärdig」は、2つのものが{同|おな}じようによく{働|はたら}くことを{表|あらわ}します。{安|やす}い{薬|くすり}が{高|たか}い{薬|くすり}と{同等|どうとう}のこともあります。'})
# s.motsvara.1 (från m.jamfora-storlekar): utan mil och hekto; ingen växelkurs som ändras
fix('s.motsvara.1',
    examples=[{'sv': 'En kilometer motsvarar tusen meter.', 'ja': '1キロメートルは1000メートルに{相当|そうとう}します。'},
              {'sv': 'Hundra gram motsvarar en tiondel av ett kilo.', 'ja': '100グラムは1キロの10{分|ぶん}の1に{相当|そうとう}します。'}],
    explanation={'sv': 'Motsvara betyder att två saker är lika mycket värda eller lika stora, fast de mäts eller skrivs på olika sätt. En kilometer motsvarar tusen meter, och fyra fjärdedelar motsvarar en hel.',
                 'ja': '「motsvara」は、{測|はか}り{方|かた}や{書|か}き{方|かた}が{違|ちが}っても、{二|ふた}つのものが{同|おな}じ{価値|かち}や{大|おお}きさであるという{意味|いみ}です。1キロメートルは1000メートルに{相当|そうとう}し、4{分|ぶん}の4は1に{相当|そうとう}します。'})
reading = ('Jämföra bråk', [
 'Vilket bråk är störst, 1/2 eller 1/3? För att jämföra två bråk behöver man en gemensam nämnare. Man förlänger bråken, alltså tar täljaren och nämnaren gånger samma tal. 1/2 förlängt med 3 blir 3/6, och 1/3 förlängt med 2 blir 2/6. Nu ser man att 1/2 är störst, eftersom 3/6 är mer än 2/6.',
 'Man kan också göra tvärtom och förkorta ett bråk. Då delar man täljaren och nämnaren med samma tal. 6/8 förkortat med 2 blir 3/4. Bråket 3/4 kan inte förkortas mer. Det står alltså i enklaste form.',
 'När man förlänger eller förkortar, ändras inte värdet. Bråken 1/2, 3/6 och 6/12 är likvärdiga: de motsvarar samma tal. Om man skär en tårta i sex tårtbitar och äter tre, har man ätit en halv tårta.',
 'Bråk finns ofta i tid. Ett halvår är sex månader, alltså 6/12 av ett år. Det är en halv. Ett kvartal är tre månader, alltså 3/12 av ett år. Om man förkortar 3/12 med 3, får man 1/4. Ett kvartal motsvarar alltså en fjärdedel av ett år.',
 'Bråk finns också i köket. En deciliter är en tiondel av en liter. I ett recept står det 5 deciliter mjölk. Det är 5/10 liter, och i enklaste form är det 1/2 liter. Man kan alltså använda en halvliter mjölk.'],
 [ch('q1', 'detail', 'Vad blir 1/2 förlängt med 3?', ['3/6', '1/6', '3/2', '4/5'],
     '1/2 förlängt med 3 blir 3/6, och 1/3 förlängt med 2 blir 2/6.', '1/2の{分子|ぶんし}と{分母|ぶんぼ}に3を{掛|か}けると、3/6になります。'),
  ch('q2', 'inference', 'Hur skriver man 4/12 i enklaste form?', ['1/3', '2/6', '4/12', '1/4'],
     'Då delar man täljaren och nämnaren med samma tal.', '{分子|ぶんし}と{分母|ぶんぼ}を4で{割|わ}ると1/3になり、これ{以上|いじょう}{約分|やくぶん}できません。'),
  tf('q3', 'detail', 'Ett kvartal är sex månader.', False,
     'Ett kvartal är tre månader, alltså 3/12 av ett år.', '{四半期|しはんき}は3か{月|げつ}です。6か{月|げつ}は{半年|はんとし}です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”En halv liter … fem deciliter.”', ['motsvarar', 'förkortar', 'förlänger', 'jämför'],
     'Bråken 1/2, 3/6 och 6/12 är likvärdiga: de motsvarar samma tal.', '{半|はん}リットルと5デシリットルは{同|おな}じ{量|りょう}なので、「motsvarar（{相当|そうとう}する）」が{合|あ}います。'),
  tf('q5', 'inference', 'Två bråk som ser olika ut kan ha samma värde.', True,
     'När man förlänger eller förkortar, ändras inte värdet.', '{倍分|ばいぶん}や{約分|やくぶん}をしても{値|あたい}は{変|か}わらないので、{見|み}た{目|め}が{違|ちが}う{分数|ぶんすう}が{同|おな}じ{値|あたい}になることがあります。')])
conv = ('Ni pratar om bråk i vardagen, till exempel i recept, om tid och när man delar mat.',
 ['Mäter man i deciliter eller i gram när man lagar mat i Japan?', 'Vad har du gjort under det senaste halvåret?',
  'Hur många tårtbitar brukar man skära en tårta i, och är de alltid lika stora?', 'Varför kan det vara svårt att jämföra två bråk?'])
gk(84, 'jamfora-brak', 'Jämföra bråk', '{分数|ぶんすう}を{比|くら}べる',
   'Lär dig jämföra bråk genom att ge dem samma nämnare, skriva dem enklare utan att värdet ändras och känna igen bråk i tid och recept.',
   '{分母|ぶんぼ}をそろえて{分数|ぶんすう}を{比|くら}べ、{値|あたい}を{変|か}えずに{簡単|かんたん}な{形|かたち}に{書|か}き{直|なお}し、{時間|じかん}やレシピの{中|なか}の{分数|ぶんすう}に{気|き}づけるようになります。',
   'B2', reading, conv, tags=['matematik', 'bråk'])

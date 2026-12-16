import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En dag och en natt i borgen', [
 'En medeltida borg var inte bara ett försvar. Den var också ett hem och en arbetsplats för många människor. Innanför muren låg borggården, och runt den stod en rad mindre hus som behövdes för att alla skulle kunna leva där.',
 'I visthuset förvarade man mat som skulle räcka länge, till exempel torkat kött, fisk, mjöl och smör. I olika bodar fanns redskap, trä till elden och annat som man behövde. Hästarna stod i stallet, för riddarna och deras män behövde många hästar. Tidigt på morgonen gjorde man upp eld i bakugnen och bakade bröd till alla som bodde i borgen. Ute på gårdsplanen var det fullt av människor och djur hela dagen.',
 'Borgen hade också en garnison, en grupp soldater som bodde där hela tiden. De skulle försvara borgen om fienden kom, men för det mesta handlade deras arbete om vakthållning. En vakt stod vid porten och bestämde vem som fick komma in. På muren gick vaktposter fram och tillbaka.',
 'Högst upp i det högsta tornet höll en soldat utkik. Därifrån kunde han se långt ut över landet. Om han såg en armé komma på avstånd fick borgens folk tid att stänga porten och samla djuren innanför muren.',
 'På natten var vakthållningen som viktigast. Det var då fienden helst försökte ta sig in i hemlighet. Därför byttes vaktposterna flera gånger under natten, så att ingen skulle somna. En vakt som sov på sin post kunde få ett hårt straff.',
 ], [
  ch('q1', 'detail', 'Vad förvarade man i visthuset?', ['Mat som skulle räcka länge', 'Hästar', 'Vapen', 'Bara redskap'],
     'I visthuset förvarade man mat som skulle räcka länge, till exempel torkat kött, fisk, mjöl och smör.', '{食料庫|しょくりょうこ}には、{干|ほ}し{肉|にく}、{魚|さかな}、{小麦粉|こむぎこ}、バターなど、{長|なが}く{持|も}つ{食|た}べ{物|もの}をしまっていました。'),
  ch('q2', 'usage', 'Vad är en garnison?', ['En grupp soldater som bor i borgen hela tiden', 'Ett hus för hästar', 'En stor ugn', 'En öppen plats mellan husen'],
     'Borgen hade också en garnison, en grupp soldater som bodde där hela tiden.', '{城|しろ}には{守備隊|しゅびたい}、つまりいつもそこに{住|す}んでいる{兵士|へいし}のグループもいました。'),
  tf('q3', 'detail', 'Soldaterna i borgen var för det mesta upptagna med att slåss.', False,
     'De skulle försvara borgen om fienden kom, men för det mesta handlade deras arbete om vakthållning.', '{兵士|へいし}の{仕事|しごと}は、ほとんどの{場合|ばあい}{見張|みは}りでした。'),
  ch('q4', 'inference', 'Varför höll en soldat utkik högst upp i tornet?', ['För att se fienden i tid', 'För att baka bröd', 'För att passa hästarna', 'För att stänga porten'],
     'Om han såg en armé komma på avstånd fick borgens folk tid att stänga porten och samla djuren innanför muren.', '{遠|とお}くに{軍隊|ぐんたい}が{見|み}えれば、{城|しろ}の{人々|ひとびと}は{門|もん}を{閉|と}じて{動物|どうぶつ}を{城壁|じょうへき}の{内側|うちがわ}に{集|あつ}める{時間|じかん}がありました。'),
  tf('q5', 'inference', 'Man bytte vaktposter på natten för att ingen skulle somna.', True,
     'Därför byttes vaktposterna flera gånger under natten, så att ingen skulle somna.', '{誰|だれ}も{眠|ねむ}ってしまわないように、{歩哨|ほしょう}は{夜|よる}の{間|あいだ}に{何度|なんど}も{交代|こうたい}しました。'),
 ])
conv = ('Ni pratar om vardagen i en medeltida borg.',
 ['Vilket arbete i borgen hade du helst velat ha? Varför?', 'Hur tror du att det var att vara vakt en kall vinternatt?', 'Finns det gamla visthus eller bodar där du bor eller har varit?', 'Vad tror du att barnen i borgen gjorde under dagen?'])
fd(296, 'livet-och-vakten-i-borgen', 'Livet och vakten i borgen', '{城|しろ}の{暮|く}らしと{見張|みは}り',
   'Lär dig berätta hur människor levde och arbetade i en medeltida borg och hur soldaterna höll vakt dag och natt. Du kan också förklara på svenska vad de olika husen runt borggården användes till.',
   '{中世|ちゅうせい}の{城|しろ}で{人々|ひとびと}がどのように{暮|く}らし、{働|はたら}いていたか、{兵士|へいし}が{昼|ひる}も{夜|よる}もどう{見張|みは}りをしていたかを{説明|せつめい}できるようになります。また、{中庭|なかにわ}のまわりのさまざまな{建物|たてもの}が{何|なに}に{使|つか}われたかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'medeltid', 'borgar'])

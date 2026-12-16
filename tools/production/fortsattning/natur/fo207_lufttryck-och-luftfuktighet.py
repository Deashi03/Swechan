import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.isobar.1', examples=[
 {'sv': 'Isobarerna ligger tätt runt lågtrycket.', 'ja': '{低気圧|ていきあつ}のまわりでは{等圧線|とうあつせん}がこんでいます。'},
 {'sv': 'På kartan ligger isobarerna långt ifrån varandra, så det blåser lite.', 'ja': '{地図|ちず}では{等圧線|とうあつせん}の{間隔|かんかく}が{広|ひろ}いので、{風|かぜ}は{弱|よわ}いです。'}])
fix('s.luftfuktighet.1', examples=[
 {'sv': 'På museet är luftfuktigheten lika hög hela året.', 'ja': 'その{博物館|はくぶつかん}では、{湿度|しつど}が{一年中|いちねんじゅう}{同|おな}じです。'},
 {'sv': 'När luftfuktigheten är hög känns det varmare än det är.', 'ja': '{湿度|しつど}が{高|たか}いと、{実際|じっさい}より{暑|あつ}く{感|かん}じます。'}],
 explanation={'sv': 'Luftfuktigheten mäts i procent. Om luften är för fuktig kan trä och papper bli skadade och metall rosta. Om den är för torr kan trä och papper spricka. Därför försöker museer hålla en jämn luftfuktighet, ofta runt 50 procent.',
  'ja': '「luftfuktighet」は{空気|くうき}の{湿度|しつど}で、パーセントで{測|はか}ります。{湿気|しっけ}が{多|おお}すぎると{木|き}や{紙|かみ}が{傷|いた}んだり{金属|きんぞく}がさびたりし、{乾燥|かんそう}しすぎると{木|き}や{紙|かみ}が{割|わ}れることがあります。そのため{博物館|はくぶつかん}は{湿度|しつど}を{一定|いってい}に、よく50パーセントくらいに{保|たも}とうとします。'})
fix('s.kondensation.1', explanation={'sv': 'Kondensation är motsatsen till avdunstning. När varm och fuktig luft blir kall, kan den inte längre hålla kvar all vattenånga. Då kondenserar vattenångan: den blir till små droppar. Kondensation är det som gör att gräset blir vått på morgonen, att spegeln blir våt och att det bildas moln på himlen.',
 'ja': '「kondensation」は{蒸発|じょうはつ}の{反対|はんたい}です。{暖|あたた}かく{湿|しめ}った{空気|くうき}が{冷|ひ}えると、すべての{水蒸気|すいじょうき}をふくんでいられなくなり、{水蒸気|すいじょうき}が{小|ちい}さな{水滴|すいてき}になります。{朝|あさ}に{草|くさ}がぬれるのも、{鏡|かがみ}がぬれるのも、{空|そら}に{雲|くも}ができるのも、{凝結|ぎょうけつ}によるものです。'})
fix('s.relativ-luftfuktighet.1', explanation={'sv': 'Relativ luftfuktighet är det mått som man oftast använder när man talar om luftfuktighet. Den visar i procent hur nära luften är att vara mättad. Om den relativa luftfuktigheten är 100 procent, är luften mättad, och då bildas det dimma. Inomhus på vintern är den relativa luftfuktigheten ofta låg, kanske 20 procent, och då känns luften torr.',
 'ja': '「relativ luftfuktighet」は、ふつう「{湿度|しつど}」と{言|い}うときに{使|つか}う{数値|すうち}です。{空気|くうき}がどれくらい{飽和|ほうわ}に{近|ちか}いかをパーセントで{示|しめ}します。100パーセントなら{空気|くうき}は{飽和|ほうわ}していて、{霧|きり}ができます。{冬|ふゆ}の{室内|しつない}では{相対湿度|そうたいしつど}が20パーセントくらいまで{下|さ}がることがあり、{空気|くうき}が{乾|かわ}いて{感|かん}じられます。'})
reading = ('Tryck och vatten i luften', [
 'Luften runt jorden väger, och den trycker på allt som finns på marken. Det kallas lufttryck. Man mäter lufttrycket med en barometer, och måttet heter hektopascal. Vid havet är lufttrycket i genomsnitt ungefär 1013 hektopascal.',
 'Lufttrycket är inte lika överallt. Ett högtryck är ett område där trycket är högre än runt omkring. Där sjunker luften nedåt, och det bildas sällan moln. Ett lågtryck har lägre tryck. Där stiger luften, och det blir ofta moln, regn och blåst. På en väderkarta ritar man isobarer, linjer som går genom platser med samma lufttryck. När isobarerna ligger tätt blåser det mycket.',
 'Luften innehåller också vatten i form av vattenånga. Hur mycket vatten det finns i luften kallas luftfuktighet. Vattnet kommer dit genom avdunstning från hav, sjöar och växter. Avdunstningen är störst när det är varmt, torrt och blåsigt.',
 'Luft kan bara hålla en viss mängd vattenånga. När den inte kan ta upp mer, säger man att den är mättad. Varm luft kan hålla mer än kall luft. Därför visar man ofta den relativa luftfuktigheten: hur mycket vattenånga luften innehåller, i procent av det som den kan hålla.',
 'När varm och fuktig luft blir kall, blir den mättad, och vattenångan blir till små droppar. Det kallas kondensation. Så bildas moln högt uppe i luften, och så blir spegeln våt när man har duschat.'],
 [ch('q1', 'detail', 'Vad mäter man lufttrycket med?', ['En barometer', 'En termometer', 'En isobar', 'En våg'],
     'Man mäter lufttrycket med en barometer, och måttet heter hektopascal.', '{気圧|きあつ}は{気圧計|きあつけい}で{測|はか}り、{単位|たんい}はヘクトパスカルです。'),
  ch('q2', 'usage', 'Vad visar isobarer på en väderkarta?', ['Platser med samma lufttryck', 'Platser med samma temperatur', 'Var det regnar', 'Hur högt molnen är'],
     'På en väderkarta ritar man isobarer, linjer som går genom platser med samma lufttryck.', '{等圧線|とうあつせん}は、{気圧|きあつ}が{同|おな}じ{場所|ばしょ}を{結|むす}んだ{線|せん}です。'),
  tf('q3', 'detail', 'I ett högtryck stiger luften uppåt, och det bildas många moln.', False,
     'Där sjunker luften nedåt, och det bildas sällan moln.', '{高気圧|こうきあつ}では{空気|くうき}が{下|さ}がるので、{雲|くも}はほとんどできません。'),
  tf('q4', 'inference', 'Luft med en relativ luftfuktighet på 100 procent kan inte ta upp mer vattenånga.', True,
     'När den inte kan ta upp mer, säger man att den är mättad.', '{相対湿度|そうたいしつど}100パーセントの{空気|くうき}は{飽和|ほうわ}していて、それ{以上|いじょう}{水蒸気|すいじょうき}をふくめません。'),
  ch('q5', 'detail', 'När är avdunstningen störst?', ['När det är varmt, torrt och blåsigt', 'När det är kallt och stilla', 'När det regnar', 'När det är dimma'],
     'Avdunstningen är störst när det är varmt, torrt och blåsigt.', '{暖|あたた}かく、{乾燥|かんそう}していて、{風|かぜ}が{強|つよ}いときに{蒸発|じょうはつ}がいちばん{多|おお}くなります。')])
conv = ('Ni pratar om väder och om luften inomhus och utomhus.',
 ['Tittar du på väderkartor? Vad brukar du titta efter?', 'Hur känns luften i Japan på sommaren jämfört med i Sverige?',
  'Var ser du kondensation hemma på vintern?', 'Vad gör du när luften inomhus är för torr?'])
fo(207, 'lufttryck-och-luftfuktighet', 'Lufttryck och luftfuktighet', '{気圧|きあつ}と{湿度|しつど}',
   'Lär dig förklara hur lufttryck och vatten i luften påverkar vädret och läsa enkla uppgifter på en väderkarta.',
   '{気圧|きあつ}と{空気中|くうきちゅう}の{水分|すいぶん}が{天気|てんき}にどう{影響|えいきょう}するかを{説明|せつめい}し、{天気図|てんきず}の{簡単|かんたん}な{情報|じょうほう}を{読|よ}めるようになります。',
   'B2', reading, conv, tags=['natur', 'meteorologi', 'väder'])

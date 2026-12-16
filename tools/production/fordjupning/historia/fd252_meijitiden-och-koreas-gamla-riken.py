import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Två grannländer och deras historia', [
 'Japan och Korea är grannar, och de har lärt av varandra i mer än tusen år. Men länderna har också haft svåra tider tillsammans. Den här texten ser på två delar av deras historia: Koreas gamla kungadömen och Japans stora förändring på 1800-talet.',
 'I Korea fanns under lång tid flera riken. I riket Silla begravde man kungarna i stora gravhögar, och där har man hittat guldkronor som ser ut som träd och horn. Under Goryeodynastin gjorde koreanska hantverkare seladon, keramik med en blank grön yta och mönster av fåglar och blommor. År 1377 trycktes boken Jikji med rörliga typer av metall. Det är den äldsta bok tryckt på det sättet som finns kvar, äldre än Gutenbergs bibel i Europa.',
 'I Japan hade shogunen styrt i över 250 år, och kejsarmakten var svag. År 1853 kom krigsfartyg från USA till Japan och krävde att landet skulle öppna sig för handel. Japan tvingades skriva under ojämlika fördrag, som gav de andra länderna fler rättigheter än Japan.',
 'År 1868 fick kejsaren tillbaka makten. Det kallas Meijirestaurationen, men i själva verket blev restaurationen början på en helt ny tid. År 1871 avskaffades de gamla områdena, och landet delades in i prefekturer. Samma år åkte en stor grupp ledare på en studieresa till USA och Europa för att se hur andra länder styrdes. År 1873 infördes värnplikt, så att Japan kunde få en egen modern armé.',
 'På mindre än fyrtio år hade Japan blivit en stark stat. År 1910 tog Japan makten över Korea och styrde landet fram till 1945. Den tiden är fortfarande en känslig del av ländernas gemensamma historia.',
 ], [
  ch('q1', 'detail', 'Vad hittade man i kungarnas gravhögar i Silla?', ['Guldkronor', 'Rörliga typer', 'Krigsfartyg', 'Seladon från Kina'],
     'I riket Silla begravde man kungarna i stora gravhögar, och där har man hittat guldkronor som ser ut som träd och horn.', '{新羅|しらぎ}の{王|おう}の{大|おお}きな{古墳|こふん}からは、{木|き}や{角|つの}のような{形|かたち}の{金冠|きんかん}が{見|み}つかっています。'),
  tf('q2', 'detail', 'Boken Jikji trycktes efter Gutenbergs bibel.', False,
     'Det är den äldsta bok tryckt på det sättet som finns kvar, äldre än Gutenbergs bibel i Europa.', '『{直指|じきし}』は、{金属活字|きんぞくかつじ}で{印刷|いんさつ}された{現存|げんそん}する{最古|さいこ}の{本|ほん}で、グーテンベルクの{聖書|せいしょ}より{古|ふる}いものです。'),
  ch('q3', 'usage', 'Vad var ett ojämlikt fördrag?', ['Ett avtal som gav de andra länderna fler rättigheter än Japan', 'Ett avtal om värnplikt', 'Ett avtal mellan Japan och Korea om handel', 'Ett avtal om prefekturer'],
     'Japan tvingades skriva under ojämlika fördrag, som gav de andra länderna fler rättigheter än Japan.', '{日本|にほん}は、{相手|あいて}の{国|くに}に{日本|にほん}より{多|おお}くの{権利|けんり}を{与|あた}える{不平等|ふびょうどう}{条約|じょうやく}に{署名|しょめい}させられました。'),
  ch('q4', 'detail', 'Varför åkte japanska ledare på en studieresa till USA och Europa?', ['För att se hur andra länder styrdes', 'För att köpa krigsfartyg', 'För att skriva under fördrag', 'För att hitta rörliga typer'],
     'Samma år åkte en stor grupp ledare på en studieresa till USA och Europa för att se hur andra länder styrdes.', '{他|ほか}の{国|くに}がどのように{治|おさ}められているかを{見|み}るためでした。'),
  tf('q5', 'inference', 'Meijirestaurationen förde inte bara tillbaka något gammalt.', True,
     'Det kallas Meijirestaurationen, men i själva verket blev restaurationen början på en helt ny tid.', '「{復古|ふっこ}」と{呼|よ}ばれますが、{実際|じっさい}にはまったく{新|あたら}しい{時代|じだい}の{始|はじ}まりでした。'),
 ])
conv = ('Ni pratar om Japans och Koreas historia.',
 ['Vad lärde du dig om Meijitiden i skolan?', 'Vilka saker i Japan i dag kommer från Korea eller Kina från början?', 'Vad tror du var svårast för vanliga människor när Japan förändrades så snabbt?', 'Hur kan grannländer prata om svåra delar av sin gemensamma historia?'])
fd(252, 'meijitiden-och-koreas-gamla-riken', 'Meijitiden och Koreas gamla riken', '{明治時代|めいじじだい}と{朝鮮|ちょうせん}の{古代|こだい}{王国|おうこく}',
   'Lär dig berätta om Koreas gamla kungadömen och om hur Japan förändrades efter 1868. Du kan också förklara på svenska varför Meijitiden blev början på något nytt och inte bara en återgång.',
   '{朝鮮|ちょうせん}の{古|ふる}い{王国|おうこく}と、1868{年|ねん}{以後|いご}に{日本|にほん}がどう{変|か}わったかを{説明|せつめい}できるようになります。また、{明治維新|めいじいしん}が{単|たん}なる{復古|ふっこ}ではなく、{新|あたら}しい{時代|じだい}の{始|はじ}まりになった{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'Japan', 'Korea'])

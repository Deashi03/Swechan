import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.ge-och-ta.1', usageNote={'sv': 'När bara den ena sidan ger efter är det inte ge och ta. Ge och ta betyder att båda sidor ger efter lite.',
    'ja': '{片方|かたほう}だけが{譲|ゆず}るのは「ge och ta」ではありません。「ge och ta」は、{両方|りょうほう}が{少|すこ}しずつ{譲|ゆず}ることです。'},
    synonyms=[{'senseId': 's.eftergift.1', 'relation': 'near'}])
fix('s.kohandel.1', usageNote={'sv': 'En överenskommelse är ett neutralt ord för det man har bestämt tillsammans. Kohandel låter mer negativt, som om båda bara tänker på sig själva.',
    'ja': '「överenskommelse（{合意|ごうい}）」は、{一緒|いっしょ}に{決|き}めたことを{表|あらわ}す{中立的|ちゅうりつてき}な{言葉|ことば}です。「kohandel」はもっと{悪|わる}い{感|かん}じがあり、どちらも{自分|じぶん}のことだけを{考|かんが}えているように{聞|き}こえます。'},
    synonyms=[{'senseId': 's.deal.1', 'relation': 'near'}])

reading = ('Loppis och läggdags', [
 'På lördagen går Ali och hans dotter Saki på loppis. Saki vill ha en gammal cykel. Säljaren vill ha 600 kronor. Ali prutar, och till slut får de cykeln för 450.',
 'Men Saki vill också ha en dyr leksak. Hon försöker övertala pappa. Hon lirkar och ler och säger att hon har varit så snäll hela veckan. Ali skrattar. – Du får den på ett villkor: du hjälper mig att städa garaget i morgon.',
 'På kvällen vill Saki vara uppe längre än vanligt. Hon brukar gå och lägga sig klockan åtta. – Det är ju lördag, säger hon. Ali vill inte backa först, men sedan bestämmer han sig för att tumma på regeln. Hon får vara uppe till nio.',
 'Saki erbjuder något i gengäld: hon ska duka av bordet efter middagen. – Det låter som en kohandel, säger Ali och ler. Men han går med på det.',
 'Senare berättar Ali för sin granne Olle om dagen. Olle lagar Alis bil, och Ali hjälper Olle med datorn. Tjänst mot tjänst. – Med barn är det samma sak, säger Olle. Det är ge och ta hela tiden.',
 ], [
  ch('q1', 'detail', 'Hur mycket betalar de för cykeln?', ['450 kronor', '600 kronor', '500 kronor', '300 kronor'],
     'Ali prutar, och till slut får de cykeln för 450.', 'アリは{値切|ねぎ}って、{最後|さいご}に450クローナで{自転車|じてんしゃ}を{買|か}いました。'),
  ch('q2', 'detail', 'Vilket villkor ger Ali för leksaken?', ['Saki ska hjälpa honom att städa garaget.', 'Saki ska gå och lägga sig tidigt.', 'Saki ska betala själv.', 'Saki ska laga middag.'],
     '– Du får den på ett villkor: du hjälper mig att städa garaget i morgon.', 'アリは、{明日|あした}ガレージの{掃除|そうじ}を{手伝|てつだ}うならおもちゃを{買|か}ってあげると{言|い}います。'),
  ch('q3', 'usage', 'Vad betyder det att Ali ”tummar på regeln”?', ['Han ger efter lite.', 'Han gör regeln strängare.', 'Han glömmer regeln.', 'Han skriver en ny regel.'],
     'Ali vill inte backa först, men sedan bestämmer han sig för att tumma på regeln.', 'アリはルールを{少|すこ}し{緩|ゆる}めました。'),
  tf('q4', 'detail', 'Saki får vara uppe till tio.', False,
     'Hon får vara uppe till nio.', 'サキは9{時|じ}まで{起|お}きていてもいいことになりました。'),
  tf('q5', 'inference', 'Olle och Ali hjälper varandra utan att betala.', True,
     'Olle lagar Alis bil, och Ali hjälper Olle med datorn.', 'オッレはアリの{車|くるま}を{直|なお}し、アリはオッレのパソコンを{手伝|てつだ}います。お{金|かね}のやりとりはありません。'),
 ])
conv = ('Ni pratar om att kompromissa hemma och att pruta när man handlar.',
 ['Brukar du pruta? Var kan man pruta i Sverige och i Japan?', 'Vad gjorde du som barn för att övertala dina föräldrar?', 'Vilka regler hemma kan man tumma på, tycker du?', 'Hjälper du grannar eller vänner tjänst mot tjänst?'])
v2(42, 'kompromissa-och-forhandla', 'Kompromissa och förhandla', '{妥協|だきょう}と{交渉|こうしょう}',
   'Lär dig förhandla i vardagen: pruta, ställa ett villkor och komma överens så att båda får något.',
   '{値切|ねぎ}ったり、{条件|じょうけん}を{出|だ}したり、お{互|たが}いが{何|なに}かを{得|え}られるように{話|はな}し{合|あ}ったりして、{日常|にちじょう}の{交渉|こうしょう}ができるようになります。',
   'B2', reading, conv, tags=['vardag', 'relationer', 'familj'])

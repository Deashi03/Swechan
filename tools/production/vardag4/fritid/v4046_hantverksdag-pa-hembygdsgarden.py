import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.tova.1', examples=[
    {'sv': 'Barnen tovar små bollar av ull.', 'ja': '{子|こ}どもたちは{羊毛|ようもう}で{小|ちい}さなフェルトボールを{作|つく}っています。'},
    {'sv': 'Tofflorna blev för små när jag tovade dem.', 'ja': 'フェルトにしたら、スリッパが{小|ちい}さくなりすぎました。'}])
reading = ('Hantverksdag på hembygdsgården', [
 'En lördag i augusti är det hantverksdag på hembygdsgården utanför Karins stad. Karin går dit med sin son Oskar. Överallt på gården visar människor gamla hantverk.',
 'I det gamla huset sitter en kvinna vid en spinnrock och gör tråd av ull. Bredvid henne visar en annan kvinna hur man tovar. Barnen får lägga ull i varmt vatten med tvål och gnida den till små bollar. På väggen hänger ett stort lapptäcke som är sytt av gamla skjortor.',
 'Ute på gården står ett tält från ett stenhuggeri. En stenhuggare håller en mejsel mot en stor sten och slår på den med en klubba. Han hugger en inskription med två namn och ett år. – Den här stenen ska stå vid en bro, säger han.',
 'Längre bort arbetar en smed vid elden. Oskar tittar länge när han formar det varma järnet med hammaren. På ett bord ligger hans smide: ljusstakar, krokar och en liten grind.',
 'Sist går de förbi en staty av en bonde med en ko. Bonden är i naturlig storlek, och Oskar ställer sig bredvid honom. – Han är lika lång som pappa, skrattar Oskar. På vägen hem säger han att han vill lära sig smida.'],
 [ch('q1', 'detail', 'Vad gör kvinnan vid spinnrocken?', ['Hon gör tråd av ull.', 'Hon syr ett lapptäcke.', 'Hon tovar bollar.', 'Hon hugger i sten.'],
     'I det gamla huset sitter en kvinna vid en spinnrock och gör tråd av ull.', '{糸車|いとぐるま}で{羊毛|ようもう}から{糸|いと}を{作|つく}っています。'),
  ch('q2', 'usage', 'Hur tovar barnen ull?', ['De gnider den i varmt vatten med tvål.', 'De stickar den med garn.', 'De syr den med nål och tråd.', 'De slår på den med en klubba.'],
     'Barnen får lägga ull i varmt vatten med tvål och gnida den till små bollar.', '「tova」は{羊毛|ようもう}をお{湯|ゆ}と{石|せっ}けんでこすってフェルトにすることです。'),
  tf('q3', 'detail', 'Stenhuggaren slår på mejseln med en klubba.', True,
     'En stenhuggare håller en mejsel mot en stor sten och slår på den med en klubba.', '{石工|いしく}はたがねを{石|いし}に{当|あ}てて、{木|き}づちで{打|う}っています。'),
  tf('q4', 'inference', 'Statyn av bonden är mycket mindre än en vanlig människa.', False,
     'Bonden är i naturlig storlek, och Oskar ställer sig bredvid honom.', '{実物大|じつぶつだい}なので、ふつうの{人|ひと}と{同|おな}じ{大|おお}きさです。'),
  ch('q5', 'inference', 'Vilket hantverk tyckte Oskar bäst om?', ['Att smida', 'Att spinna tråd', 'Att hugga i sten', 'Att sy lapptäcken'],
     'På vägen hem säger han att han vill lära sig smida.', '{帰|かえ}り{道|みち}で{鍛冶|かじ}を{習|なら}いたいと{言|い}っているので、{鍛冶|かじ}がいちばん{気|き}に{入|い}ったのです。')])
conv = ('Ni pratar om gamla hantverk och om att göra saker för hand.',
 ['Vilket av hantverken i texten skulle du vilja prova?', 'Finns det gamla hantverk i Japan som man fortfarande gör i dag?',
  'Har du något hemma som är gjort för hand?', 'Varför tror du att många vill lära sig gamla hantverk i dag?'])
v4(46, 'hantverksdag-pa-hembygdsgarden', 'Hantverksdag på hembygdsgården', '{郷土館|きょうどかん}の{手仕事|てしごと}の{日|ひ}',
   'Lär dig berätta om gamla hantverk med ull, sten och järn och om verktygen som man använder.',
   '{羊毛|ようもう}、{石|いし}、{鉄|てつ}を{使|つか}う{昔|むかし}の{手仕事|てしごと}と、そのための{道具|どうぐ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'fritid', 'hantverk'])

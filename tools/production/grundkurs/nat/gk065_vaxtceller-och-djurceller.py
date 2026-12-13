import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.kloroplast.1', explanation={
    'sv': 'Kloroplaster är små gröna organeller i bladen och andra gröna delar av en växt. De fångar solljuset, och med hjälp av energin från ljuset gör växten socker av vatten och en gas från luften. Djurceller har inga kloroplaster.',
    'ja': '「kloroplast」は、{葉|は}などの{植物|しょくぶつ}の{緑色|みどりいろ}の{部分|ぶぶん}にある、{小|ちい}さな{緑色|みどりいろ}の{細胞小器官|さいぼうしょうきかん}です。{太陽|たいよう}の{光|ひかり}を{受|う}け{止|と}め、その{光|ひかり}のエネルギーで、{水|みず}と{空気中|くうきちゅう}の{気体|きたい}（{二酸化炭素|にさんかたんそ}）から{糖|とう}をつくります。{動物|どうぶつ}の{細胞|さいぼう}には{葉緑体|ようりょくたい}はありません。'})
fix('s.växtcell.1',
    examples=[{'sv': 'I mikroskopet ser växtcellerna ut som små lådor.', 'ja': '{顕微鏡|けんびきょう}で{見|み}ると、{植物細胞|しょくぶつさいぼう}は{小|ちい}さな{箱|はこ}のように{見|み}えます。'},
              {'sv': 'Växtceller har oftast en stor vakuol.', 'ja': '{植物細胞|しょくぶつさいぼう}には、たいてい{大|おお}きな{液胞|えきほう}があります。'}],
    explanation={'sv': 'En växtcell har tre delar som en djurcell saknar: en cellvägg, kloroplaster och ofta en stor vakuol. Därför ser växtceller i mikroskopet ofta ut som små lådor som ligger nära varandra.',
                 'ja': '{植物細胞|しょくぶつさいぼう}には、{動物細胞|どうぶつさいぼう}にはない{三|みっ}つの{部分|ぶぶん}があります。{細胞壁|さいぼうへき}、{葉緑体|ようりょくたい}、そして{多|おお}くの{場合|ばあい}{大|おお}きな{液胞|えきほう}です。そのため{顕微鏡|けんびきょう}で{見|み}ると、{植物細胞|しょくぶつさいぼう}は{小|ちい}さな{箱|はこ}がすぐ{近|ちか}くに{並|なら}んでいるように{見|み}えます。'})
fix('s.nervcell.1',
    defSv='En av de mycket små delarna i hjärnan och kroppen som skickar signaler.',
    defJa='{信号|しんごう}を{送|おく}る、{脳|のう}や{体|からだ}の{非常|ひじょう}に{小|ちい}さな{部分|ぶぶん}の{一|ひと}つ。',
    examples=[{'sv': 'Hjärnan har väldigt många nervceller.', 'ja': '{脳|のう}にはとてもたくさんの{神経細胞|しんけいさいぼう}があります。'},
              {'sv': 'Nervcellerna skickar signaler till varandra.', 'ja': '{神経細胞|しんけいさいぼう}はお{互|たが}いに{信号|しんごう}を{送|おく}ります。'}],
    explanation={'sv': 'Kroppen är byggd av mycket små delar som kallas celler. Nervcellerna är de celler som skickar signaler, ungefär som små elektriska kablar. Hjärnan har ungefär tio gånger fler nervceller än det finns människor på jorden, och de sitter ihop med varandra på mycket många sätt. När vi lär oss något nytt bildas nya vägar mellan nervcellerna.',
                 'ja': '{体|からだ}は「cell（{細胞|さいぼう}）」という{非常|ひじょう}に{小|ちい}さな{部分|ぶぶん}でできています。「nervcell」は、{小|ちい}さな{電線|でんせん}のように{信号|しんごう}を{送|おく}る{細胞|さいぼう}です。{脳|のう}には{地球|ちきゅう}の{人口|じんこう}のおよそ10{倍|ばい}の{神経細胞|しんけいさいぼう}があり、{数|かぞ}えきれないほどの{方法|ほうほう}でつながっています。{新|あたら}しいことを{学|まな}ぶと、{神経細胞|しんけいさいぼう}どうしに{新|あたら}しいつながりができます。'})
fix('s.cellmembran.1', explanation={
    'sv': 'Alla celler har ett cellmembran, både växtceller och djurceller. Hos växter ligger det precis innanför cellväggen. Cellmembranet är mjukt och mycket tunt, men det skiljer cellen från allt som finns utanför: det släpper in det cellen behöver och håller kvar det som ska vara inne i cellen.',
    'ja': '{細胞膜|さいぼうまく}は、{植物細胞|しょくぶつさいぼう}にも{動物細胞|どうぶつさいぼう}にも、すべての{細胞|さいぼう}にあります。{植物|しょくぶつ}では{細胞壁|さいぼうへき}のすぐ{内側|うちがわ}にあります。やわらかくてとても{薄|うす}い{膜|まく}ですが、{細胞|さいぼう}と{外|そと}にあるものを{分|わ}けていて、{必要|ひつよう}なものを{中|なか}に{入|い}れ、{中|なか}にあるべきものを{外|そと}に{出|だ}さないようにしています。'})
fix('s.fosfolipid.1',
    defSv='En sorts fett med ett huvud som dras till vatten och två svansar som inte gör det.',
    defJa='{水|みず}になじむ「{頭|あたま}」と、{水|みず}をはじく{二本|にほん}の「しっぽ」をもつ{脂質|ししつ}の{一種|いっしゅ}。',
    explanation={'sv': 'En fosfolipid har ett litet huvud och två långa svansar. Huvudet tycker om vatten, men svansarna gör det inte. I vatten lägger sig därför fosfolipiderna i två lager med svansarna inåt och huvudena utåt. Så är cellmembranet byggt. Fosfolipider finns också i äggula.',
                 'ja': 'リン{脂質|ししつ}には、{小|ちい}さな{頭|あたま}と{二本|にほん}の{長|なが}いしっぽがあります。{頭|あたま}は{水|みず}になじみますが、しっぽは{水|みず}をはじきます。そのため{水|みず}の{中|なか}では、しっぽを{内側|うちがわ}、{頭|あたま}を{外側|そとがわ}に{向|む}けて{二層|にそう}に{並|なら}びます。{細胞膜|さいぼうまく}はこのようにできています。リン{脂質|ししつ}は{卵黄|らんおう}にも{含|ふく}まれています。'})
fix('s.vattenmolekyl.1', defSv='Den minsta bit vatten som finns. Den är byggd av tre ännu mindre delar, och en av dem är syre.',
    defJa='いちばん{小|ちい}さな{水|みず}の{粒|つぶ}（{水|みず}の{分子|ぶんし}）。さらに{小|ちい}さな3つの{部分|ぶぶん}でできていて、その1つは{酸素|さんそ}。')
reading = ('Två sorters celler', [
 'Alla celler har ett cellmembran. Det är en tunn hinna runt cellen, som bestämmer vad som får komma in och ut. Cellmembranet är byggt av fosfolipider i två lager. En fosfolipid har ett huvud som dras till vatten och två svansar som inte gör det. Därför lägger sig svansarna inåt, mot varandra.',
 'Vattenmolekyler kan gå genom cellmembranet. Om man saltar gurka, går vatten ut ur cellerna, och det blir vatten i skålen. Men cellmembranet släpper inte igenom allt. Det håller kvar mycket av det som cellen behöver.',
 'En växtcell har tre delar som en djurcell saknar. Den har en cellvägg utanför cellmembranet. Den har kloroplaster, som är gröna och gör socker med hjälp av ljus. Och den har ofta en stor vakuol, som är fylld med vatten. När växten får för lite vatten, blir vakuolerna mindre, och bladen hänger.',
 'En djurcell har bara cellmembranet runt sig. Därför kan djurceller ha många olika former. En hudcell längst ut på huden är platt, men en nervcell är lång och smal och skickar signaler genom kroppen.',
 'Celler av samma sort sitter ofta ihop och arbetar tillsammans. En sådan grupp av celler kallas en vävnad. Muskler är en vävnad, och i hjärnan finns vävnad av nervceller. Flera vävnader tillsammans bildar ett organ, till exempel huden eller hjärtat.'],
 [ch('q1', 'detail', 'Vad är cellmembranet byggt av?', ['Fosfolipider i två lager', 'Kloroplaster', 'Vattenmolekyler', 'Hudceller'],
     'Cellmembranet är byggt av fosfolipider i två lager.', '{細胞膜|さいぼうまく}は、リン{脂質|ししつ}の{二層|にそう}でできています。'),
  tf('q2', 'inference', 'En cell i en människas hud har kloroplaster.', False,
     'En växtcell har tre delar som en djurcell saknar.', '{葉緑体|ようりょくたい}は{植物細胞|しょくぶつさいぼう}にしかありません。{皮膚|ひふ}の{細胞|さいぼう}は{動物細胞|どうぶつさいぼう}です。'),
  ch('q3', 'detail', 'Vad händer när en växt får för lite vatten?', ['Vakuolerna blir mindre och bladen hänger', 'Cellväggen försvinner', 'Kloroplasterna blir större', 'Växten får fler nervceller'],
     'När växten får för lite vatten, blir vakuolerna mindre, och bladen hänger.', '{水|みず}が{足|た}りないと{液胞|えきほう}が{小|ちい}さくなり、{葉|は}がしおれます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Muskler är en … av likadana celler.”', ['vävnad', 'vakuol', 'fosfolipid', 'kloroplast'],
     'En sådan grupp av celler kallas en vävnad.', '{同|おな}じ{種類|しゅるい}の{細胞|さいぼう}の{集|あつ}まりを「vävnad（{組織|そしき}）」と{呼|よ}びます。'),
  ch('q5', 'detail', 'Varför blir det vatten i skålen när man saltar gurka?', ['Vatten går ut ur gurkans celler', 'Saltet blir till vatten', 'Cellväggen blir till vatten', 'Vattnet kommer från luften'],
     'Om man saltar gurka, går vatten ut ur cellerna, och det blir vatten i skålen.', 'きゅうりに{塩|しお}をふると、{細胞|さいぼう}から{水|みず}が{出|で}て、ボウルに{水|みず}がたまります。')])
conv = ('Ni pratar om celler i maten och i kroppen.',
 ['Vilka japanska maträtter gör man genom att salta grönsaker?', 'Har du sett en växt som har fått för lite vatten? Hur såg den ut?',
  'Varför tror du att djurceller inte behöver en cellvägg?', 'Vilka organ i kroppen känner du till på svenska?'])
gk(65, 'vaxtceller-och-djurceller', 'Växtceller och djurceller', '{植物細胞|しょくぶつさいぼう}と{動物細胞|どうぶつさいぼう}',
   'Lär dig beskriva hur cellmembranet är byggt, vad som skiljer växtceller från djurceller och hur celler bildar vävnader.',
   '{細胞膜|さいぼうまく}がどのようにできているか、{植物細胞|しょくぶつさいぼう}と{動物細胞|どうぶつさいぼう}の{違|ちが}い、そして{細胞|さいぼう}がどのように{組織|そしき}をつくるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'cellbiologi'])

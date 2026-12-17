import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.statsminister.1', defSv='Den person som är chef för regeringen i Sverige.')
fix('s.regeringschef.1', explanation={
    'sv': 'Regeringschef är ett ord för den som är chef för regeringen, och det kan användas om alla länder. I Sverige kallas regeringschefen statsminister, men i andra länder kan den heta något annat. Ordet används ofta i nyheter, till exempel när regeringschefer från flera länder träffas.',
    'ja': '「regeringschef」は{政府|せいふ}のトップの{人|ひと}を{指|さ}す{一般的|いっぱんてき}な{言葉|ことば}で、どの{国|くに}についても{使|つか}えます。スウェーデンでは「statsminister（{首相|しゅしょう}）」と{呼|よ}ばれますが、ほかの{国|くに}では{別|べつ}の{呼|よ}び{方|かた}をすることもあります。いくつもの{国|くに}の{首脳|しゅのう}が{会|あ}うときなど、ニュースでよく{使|つか}われます。'})

reading = ('Så arbetar regeringen', [
 'Regeringen styr Sverige varje dag. Chef för regeringen är statsministern. Ett annat ord för samma sak är regeringschef, och det ordet kan användas om alla länder.',
 'Efter ett val röstar riksdagen om vem som ska bli statsminister. Sedan utser statsministern sina ministrar. Varje minister har ansvar för ett område, till exempel skolan, vården eller kontakten med andra länder. Det formella ordet för en minister är statsråd. Regeringen består av statsministern och ett tjugotal statsråd.',
 'Ministrarna har hjälp av departement. Ett departement är en del av regeringens kontor, och det arbetar med ett visst område. De svenska departementen är ganska små. Mycket av arbetet görs i stället av statliga myndigheter.',
 'Regeringen fattar beslut tillsammans, inte varje minister för sig. Den lägger fram förslag till riksdagen, och när riksdagen har beslutat, ser regeringen till att besluten blir gjorda. Man säger att regeringen verkställer riksdagens beslut.',
 'Ett av de största förslagen är statsbudgeten. Den visar hur mycket pengar staten får in, mest genom skatt, och vad pengarna ska användas till. Regeringen gör förslaget, och riksdagen fattar beslut om det varje höst.'],
 [ch('q1', 'detail', 'Vem utser ministrarna?', ['Statsministern', 'Riksdagen', 'Talmannen', 'Folket'],
     'Sedan utser statsministern sina ministrar.', '{首相|しゅしょう}が{大臣|だいじん}たちを{任命|にんめい}します。'),
  ch('q2', 'usage', 'Vilket ord betyder samma sak som minister, men är mer formellt?', ['Statsråd', 'Regeringschef', 'Departement', 'Statsbudget'],
     'Det formella ordet för en minister är statsråd.', '「minister（{大臣|だいじん}）」の{正式|せいしき}な{言葉|ことば}は「statsråd」です。'),
  tf('q3', 'detail', 'De svenska departementen är mycket stora.', False,
     'De svenska departementen är ganska små.', 'スウェーデンの{省|しょう}はわりと{小|ちい}さいです。{仕事|しごと}の{多|おお}くは{国|くに}の{行政機関|ぎょうせいきかん}が{行|おこな}います。'),
  ch('q4', 'detail', 'Var får staten de flesta pengarna ifrån, enligt texten?', ['Från skatt', 'Från departementen', 'Från andra länder', 'Från riksdagsledamöterna'],
     'Den visar hur mycket pengar staten får in, mest genom skatt, och vad pengarna ska användas till.', '{国|くに}のお{金|かね}は、おもに{税金|ぜいきん}から{入|はい}ってきます。'),
  tf('q5', 'inference', 'En minister kan inte ensam fatta alla regeringens beslut.', True,
     'Regeringen fattar beslut tillsammans, inte varje minister för sig.', '{政府|せいふ}の{決定|けってい}は{大臣|だいじん}が{一人|ひとり}ずつではなく、みんなで{一緒|いっしょ}に{行|おこな}います。')])
conv = ('Ni pratar om regeringen i Sverige och i Japan.',
 ['Hur blir man regeringschef i Japan? Är det likt eller olikt Sverige?', 'Vilken minister skulle du vilja vara, och varför?',
  'Vad tycker du att staten ska använda mer pengar till i statsbudgeten?', 'Vad är bra och dåligt med att regeringen fattar beslut tillsammans?'])
gk(154, 'statsminister-och-ministrar', 'Statsminister och ministrar', '{首相|しゅしょう}と{大臣|だいじん}たち',
   'Lär dig förklara hur den svenska regeringen bildas och arbetar, och hur statens pengar planeras varje år.',
   'スウェーデンの{政府|せいふ}がどのように{作|つく}られ、どう{働|はたら}くのか、そして{国|くに}のお{金|かね}が{毎年|まいとし}どのように{計画|けいかく}されるのかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['politik', 'regering'],
   factSources=[('Talmannen föreslår en statsminister, och riksdagen röstar om förslaget; statsministern utser sedan övriga statsråd.', 'Regeringsformen 6 kap. 4–6 och 9 §§ (riksdagen.se)', 'årligen'),
                ('Regeringsärenden avgörs av regeringen vid regeringssammanträde, inte av varje statsråd för sig.', 'Regeringsformen 7 kap. 3 § (riksdagen.se)', 'årligen'),
                ('Riksdagen beslutar om statens budget för nästa år på hösten, efter ett förslag från regeringen.', 'Riksdagen: Så fungerar statens budget (riksdagen.se)', 'årligen')])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.kanotled.1', defSv='En sträcka på sjöar och små floder där det är bra att paddla, ofta med kartor och platser där man kan gå i land.',
    defJa='{湖|みずうみ}や{小|ちい}さな{川|かわ}をカヌーで{進|すす}むためのルート。{地図|ちず}や{上陸|じょうりく}できる{場所|ばしょ}があることが{多|おお}い。')
fix('s.drabbas.1', defSv='Råka ut för något dåligt, till exempel en sjukdom eller en olycka.',
    defJa='{病気|びょうき}や{事故|じこ}など、{悪|わる}いことに{遭|あ}う。',
    examples=[{'sv': 'Hon drabbades av en förkylning på resan.', 'ja': '{彼女|かのじょ}は{旅行中|りょこうちゅう}にかぜをひいてしまいました。'}])
reading = ('En dag i kanot', [
 'Yuki är på besök hos sin vän Anna i Värmland. En morgon cyklar de till en kanotcentral vid sjön. Där kan man hyra kanot för en dagstur eller för en hel vecka.',
 'Mannen på kanotcentralen ger dem två paddlar, en karta över kanotleden och var sin väst som håller dem uppe i vattnet. – Ha västen på hela tiden, säger han. Han visar också hur man ska kliva i kanoten: lågt och mitt på, med en hand på varje sida.',
 'Anna sitter i aktern, eftersom den som sitter bak styr kanoten. Yuki sitter fram och paddlar. På morgonen blåser det inte alls, och vattnet är helt stilla. Kanoten glider fram, och de hör bara fåglarna och paddlarna.',
 'Vid lunch går de i land på en liten lägerplats och äter sin matsäck. – Vad gör man om man kapsejsar? frågar Yuki. – Man håller sig kvar vid kanoten och släpper inte paddeln, säger Anna. Simma inte iväg mot land, om det är långt. Hon berättar att hennes bror kapsejsade i kallt vatten förra året. Efteråt drabbades han av en svår förkylning.',
 'På eftermiddagen får de motvind, och det blir tungt att paddla. De stannar nära land, där vågorna är mindre. När de lämnar tillbaka kanoten är Yuki trött i armarna, men mycket nöjd.'],
 [ch('q1', 'detail', 'Vad får Yuki och Anna på kanotcentralen?', ['Paddlar, en karta och var sin väst', 'Mat och vatten', 'Ett tält och en sovsäck', 'En motor till kanoten'],
     'Mannen på kanotcentralen ger dem två paddlar, en karta över kanotleden och var sin väst som håller dem uppe i vattnet.', 'パドル{二本|にほん}、カヌールートの{地図|ちず}、そして{一人|ひとり}ずつ{救命胴衣|きゅうめいどうい}をもらいます。'),
  ch('q2', 'inference', 'Varför sitter Anna i aktern?', ['Hon ska styra kanoten', 'Hon är rädd för vatten', 'Det är varmare där', 'Hon vill inte paddla'],
     'Anna sitter i aktern, eftersom den som sitter bak styr kanoten.', '{後|うし}ろに{座|すわ}る{人|ひと}がカヌーの{向|む}きを{決|き}めるからです。'),
  ch('q3', 'usage', 'Vad betyder det att kanoten kapsejsar?', ['Den vänder sig runt i vattnet', 'Den åker mycket snabbt', 'Den stannar vid land', 'Den blir full av fisk'],
     '– Man håller sig kvar vid kanoten och släpper inte paddeln, säger Anna.', '「kapsejsa」は、カヌーがひっくり{返|かえ}ることです。そのときはカヌーから{離|はな}れず、パドルも{放|はな}しません。'),
  tf('q4', 'detail', 'På morgonen blåser det mycket.', False,
     'På morgonen blåser det inte alls, och vattnet är helt stilla.', '{朝|あさ}は{風|かぜ}がまったくなく、{水面|すいめん}はとても{静|しず}かです。'),
  tf('q5', 'inference', 'Det var jobbigt att paddla på eftermiddagen.', True,
     'På eftermiddagen får de motvind, och det blir tungt att paddla.', '{午後|ごご}は{向|む}かい{風|かぜ}で、こぐのが{大変|たいへん}になります。')])
conv = ('Ni pratar om att paddla kanot och om turer på vatten.',
 ['Har du paddlat kanot någon gång? Hur var det?', 'Vill du helst sitta fram eller bak i en kanot? Varför?',
  'Vad skulle du ta med dig på en dagstur i kanot?', 'Vad gör du för att inte drabbas av en olycka när du är ute i naturen?'])
vd(200, 'paddla-kanot', 'Paddla kanot', 'カヌーをこぐ',
   'Lär dig att berätta om en dagstur i kanot: att hyra kanot, att kliva i och styra, och vad man gör om kanoten välter.',
   'カヌーの{日帰|ひがえ}りツアーについて、カヌーを{借|か}りること、{乗|の}り{込|こ}み{方|かた}や{操作|そうさ}、ひっくり{返|かえ}ったときにどうするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['friluftsliv', 'vatten', 'kanot'],
   factSources=[('Den som paddlar ska alltid ha flytvästen på, och om kanoten kapsejsar ska man hålla sig kvar vid den och inte släppa paddeln. I kallt vatten är det oftast ingen bra idé att simma långt mot land.', 'Transportstyrelsen och Svenska Kanotförbundet: Råd och tips till dig som vill paddla (TS201508)', 'årligen')])

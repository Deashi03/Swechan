import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kantsten.1', explanation={'sv': 'Kantstenen är kanten mellan trottoaren och körbanan. Den skyddar fotgängare från bilarna och leder bort regnvatten. Vid övergångsställen gör man ofta kantstenen lägre, så att det blir lättare för barnvagnar, rullstolar och för dem som har svårt att gå.',
    'ja': '「kantsten」は、{歩道|ほどう}と{車道|しゃどう}の{境|さかい}の{縁|ふち}です。{歩行者|ほこうしゃ}を{車|くるま}から{守|まも}り、{雨水|あまみず}を{流|なが}します。{横断歩道|おうだんほどう}のところでは、ベビーカーや{車|くるま}いす、{歩|ある}くのが{難|むずか}しい{人|ひと}が{通|とお}りやすいように、{縁石|えんせき}を{低|ひく}くすることがよくあります。'})
fix('s.bebyggelse.1', examples=[
    {'sv': 'Den gamla bebyggelsen i stadsdelen ska få stå kvar.', 'ja': 'この{地区|ちく}の{古|ふる}い{建物|たてもの}は{残|のこ}されることになっています。'},
    {'sv': 'Utanför staden finns det inte så mycket bebyggelse.', 'ja': '{町|まち}の{外|そと}には、{建物|たてもの}はあまりありません。'}],
    explanation={'sv': 'Bebyggelse är ett ord för alla hus i ett område tillsammans. Man talar om tät bebyggelse, låg eller hög bebyggelse, och om äldre bebyggelse. Ordet är vanligt i planer och nyheter, till exempel när det står att en skogsbrand kom nära bebyggelse.',
    'ja': '「bebyggelse」は、ある{地域|ちいき}の{建物|たてもの}をまとめて{言|い}う{言葉|ことば}です。「tät（{密|みつ}な）」「låg（{低|ひく}い）」「hög（{高|たか}い）」「äldre（{古|ふる}い）」などと{一緒|いっしょ}に{使|つか}います。{計画|けいかく}やニュースでよく{使|つか}われ、たとえば「{山火事|やまかじ}が{市街地|しがいち}の{近|ちか}くまで{来|き}た」と{言|い}うときにも{出|で}てきます。'})
reading = ('Hur en stadsdel planeras', [
 'När kommunen planerar en ny stadsdel måste den tänka på mycket mer än husen. Bebyggelsen ska passa ihop med gatorna, och människor ska kunna gå, cykla och vara ute på ett tryggt sätt.',
 'Många som planerar städer vill i dag bygga en kvartersstad, som i en äldre innerstad. Gatorna går i ett nät, och husen står i slutna kvarter med en gård i mitten. Mot gatan finns butiker och portar, så att det blir liv på gatorna. Motsatsen är områden från 1960- och 1970-talen, där höga hus står fritt och bilar och fotgängare har olika vägar.',
 'Detaljerna är också viktiga. Trottoaren ska vara bred, och vid övergångsställen gör man kantstenen lägre, så att det blir lättare för barnvagnar och rullstolar. Bra gatubelysning gör att människor känner sig tryggare när det är mörkt. Till och med gatunamnen planeras: i ett område kan alla gator ha namn efter blommor.',
 'Ett gångstråk är en väg där många människor går, till exempel mellan stationen och centrum eller längs vattnet. Planerarna vill att gångstråken ska vara gröna och ha bra ljus, så att fler väljer att gå i stället för att ta bilen.',
 'Till sist behövs grönt. Ett grönområde är ofta stort, som en park eller en skog. En grönyta kan vara liten, till exempel gräs mellan två hus. När staden växer är det lätt att grönytorna försvinner, och därför försöker många kommuner skydda dem.'],
 [ch('q1', 'detail', 'Vad finns i mitten av ett slutet kvarter?', ['En gård', 'En parkering', 'En huvudgata', 'Ett höghus'],
     'Gatorna går i ett nät, och husen står i slutna kvarter med en gård i mitten.', '{中庭|なかにわ}を{囲|かこ}む{街区|がいく}の{真|ま}ん{中|なか}には{中庭|なかにわ}があります。'),
  tf('q2', 'inference', 'I en kvartersstad finns det ofta butiker mot gatan.', True,
     'Mot gatan finns butiker och portar, så att det blir liv på gatorna.', '{街区型|がいくがた}の{街|まち}では、{通|とお}りに{面|めん}して{店|みせ}があります。'),
  ch('q3', 'detail', 'Varför gör man kantstenen lägre vid övergångsställen?', ['Det blir lättare för barnvagnar och rullstolar', 'Bilarna ska köra fortare', 'Regnvattnet ska stanna kvar', 'Det blir billigare att bygga'],
     'Trottoaren ska vara bred, och vid övergångsställen gör man kantstenen lägre, så att det blir lättare för barnvagnar och rullstolar.', 'ベビーカーや{車|くるま}いすが{通|とお}りやすくなるように{低|ひく}くします。'),
  ch('q4', 'usage', 'Vad kallas en liten yta med gräs mellan två hus?', ['En grönyta', 'Ett gångstråk', 'En kvartersstad', 'En bebyggelse'],
     'En grönyta kan vara liten, till exempel gräs mellan två hus.', '{建物|たてもの}の{間|あいだ}の{小|ちい}さな{芝生|しばふ}は「grönyta」です。'),
  tf('q5', 'inference', 'Planerarna vill att bra gångstråk ska få fler att ta bilen.', False,
     'Planerarna vill att gångstråken ska vara gröna och ha bra ljus, så att fler väljer att gå i stället för att ta bilen.', '{計画|けいかく}する{人|ひと}は、{車|くるま}ではなく{歩|ある}くことを{選|えら}ぶ{人|ひと}を{増|ふ}やしたいのです。')])
conv = ('Ni är med i ett samråd om en ny stadsdel och diskuterar hur den borde se ut.',
 ['Vill du hellre bo i en kvartersstad eller bland höga hus med stora gräsmattor?', 'Vad gör att du känner dig trygg på en gata när det är mörkt?',
  'Hur viktiga är grönområden för dig i vardagen?', 'Vad skulle du vilja att gatorna i en ny stadsdel hette?'])
fo(199, 'stadens-kvarter-och-gronytor', 'Stadens kvarter och grönytor', '{町|まち}の{街区|がいく}と{緑地|りょくち}',
   'Lär dig beskriva hur en stadsdel planeras, från kvarteren och gatorna till grönytorna.',
   '{街区|がいく}や{通|とお}りから{緑地|りょくち}まで、{町|まち}の{地区|ちく}がどう{計画|けいかく}されるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kommun', 'stad'])

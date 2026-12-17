import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "ingång" lärs inte ut före modulen. Orden svära trohet, ed, riddare m.fl. kommer först i tiomodul 175,
# så lästexten om feodalismen använder bara modulens egna ord.
fix('s.klassisk.2', explanation={'sv': 'Klassisk kan betyda från antiken, till exempel klassisk arkitektur eller klassiska språk, alltså latin och grekiska. Byggnader i klassisk stil har ofta pelare och en triangel ovanför dörren, som ett grekiskt tempel. Ordet har också en annan vanlig betydelse: något som är gammalt och mycket bra, som klassisk musik.',
    'ja': '「klassisk」は「{古代|こだい}の」という{意味|いみ}にもなり、「klassisk arkitektur（{古典建築|こてんけんちく}）」や、ラテン{語|ご}とギリシャ{語|ご}を{指|さ}す「klassiska språk（{古典語|こてんご}）」のように{使|つか}います。{古典様式|こてんようしき}の{建物|たてもの}には、ギリシャの{神殿|しんでん}のように、{柱|はしら}と{入|い}り{口|ぐち}の{上|うえ}の{三角形|さんかくけい}の{部分|ぶぶん}があることが{多|おお}いです。「klassisk musik（クラシック{音楽|おんがく}）」のように、「{古|ふる}くてとてもよい」というもう{一|ひと}つのよく{使|つか}う{意味|いみ}もあります。'})

reading = ('Antikens ruiner och medeltidens län', [
 'Efter Roms fall stod många byggnader tomma. Med tiden blev de ruiner. På många platser tog människor stenarna och byggde nya hus av dem. Vackra statyer av vit marmor hamnade under jorden och glömdes bort.',
 'Under medeltiden växte ett nytt sätt att ordna makten fram i Europa. Det kallas feodalism. Kungen ägde mycket jord, men han kunde inte styra allt själv. Därför gav han ett län, alltså ett område, till en man med makt.',
 'Den som fick ett län blev kungens vasall, och kungen blev hans länsherre. Vasallen lovade att vara trogen och att komma med soldater när kungen behövde dem. I stället fick han jord och beskydd. En vasall kunde i sin tur ge en del av sin jord till andra män och bli deras länsherre.',
 'Under medeltiden hade man glömt mycket av antikens kultur. Men i slutet av medeltiden började människor i Italien intressera sig för den igen. De studerade ruinerna och läste de klassiska texterna på latin och grekiska. Det gamla Rom inspirerade konstnärer att göra nya statyer och byggnader i klassisk stil.',
 'Än i dag ser man spåren av det. Många byggnader i Europa har pelare och statyer i klassisk stil, och marmor är fortfarande ett fint material.'],
 [ch('q1', 'detail', 'Vad hände med många romerska byggnader efter Roms fall?', ['De blev ruiner', 'De blev län', 'De blev kyrkor av marmor', 'De såldes till kungen'],
     'Med tiden blev de ruiner.', '{時|とき}がたつにつれて、それらは{廃墟|はいきょ}になりました。'),
  ch('q2', 'detail', 'Vad lovade vasallen sin länsherre?', ['Att vara trogen och komma med soldater', 'Att betala för marmor', 'Att bygga statyer', 'Att ge honom ett län'],
     'Vasallen lovade att vara trogen och att komma med soldater när kungen behövde dem.', '{家臣|かしん}は{忠実|ちゅうじつ}であること、そして{王|おう}が{必要|ひつよう}とするときに{兵|へい}を{連|つ}れて{来|く}ることを{約束|やくそく}しました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Den lilla staden stod under kungens …”', ['beskydd', 'ruin', 'staty', 'marmor'],
     'I stället fick han jord och beskydd.', '{強|つよ}い{者|もの}が{弱|よわ}い{者|もの}を{守|まも}ることは「beskydd（{保護|ほご}）」です。「stå under någons beskydd（{誰|だれ}かの{保護|ほご}の{下|もと}にある）」と{言|い}います。'),
  tf('q4', 'inference', 'En man kunde vara vasall och länsherre på samma gång.', True,
     'En vasall kunde i sin tur ge en del av sin jord till andra män och bli deras länsherre.', '{家臣|かしん}は{自分|じぶん}の{土地|とち}の{一部|いちぶ}を{他|ほか}の{人|ひと}に{与|あた}えて、その{人|ひと}たちの{領主|りょうしゅ}になることもできました。'),
  tf('q5', 'inference', 'Konstnärerna i Italien i slutet av medeltiden var inte intresserade av antiken.', False,
     'Det gamla Rom inspirerade konstnärer att göra nya statyer och byggnader i klassisk stil.', '{古代|こだい}ローマは{芸術家|げいじゅつか}たちに{刺激|しげき}を{与|あた}え、{古典様式|こてんようしき}の{新|あたら}しい{像|ぞう}や{建物|たてもの}が{作|つく}られました。')])
conv = ('Ni pratar om hur gamla tider lever kvar i dag.',
 ['Har du besökt en ruin eller ett gammalt slott? Hur var det?', 'Finns det byggnader i klassisk stil i din stad?',
  'Japan hade också ett system med herrar och vasaller. Vad vet du om det?', 'Vad inspirerar dig när du ska skapa något nytt?'])
gk(169, 'antikens-ruiner-och-medeltidens-lan', 'Antikens ruiner och medeltidens län', '{古代|こだい}の{遺跡|いせき}と{中世|ちゅうせい}の{封土|ほうど}',
   'Lär dig vad som hände med Roms byggnader efter rikets fall, hur makten var ordnad under medeltiden med herrar och vasaller och hur antiken senare blev en förebild igen.',
   'ローマ{帝国|ていこく}が{滅|ほろ}びたあと{建物|たてもの}がどうなったか、{中世|ちゅうせい}に{領主|りょうしゅ}と{家臣|かしん}によって{権力|けんりょく}がどのように{組|く}み{立|た}てられていたか、そして{古代|こだい}がのちにどのようにして{再|ふたた}びお{手本|てほん}になったかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'medeltiden', 'feodalism'],
   factSources=[('Renässansen började i Italien under senmedeltiden med ett nytt intresse för antikens kultur.', 'Nationalencyklopedin, ”renässans”', 'aldrig')])

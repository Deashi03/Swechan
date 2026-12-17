import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.grunda.1', defSv='Skapa något nytt, till exempel ett parti, ett företag eller en förening.',
    explanation={'sv': 'Den som grundar något skapar det från början, till exempel ett parti, ett företag eller en förening. Personen kallas grundare.',
                 'ja': 'grunda は、{政党|せいとう}や{会社|かいしゃ}、{団体|だんたい}などを{最初|さいしょ}から{作|つく}ることです。その{人|ひと}を grundare（{創設者|そうせつしゃ}）と{言|い}います。'})

fix('s.partikongress.1', explanation={
 'sv': 'Partikongressen är det högsta beslutande mötet i ett parti. Där bestämmer man om partiprogrammet och väljer ofta partiledaren. Vissa partier kallar mötet partistämma i stället.',
 'ja': '「partikongress」は{政党|せいとう}の{最高決定機関|さいこうけっていきかん}となる{会議|かいぎ}です。そこで{党綱領|とうこうりょう}を{決|き}め、{多|おお}くの{場合|ばあい}{党首|とうしゅ}も{選|えら}びます。{党|とう}によっては「partistämma」と{呼|よ}ぶこともあります。'})
reading = ('Från parti till lagförslag', [
 'Människor som tycker lika i viktiga frågor kan grunda ett parti. Några partier i Sverige grundades för mer än hundra år sedan, medan andra är ganska nya. Ett parti har medlemmar, men oftast många fler anhängare. En anhängare stöder partiet och röstar kanske på det, men behöver inte vara medlem.',
 'Det högsta mötet i ett parti är partikongressen. Där bestämmer personer som medlemmarna har valt vad partiet ska tycka, och ofta väljer de också partiledaren. Partier som har fått tillräckligt många röster i val får partistöd, alltså pengar från staten. Tanken är att partierna inte ska behöva vara beroende av pengar från några få rika personer.',
 'Men hur blir ett förslag till en lag? Oftast kommer lagförslaget från regeringen. Då kallas det en proposition. Regeringen lägger fram propositionen för riksdagen, och riksdagen röstar om den. Riksdagen kan säga ja, säga nej eller ändra förslaget. Även riksdagsledamöterna kan lägga fram egna förslag.',
 'Den största propositionen varje år är budgetpropositionen. Där visar regeringen hur den vill använda statens pengar under nästa år. Samtidigt lägger de andra partierna fram egna förslag till statsbudget. Sedan röstar riksdagen om vilket förslag som ska gälla.'],
 [ch('q1', 'usage', 'Vad är en anhängare till ett parti?', ['En person som stöder partiet', 'En person som har grundat partiet', 'Ett möte i partiet', 'Pengar från staten'],
     'En anhängare stöder partiet och röstar kanske på det, men behöver inte vara medlem.', '{支持者|しじしゃ}は{党|とう}を{支持|しじ}する{人|ひと}で、{党員|とういん}である{必要|ひつよう}はありません。'),
  ch('q2', 'detail', 'Vad kallas ett lagförslag från regeringen?', ['En proposition', 'En partikongress', 'Ett partistöd', 'En anhängare'],
     'Då kallas det en proposition.', '{政府|せいふ}からの{法案|ほうあん}は「proposition」と{呼|よ}ばれます。'),
  tf('q3', 'detail', 'Riksdagen kan ändra regeringens förslag.', True,
     'Riksdagen kan säga ja, säga nej eller ändra förslaget.', '{国会|こっかい}は{案|あん}に{賛成|さんせい}することも、{反対|はんたい}することも、{修正|しゅうせい}することもできます。'),
  ch('q4', 'inference', 'Varför får partierna partistöd från staten?', ['Så att de inte ska bli beroende av några få rika personer', 'Så att de kan betala riksdagsledamöterna', 'Så att de slipper ha medlemmar', 'Så att regeringen kan bestämma vad de tycker'],
     'Tanken är att partierna inte ska behöva vara beroende av pengar från några få rika personer.', '{一部|いちぶ}のお{金持|かねも}ちのお{金|かね}に{頼|たよ}らなくてもよいように、という{考|かんが}えです。'),
  tf('q5', 'inference', 'Bara regeringen lägger fram förslag till statsbudget.', False,
     'Samtidigt lägger de andra partierna fram egna förslag till statsbudget.', '{同時|どうじ}に、ほかの{政党|せいとう}もそれぞれ{予算|よさん}の{案|あん}を{出|だ}します。')])
conv = ('Ni pratar om hur partier arbetar och hur nya lagar blir till.',
 ['Vad tycker du om att staten ger pengar till partierna?', 'Vilket förslag till en ny lag skulle du vilja lägga fram?',
  'Hur blir en ny lag till i Japan? Är det likt Sverige?', 'Kan man vara anhängare av ett parti utan att rösta på det?'])
gk(173, 'fran-parti-till-lagforslag', 'Från parti till lagförslag', '{政党|せいとう}から{法案|ほうあん}へ',
   'Lär dig förklara hur ett parti är ordnat och får pengar, och hur ett förslag från regeringen kan bli en ny lag.',
   '{政党|せいとう}がどのような{組織|そしき}で、どうやってお{金|かね}を{得|え}るのか、そして{政府|せいふ}の{提案|ていあん}がどのように{新|あたら}しい{法律|ほうりつ}になるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'partier', 'riksdag'],
   factSources=[('Partier som fått tillräckligt många röster i riksdagsval får statligt partistöd.', 'Lagen (1972:625) om statligt stöd till politiska partier (riksdagen.se)', 'årligen'),
                ('Riksdagsledamöter kan lägga fram egna förslag (motioner), och riksdagen kan bifalla, avslå eller ändra regeringens propositioner.', 'Riksdagsordningen 9 och 10 kap. (riksdagen.se)', 'årligen'),
                ('Regeringen lämnar budgetpropositionen till riksdagen på hösten.', 'Riksdagsordningen 9 kap. (riksdagen.se)', 'årligen')])

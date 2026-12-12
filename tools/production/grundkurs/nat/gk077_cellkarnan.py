import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.röd-blodkropp.1', explanation={
    'sv': 'Röda blodkroppar är mycket små celler, och det finns väldigt många av dem i blodet. De hämtar syre från luften som kommer in i kroppen och lämnar det i alla delar av kroppen. Det är de som gör blodet rött. En röd blodkropp lever i ungefär fyra månader. Om man har för få röda blodkroppar blir man trött.',
    'ja': '「röda blodkroppar」は、{血液|けつえき}の{中|なか}にとてもたくさんある、とても{小|ちい}さな{細胞|さいぼう}です。{体|からだ}に{入|はい}ってきた{空気|くうき}から{酸素|さんそ}を{受|う}け{取|と}り、{体|からだ}のすべての{部分|ぶぶん}に{届|とど}けます。{血液|けつえき}を{赤|あか}くしているのはこの{細胞|さいぼう}です。{赤血球|せっけっきゅう}は{約|やく}4か{月|げつ}{生|い}きます。{数|かず}が{少|すく}なすぎると{疲|つか}れやすくなります。'})
fix('s.spricka-verb.2', defSv='Om en plan eller ett samtal: inte hålla, så att det inte blir som man har tänkt.',
    defJa='{計画|けいかく}や{話|はな}し{合|あ}いなどが、{思|おも}っていたとおりにならない。',
    examples=[{'sv': 'Förhandlingarna sprack efter tre dagar.', 'ja': '{交渉|こうしょう}は3{日|か}{後|ご}に{決裂|けつれつ}しました。'},
              {'sv': 'Våra planer sprack, och resan blev dyrare.', 'ja': '{計画|けいかく}がうまくいかず、{旅行|りょこう}は{高|たか}くつきました。'}])
fix('s.cellkärna.1',
    defSv='En rund organell inne i cellen där cellens gener finns. Den styr vad cellen gör.',
    defJa='{細胞|さいぼう}の{中|なか}にある{丸|まる}い{細胞小器官|さいぼうしょうきかん}。{遺伝子|いでんし}が{入|はい}っていて、{細胞|さいぼう}の{働|はたら}きを{指示|しじ}する。',
    explanation={'sv': 'Cellkärnan är ofta den största organellen i en djurcell. Där ligger generna, som bestämmer hur cellen ska arbeta. Därför brukar man säga att cellkärnan är cellens styrcentral. I biologi säger man ofta bara kärnan, till exempel: Kärnan styr cellen.',
                 'ja': '{細胞核|さいぼうかく}は、{動物細胞|どうぶつさいぼう}ではたいていいちばん{大|おお}きな{細胞小器官|さいぼうしょうきかん}です。そこには、{細胞|さいぼう}がどう{働|はたら}くかを{決|き}める{遺伝子|いでんし}があります。そのため{細胞核|さいぼうかく}は{細胞|さいぼう}の{司令塔|しれいとう}だとよく{言|い}われます。{生物|せいぶつ}の{授業|じゅぎょう}では「kärnan（{核|かく}）」とだけ{言|い}うことも{多|おお}いです。'})
fix('s.kärnmembran.1', explanation={
    'sv': 'Kärnmembranet är som ett skal runt cellkärnan. Det består av två hinnor, en inre och en yttre. Det skyddar generna och håller dem på plats, men det har små hål så att ämnen kan gå in och ut.',
    'ja': '{核膜|かくまく}は、{細胞核|さいぼうかく}のまわりの{殻|から}のようなものです。{内側|うちがわ}と{外側|そとがわ}の{二枚|にまい}の{膜|まく}からできています。{遺伝子|いでんし}を{守|まも}り、その{場所|ばしょ}にとどめていますが、{物質|ぶっしつ}が{出入|でい}りできる{小|ちい}さな{穴|あな}もあります。'})
fix('s.kärnpor.1',
    examples=[{'sv': 'Genom kärnporerna går meddelanden ut till resten av cellen.', 'ja': '{核膜孔|かくまくこう}を{通|とお}って、{情報|じょうほう}が{細胞|さいぼう}のほかの{部分|ぶぶん}に{伝|つた}えられます。'},
              {'sv': 'Många ämnen kan bara komma in i kärnan genom kärnporerna.', 'ja': '{多|おお}くの{物質|ぶっしつ}は、{核膜孔|かくまくこう}を{通|とお}ってしか{核|かく}に{入|はい}れません。'}],
    explanation={'sv': 'Kärnporer är små öppningar i kärnmembranet. De fungerar som dörrar som bara öppnas för vissa ämnen. På så sätt kan meddelanden från generna komma ut i cytoplasman, och ämnen som cellkärnan behöver kan komma in.',
                 'ja': '{核膜孔|かくまくこう}は、{核膜|かくまく}にある{小|ちい}さな{入|い}り{口|ぐち}です。{決|き}まった{物質|ぶっしつ}にだけ{開|ひら}くドアのように{働|はたら}きます。こうして{遺伝子|いでんし}からの{指示|しじ}が{細胞質|さいぼうしつ}に{出|で}ていき、{核|かく}に{必要|ひつよう}な{物質|ぶっしつ}が{中|なか}に{入|はい}ります。'})
fix('s.nukleol.1', defSv='En liten och mörk del inne i cellkärnan.',
    defJa='{細胞核|さいぼうかく}の{中|なか}にある、{小|ちい}さくて{黒|くろ}っぽい{部分|ぶぶん}。')
fix('s.arvsmassa.1', explanation={
    'sv': 'Arvsmassa är alla gener tillsammans, alltså hela den information som finns i cellerna och som går vidare från föräldrar till barn. Ordet säger att det är något som man får från sina föräldrar. Forskare kan i dag läsa av arvsmassan hos djur och växter.',
    'ja': '「arvsmassa」は{遺伝子|いでんし}{全体|ぜんたい}、つまり{細胞|さいぼう}の{中|なか}にあり、{親|おや}から{子|こ}へ{伝|つた}わる{情報|じょうほう}のすべてです。「{親|おや}から{受|う}け{継|つ}ぐもの」という{意味|いみ}の{言葉|ことば}です。{今|いま}では{研究者|けんきゅうしゃ}が{動植物|どうしょくぶつ}のゲノムを{読|よ}み{取|と}ることができます。'})
fix('s.eukaryot.1', explanation={
    'sv': 'Ordet eukaryot betyder ungefär ”med riktig kärna”. Alla djur, växter och svampar, och många encelliga organismer som amöbor och jäst, är eukaryoter. Deras celler har en cellkärna och andra organeller med en hinna runt sig.',
    'ja': '「eukaryot」は、「ほんとうの{核|かく}をもつ」という{意味|いみ}の{言葉|ことば}です。{動物|どうぶつ}、{植物|しょくぶつ}、{菌類|きんるい}のすべてと、アメーバや{酵母|こうぼ}などの{多|おお}くの{単細胞生物|たんさいぼうせいぶつ}が{真核生物|しんかくせいぶつ}です。その{細胞|さいぼう}には、{核|かく}や、{膜|まく}に{包|つつ}まれたほかの{細胞小器官|さいぼうしょうきかん}があります。'})
reading = ('Kärnan i cellen', [
 'Nästan alla celler i kroppen har en cellkärna. Den är ofta den största organellen i cellen, och i mikroskopet syns den som en mörk prick. I cellkärnan finns arvsmassan, alltså alla gener som vi har fått från våra föräldrar. Därför styr cellkärnan vad cellen gör.',
 'Runt cellkärnan ligger kärnmembranet, en hinna i två lager. Det skyddar arvsmassan. I kärnmembranet finns små hål, som kallas kärnporer. Genom dem kan ämnen och meddelanden gå in i och ut ur kärnan. Inne i kärnan syns ofta en liten mörk del. Det är nukleolen.',
 'Det finns celler som saknar cellkärna. Människans röda blodkroppar har ingen kärna. De är fulla av ett ämne som tar upp syre, och de för syret runt i kroppen. Om man lägger dem i rent vatten, sväller de och kan spricka.',
 'Organismer vars celler har en cellkärna kallas eukaryoter. Djur, växter och svampar är eukaryoter. Även jäst, som man bakar bröd med, är en eukaryot, fast den bara består av en cell.',
 'Bakterier är annorlunda. En bakterie är också en enda cell, men den har ingen cellkärna. Dess gener ligger fritt i cytoplasman. Därför är bakterier inte eukaryoter.'],
 [ch('q1', 'detail', 'Var finns arvsmassan i en djurcell?', ['I cellkärnan', 'I cellmembranet', 'I kärnporerna', 'I blodet'],
     'I cellkärnan finns arvsmassan, alltså alla gener som vi har fått från våra föräldrar.', '{細胞核|さいぼうかく}の{中|なか}に、{親|おや}から{受|う}け{継|つ}いだすべての{遺伝子|いでんし}があります。'),
  tf('q2', 'detail', 'Människans röda blodkroppar har en cellkärna.', False,
     'Människans röda blodkroppar har ingen kärna.', 'ヒトの{赤血球|せっけっきゅう}には{核|かく}がありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Ämnen går in i och ut ur kärnan genom små hål som kallas …”', ['kärnporer', 'nukleoler', 'eukaryoter', 'bakterier'],
     'I kärnmembranet finns små hål, som kallas kärnporer.', '{核膜|かくまく}にある{小|ちい}さな{穴|あな}を「kärnporer（{核膜孔|かくまくこう}）」と{呼|よ}びます。'),
  tf('q4', 'inference', 'Jäst och bakterier är båda eukaryoter.', False,
     'Därför är bakterier inte eukaryoter.', '{酵母|こうぼ}は{真核生物|しんかくせいぶつ}ですが、{細菌|さいきん}には{核|かく}がないので{真核生物|しんかくせいぶつ}ではありません。'),
  ch('q5', 'inference', 'Varför är en svamp en eukaryot?', ['Dess celler har en cellkärna', 'Den består bara av en cell', 'Den har inga gener', 'Den saknar cytoplasma'],
     'Organismer vars celler har en cellkärna kallas eukaryoter.', '{細胞|さいぼう}に{核|かく}がある{生物|せいぶつ}を{真核生物|しんかくせいぶつ}と{呼|よ}ぶからです。')])
conv = ('Ni pratar om celler, gener och arv.',
 ['Vad har du fått från dina föräldrar, tror du – utseende, sätt att vara, något annat?', 'Har du bakat bröd med jäst? Vad händer med degen?',
  'Varför tror du att röda blodkroppar inte behöver en cellkärna?', 'Var i vardagen hör man om bakterier?'])
gk(77, 'cellkarnan', 'Cellkärnan', '{細胞核|さいぼうかく}',
   'Lär dig beskriva cellkärnan och dess delar, vad arvsmassan gör, och skilja mellan organismer med och utan cellkärna.',
   '{細胞核|さいぼうかく}とその{部分|ぶぶん}、{遺伝情報|いでんじょうほう}の{働|はたら}きを{説明|せつめい}し、{核|かく}のある{生物|せいぶつ}とない{生物|せいぶつ}を{区別|くべつ}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'cellbiologi'])

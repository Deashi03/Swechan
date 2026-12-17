import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.ekosystemtjänst.1', defSv='Något bra som naturen ger människor, till exempel rent vatten, bördig jord eller insekter som för pollen mellan blommor.',
 examples=[
 {'sv': 'Insekter som för pollen mellan blommor ger oss en viktig ekosystemtjänst.', 'ja': '{花|はな}から{花|はな}へ{花粉|かふん}を{運|はこ}ぶ{昆虫|こんちゅう}は、{大切|たいせつ}な{生態系|せいたいけい}サービスをもたらしてくれます。'},
 {'sv': 'Skogen ger många ekosystemtjänster, till exempel rent vatten och trä att bygga med.', 'ja': '{森|もり}は、きれいな{水|みず}や{建物|たてもの}に{使|つか}う{木|き}など、たくさんの{生態系|せいたいけい}サービスをもたらします。'}],
 explanation={'sv': 'Ekosystemtjänster är allt som naturen gör för oss utan att vi betalar för det: insekter för pollen till växter som vi äter, skogar ger trä och tar upp koldioxid, våtmarker gör vattnet renare och naturen ger oss vila och rekreation. Ordet används ofta i miljöpolitik för att visa att naturen har ett värde för samhället.',
 'ja': '「ekosystemtjänst（{生態系|せいたいけい}サービス）」は、{自然|しぜん}がお{金|かね}をとらずに{私|わたし}たちにしてくれることすべてです。{昆虫|こんちゅう}が{作物|さくもつ}の{花粉|かふん}を{運|はこ}び、{森|もり}が{木材|もくざい}をくれて{二酸化炭素|にさんかたんそ}を{吸収|きゅうしゅう}し、{湿地|しっち}が{水|みず}をきれいにし、{自然|しぜん}が{休|やす}みと{休養|きゅうよう}の{場|ば}をくれます。{自然|しぜん}が{社会|しゃかい}にとって{価値|かち}をもつことを{示|しめ}すために、{環境政策|かんきょうせいさく}でよく{使|つか}われる{言葉|ことば}です。'})
fix('s.pollinatör.1', examples=[
 {'sv': 'Biet är en viktig pollinatör.', 'ja': 'ミツバチは{大切|たいせつ}な{送粉者|そうふんしゃ}です。'},
 {'sv': 'Blommor längs åkern hjälper vilda pollinatörer.', 'ja': '{畑|はたけ}のまわりに{咲|さ}く{花|はな}は、{野生|やせい}の{送粉者|そうふんしゃ}を{助|たす}けます。'}],
 explanation={'sv': 'En pollinatör är ett djur som för pollen mellan blommor. I Sverige är olika sorters bin de viktigaste pollinatörerna, men också fjärilar, blomflugor och skalbaggar hjälper till. I andra delar av världen kan även fåglar och fladdermöss vara pollinatörer.',
 'ja': '「pollinatör（{送粉者|そうふんしゃ}）」は{花|はな}から{花|はな}へ{花粉|かふん}を{運|はこ}ぶ{動物|どうぶつ}です。スウェーデンではいろいろな{種類|しゅるい}のハチがもっとも{大切|たいせつ}ですが、チョウ、ハナアブ、{甲虫|こうちゅう}も{手伝|てつだ}います。{世界|せかい}のほかの{地域|ちいき}では、{鳥|とり}やコウモリが{送粉者|そうふんしゃ}になることもあります。'})
fix('s.pollinera.1', examples=[
 {'sv': 'Bina pollinerar blommorna på träden.', 'ja': 'ハチが{木|き}の{花|はな}を{受粉|じゅふん}させます。'},
 {'sv': 'Många fruktträd pollineras av bin.', 'ja': '{多|おお}くの{果樹|かじゅ}は、ハチによって{受粉|じゅふん}します。'}],
 explanation={'sv': 'Att pollinera betyder att föra pollen från en blomma till en annan. Om ingen gör det, får många växter inga frön och ingen frukt. Det är oftast insekter som pollinerar, till exempel bin och fjärilar, men vinden kan också föra pollen.',
 'ja': '「pollinera」は、{花粉|かふん}を{花|はな}から{花|はな}へ{運|はこ}ぶことです。そうしないと、{多|おお}くの{植物|しょくぶつ}は{種|たね}も{実|み}もできません。{受粉|じゅふん}を{助|たす}けるのはたいていハチやチョウなどの{昆虫|こんちゅう}ですが、{風|かぜ}が{花粉|かふん}を{運|はこ}ぶこともあります。'})
fix('s.fröspridning.1', explanation={'sv': 'Fröspridning betyder att fröna sprids bort från den växt där de har vuxit. Det är viktigt, för om alla frön föll rakt ner skulle plantorna stå för tätt. Vissa frön har vingar eller små hår och flyger med vinden. Andra har krokar som fastnar i djurens päls, eller sitter i bär som fåglar äter. Vissa frön flyter och sprids med vatten.',
 'ja': '「fröspridning（{種子散布|しゅしさんぷ}）」は、{種|たね}が{親|おや}の{植物|しょくぶつ}から{離|はな}れた{所|ところ}へ{広|ひろ}がることです。もしすべての{種|たね}が{真下|ました}に{落|お}ちたら、{苗|なえ}が{密集|みっしゅう}しすぎてしまうので、とても{大切|たいせつ}です。{翼|つばさ}や{小|ちい}さな{毛|け}があって{風|かぜ}に{乗|の}って{飛|と}ぶ{種|たね}もあれば、かぎがあって{動物|どうぶつ}の{毛|け}にくっつく{種|たね}、{鳥|とり}が{食|た}べる{実|み}の{中|なか}にある{種|たね}もあります。{水|みず}に{浮|う}いて{運|はこ}ばれる{種|たね}もあります。'})
reading = ('Det naturen gör gratis', [
 'Naturen gör mycket för oss utan att vi betalar för det. Skogen gör luften och vattnet renare, och jorden ger oss mat. Sådant kallas ekosystemtjänster. Ordet används för att visa att naturen har ett värde för samhället, också i pengar.',
 'En av de viktigaste tjänsterna är att insekter pollinerar växter. En pollinatör för pollen från blomma till blomma, så att växten kan få frön och frukt. I Sverige är humlan särskilt viktig, eftersom den kan flyga även när det är kallt och regnar. Utan pollinatörer skulle det bli mycket mindre äpplen, jordgubbar och blåbär.',
 'Djur hjälper också till med fröspridning. En fågel som äter bär lämnar fröna någon annanstans, och där kan en ny planta växa. På så sätt kan en skog långsamt sprida sig till nya platser.',
 'En annan tjänst är att naturen håller skadedjur borta. En bladlus suger saft ur växter och kan förstöra en hel odling. Men en nyckelpiga kan äta flera tusen bladlöss under sitt liv. Om det finns många nyckelpigor behöver bonden alltså mindre gift.',
 'Alla relationer i naturen är inte bra för båda. En parasit lever på eller i ett annat djur, som kallas värd, och tar mat från det. Men även parasiter har en plats i naturen: de kan till exempel se till att en art inte blir för vanlig. Om vi förstör för mycket kan hela systemet gå sönder, och då försvinner tjänsterna. Det är dyrt och svårt att ersätta dem.'],
 [ch('q1', 'detail', 'Vad är en ekosystemtjänst?', ['Något som naturen gör för oss utan att vi betalar', 'Ett företag som städar i naturen', 'En insekt som förstör växter', 'Ett gift som bonden använder'],
     'Naturen gör mycket för oss utan att vi betalar för det.', '{自然|しぜん}は、お{金|かね}を{払|はら}わなくても{私|わたし}たちのためにたくさんのことをしてくれます。'),
  tf('q2', 'detail', 'Humlan kan flyga även när det är kallt.', True,
     'I Sverige är humlan särskilt viktig, eftersom den kan flyga även när det är kallt och regnar.', 'マルハナバチは{寒|さむ}いときや{雨|あめ}のときでも{飛|と}べるので、スウェーデンではとくに{大切|たいせつ}です。'),
  ch('q3', 'inference', 'Varför behöver bonden mindre gift om det finns många nyckelpigor?', ['Nyckelpigorna äter bladlössen', 'Nyckelpigorna pollinerar blommorna', 'Nyckelpigorna lever som parasiter', 'Nyckelpigorna sprider frön'],
     'Men en nyckelpiga kan äta flera tusen bladlöss under sitt liv.', 'テントウムシは{一生|いっしょう}のうちに{何千匹|なんぜんびき}ものアブラムシを{食|た}べるからです。'),
  ch('q4', 'usage', 'Vad kallas djuret som en parasit lever på eller i?', ['Värd', 'Pollinatör', 'Skadedjur', 'Bladlus'],
     'En parasit lever på eller i ett annat djur, som kallas värd, och tar mat från det.', '{寄生生物|きせいせいぶつ}がすみつく{動物|どうぶつ}を「värd（{宿主|しゅくしゅ}）」と{言|い}います。'),
  tf('q5', 'inference', 'Det är lätt och billigt att ersätta naturens tjänster.', False,
     'Det är dyrt och svårt att ersätta dem.', '{自然|しぜん}のサービスを{代|か}わりのもので{補|おぎな}うのは、お{金|かね}がかかり、{難|むずか}しいことです。')])
conv = ('Ni pratar om vad naturen gör för människor.',
 ['Vilka ekosystemtjänster har du nytta av i din vardag?', 'Vad kan man göra i en trädgård eller på en balkong för att hjälpa bin och humlor?',
  'Hur ska man räkna värdet av naturen, tycker du? Går det att räkna i pengar?', 'Har du haft problem med skadedjur hemma eller i en odling?'])
fd(295, 'ekosystemtjanster', 'Ekosystemtjänster', '{生態系|せいたいけい}サービス',
   'Lär dig förklara vad naturen gör för människor, som pollinering och skydd mot skadedjur, och varför det är svårt att ersätta.',
   '{受粉|じゅふん}や{害虫|がいちゅう}を{減|へ}らすことなど、{自然|しぜん}が{人間|にんげん}のためにしていることと、それを{代|か}わりのもので{補|おぎな}うのが{難|むずか}しい{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])

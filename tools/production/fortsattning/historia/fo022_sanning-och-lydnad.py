import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.absurd.1', explanation={'sv': 'Något absurt är så orimligt att man inte kan ta det på allvar. I logiken kan man visa att ett påstående är fel genom att visa att det leder till en absurd slutsats. Ordet används också om teater och böcker som visar världen som meningslös.',
    'ja': '「absurd」なことは、まじめに{受|う}け{取|と}れないほど{不合理|ふごうり}です。{論理学|ろんりがく}では、ある{主張|しゅちょう}がばかげた{結論|けつろん}につながることを{示|しめ}して、その{主張|しゅちょう}が{間違|まちが}っていることを{証明|しょうめい}できます（{背理法|はいりほう}）。また、{世界|せかい}を{無意味|むいみ}なものとして{描|えが}く{演劇|えんげき}や{本|ほん}についても{使|つか}います。'})
fix('s.tankefel.1', defSv='Ett fel i hur man tänker, som leder till en fel slutsats.',
    explanation={'sv': 'Ett tankefel är ett misstag i hur man tänker, inte i fakta. Alla människor gör tankefel, till exempel när de generaliserar för snabbt eller bara lyssnar på det som stämmer med deras egen åsikt. Logik kan hjälpa oss att upptäcka sådana fel.',
    'ja': '「tankefel」は{事実|じじつ}の{間違|まちが}いではなく、{考|かんが}え{方|かた}の{間違|まちが}いです。{早|はや}まって{一般化|いっぱんか}したり、{自分|じぶん}の{意見|いけん}に{合|あ}うことだけを{聞|き}いたりするなど、{誰|だれ}でも{考|かんが}え{違|ちが}いをします。{論理|ろんり}はそうした{誤|あやま}りに{気|き}づく{助|たす}けになります。'})
fix('s.sanningshalt.1', examples=[{'sv': 'Det är svårt att veta sanningshalten i ryktet.', 'ja': 'そのうわさがどこまで{本当|ほんとう}なのかを{知|し}るのは{難|むずか}しいです。'},
    {'sv': 'Polisen kontrollerar sanningshalten i uppgifterna.', 'ja': '{警察|けいさつ}はその{情報|じょうほう}がどこまで{本当|ほんとう}かを{確|たし}かめています。'}],
    explanation={'sv': 'Sanningshalt används om uppgifter, rykten och påståenden. Man frågar sig hur stor sanningshalten är, alltså hur mycket som stämmer. Uttrycket är formellt och vanligt i nyheter: Polisen kontrollerar sanningshalten i uppgifterna.',
    'ja': '「sanningshalt」は、{情報|じょうほう}、うわさ、{主張|しゅちょう}について{使|つか}います。「どれだけ{本当|ほんとう}か」を{問|と}う{言葉|ことば}です。かたい{表現|ひょうげん}で、ニュースによく{出|で}てきます：「Polisen kontrollerar sanningshalten i uppgifterna（{警察|けいさつ}は{情報|じょうほう}の{真偽|しんぎ}を{確|たし}かめている）」。'})
fix('s.underordnad.1', examples=[{'sv': 'I företaget är hon underordnad sin chef.', 'ja': '{会社|かいしゃ}では、{彼女|かのじょ}は{上司|じょうし}の{下|した}の{立場|たちば}です。'},
    {'sv': 'Soldaterna var underordnade sina ledare.', 'ja': '{兵士|へいし}たちは{指揮官|しきかん}たちの{下|した}に{置|お}かれていました。'}],
    explanation={'sv': 'Man är underordnad någon, till exempel en chef. Den som bestämmer över en annan är i stället hennes eller hans chef. Ordet kan också betyda mindre viktig: en underordnad fråga. Som substantiv betyder en underordnad en person som har någon annan som chef.',
    'ja': '「vara underordnad någon（{誰|だれ}かの{下|した}にいる）」のように、たとえば{上司|じょうし}に{対|たい}して{使|つか}います。{他|ほか}の{人|ひと}について{決|き}める{側|がわ}の{人|ひと}は、その{人|ひと}の{上司|じょうし}です。「en underordnad fråga（{二次的|にじてき}な{問題|もんだい}）」のように、「あまり{重要|じゅうよう}でない」という{意味|いみ}にもなります。{名詞|めいし}として「en underordnad」と{言|い}うと「{部下|ぶか}」のことです。'})
fix('s.lydnad.1', examples=[{'sv': 'I kriget krävde man lydnad av alla soldater.', 'ja': '{戦争|せんそう}では、すべての{兵士|へいし}に{服従|ふくじゅう}が{求|もと}められました。'},
    {'sv': 'Hunden lärde sig lydnad på kursen.', 'ja': 'その{犬|いぬ}は{訓練|くんれん}で{服従|ふくじゅう}を{学|まな}びました。'}],
    explanation={'sv': 'Lydnad är substantivet till verbet lyda. Det betyder att man följer order eller regler. Lydnad kan vara bra, till exempel när alla följer trafikreglerna, men lydnad utan eget tänkande kan vara farlig. Efter andra världskriget har många filosofer frågat varför vanliga människor lydde order om att skada andra.',
    'ja': '「lydnad」は{動詞|どうし}「lyda（{従|したが}う）」の{名詞|めいし}で、{命令|めいれい}や{規則|きそく}に{従|したが}うことです。みんなが{交通|こうつう}ルールを{守|まも}るように、{服従|ふくじゅう}がよいこともありますが、{自分|じぶん}で{考|かんが}えずに{従|したが}うことは{危険|きけん}なこともあります。{第二次世界大戦|だいにじせかいたいせん}のあと、{多|おお}くの{哲学者|てつがくしゃ}が、なぜふつうの{人々|ひとびと}が{他人|たにん}を{傷|きず}つける{命令|めいれい}に{従|したが}ったのかを{問|と}いました。'})

reading = ('Att söka sanningen', [
 'Vad är sanning? Enkelt uttryckt är sanningen det som verkligen är så. Ett påstående är sanningsenligt om det stämmer med verkligheten, och en osanning är något som inte är sant. Men i vardagen är det ofta svårt att veta sanningshalten i det man hör, till exempel i ett rykte på nätet.',
 'För att komma nära sanningen försöker forskare vara objektiva. De bygger på fakta och inte på egna känslor eller åsikter. De letar också efter tankefel, alltså fel i hur man tänker. Ett vanligt tankefel är att tro att något är vanligt bara för att man ofta ser det.',
 'Logiken kan hjälpa till. Om ett påstående leder till en slutsats som är helt absurd, så måste påståendet vara fel. Ibland leder ett resonemang som verkar riktigt ändå till en motsägelse. Då talar man om en paradox. Meningen ”Jag ljuger nu” är ett känt exempel: om den är sann, så är den falsk.',
 'Sanningen och makten vill inte alltid samma sak. I en grupp där alla är underordnade en ledare kan det vara svårt att säga emot. På 1960-talet gjorde forskaren Milgram ett känt försök i USA. Många vanliga människor fortsatte att göra något som de trodde skadade en annan människa, bara för att en ledare sa att de skulle göra det.',
 'Försöket visar att lydnad kan vara farlig. Att följa regler är ofta bra, men den som vill veta sanningen måste ibland våga tänka själv och fråga varför.',
 ], [
 ch('q1', 'detail', 'Vad är en osanning enligt texten?', ['Något som inte är sant', 'Ett rykte på nätet', 'Ett fel i hur man tänker', 'Ett känt försök'],
    'Ett påstående är sanningsenligt om det stämmer med verkligheten, och en osanning är något som inte är sant.',
    '「osanning」は{本当|ほんとう}ではないことです。'),
 ch('q2', 'usage', 'Ett resonemang verkar riktigt men leder ändå till en motsägelse. Vad kallas det?', ['En paradox', 'Ett tankefel', 'En sanningshalt', 'En lydnad'],
    'Ibland leder ett resonemang som verkar riktigt ändå till en motsägelse. Då talar man om en paradox.',
    '{正|ただ}しく{見|み}えるのに{矛盾|むじゅん}につながる{推論|すいろん}を「paradox（パラドックス）」と{言|い}います。'),
 tf('q3', 'detail', 'Forskare försöker bygga på sina egna känslor och åsikter.', False,
    'De bygger på fakta och inte på egna känslor eller åsikter.',
    '{研究者|けんきゅうしゃ}は{感情|かんじょう}や{意見|いけん}ではなく、{事実|じじつ}にもとづこうとします。'),
 tf('q4', 'inference', 'Milgrams försök visade att många gör som en ledare säger, även när de tror att det skadar någon.', True,
    'Många vanliga människor fortsatte att göra något som de trodde skadade en annan människa, bara för att en ledare sa att de skulle göra det.',
    '{多|おお}くの{人|ひと}が、{他|ほか}の{人|ひと}を{傷|きず}つけていると{思|おも}いながら、{指示|しじ}に{従|したが}い{続|つづ}けました。'),
 ch('q5', 'inference', 'Vad vet man om ett påstående som leder till en helt absurd slutsats?', ['Att det måste vara fel', 'Att det är en paradox', 'Att det är objektivt', 'Att det är sanningsenligt'],
    'Om ett påstående leder till en slutsats som är helt absurd, så måste påståendet vara fel.',
    'ばかげた{結論|けつろん}につながる{主張|しゅちょう}は、{間違|まちが}っているはずです。'),
 ])
conv = ('Ni pratar om sanning, rykten och om att säga emot.',
 ['Hur kontrollerar du sanningshalten i en nyhet du läser på nätet?', 'Kan en människa någonsin vara helt objektiv?',
  'Har du varit i en situation där det var svårt att säga emot en chef eller lärare?', 'Är lydnad viktigare i Japan än i Sverige, tror du?'])
fo(22, 'sanning-och-lydnad', 'Sanning och lydnad', '{真実|しんじつ}と{服従|ふくじゅう}',
   'Lär dig tala om vad som gör ett påstående sant, hur man upptäcker fel i ett resonemang och varför det ibland krävs mod att säga emot.',
   'ある{主張|しゅちょう}が{何|なに}によって{本当|ほんとう}になるのか、{推論|すいろん}の{誤|あやま}りをどう{見|み}つけるか、そしてなぜ{反対|はんたい}の{意見|いけん}を{言|い}うのに{勇気|ゆうき}がいることがあるのかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['filosofi', 'kunskap', 'sanning'])

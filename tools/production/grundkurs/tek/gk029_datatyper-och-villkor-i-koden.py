import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# "program" är ännu inte känt på vägen: "koden" i stället.
fix('s.datatyp.1', defSv='Vilken sorts värde något i koden är, till exempel ett tal eller en text.',
    defJa='コードの{中|なか}の{値|あたい}がどんな{種類|しゅるい}か。たとえば{数|かず}かテキストか。',
    explanation={'sv': 'Datatypen säger vad datorn kan göra med ett värde. Två heltal kan man räkna med, men två texter kan man bara sätta ihop. Därför blir det fel om koden försöker räkna med en text. I en första kurs om kod lär man sig oftast fyra datatyper: heltal, tal med siffror efter kommat, text och sant eller falskt.',
                 'ja': 'データ{型|がた}は、コンピューターがその{値|あたい}で{何|なに}ができるかを{決|き}めます。{二|ふた}つの{整数|せいすう}は{計算|けいさん}できますが、{二|ふた}つのテキストはつなげることしかできません。そのため、コードがテキストで{計算|けいさん}しようとするとエラーになります。コードについての{最初|さいしょ}の{講座|こうざ}では、たいてい{整数|せいすう}、{小数|しょうすう}、テキスト、{真|しん}か{偽|ぎ}の{四|よっ}つのデータ{型|がた}を{学|まな}びます。'})
fix('s.decimaltal.1', usageNote={'sv': 'I Sverige skriver man komma i decimaltal: 3,5. I de flesta programmeringsspråk skriver man en liten prick: 3.5.',
                                 'ja': 'スウェーデンでは{小数|しょうすう}にコンマを{使|つか}います（3,5）。ほとんどのプログラミング{言語|げんご}では{点|てん}を{使|つか}います（3.5）。'})
fix('s.sträng-noun.2', defSv='En rad av tecken, till exempel ett ord eller en mening, som datorn använder som text.',
    defJa='{単語|たんご}や{文|ぶん}のように、コンピューターがテキストとして{使|つか}う{文字|もじ}の{並|なら}び。',
    examples=[{'sv': 'Namnet Kenji är en sträng.', 'ja': '「Kenji」という{名前|なまえ}は{文字列|もじれつ}です。'},
              {'sv': 'Koden sätter ihop två strängar till en mening.', 'ja': 'そのコードは{二|ふた}つの{文字列|もじれつ}をつなげて、{一|ひと}つの{文|ぶん}にします。'}],
    explanation={'sv': 'När man programmerar kallar man text för en sträng, eftersom texten är en rad av tecken. En sträng kan innehålla bokstäver, siffror och mellanslag. Siffror i en sträng är bara tecken, så 5 som text och 5 som tal är inte samma sak för datorn.',
                 'ja': 'プログラミングでは、テキストを「sträng（{文字列|もじれつ}）」と{呼|よ}びます。{文字|もじ}が{一列|いちれつ}に{並|なら}んでいるからです。{文字列|もじれつ}には{文字|もじ}、{数字|すうじ}、スペースを{含|ふく}むことができます。{文字列|もじれつ}の{中|なか}の{数字|すうじ}はただの{文字|もじ}なので、テキストの5と{数|かず}の5は、コンピューターにとって{同|おな}じではありません。'})
fix('s.sträng-noun.1', defSv='En lång och tunn del av metall eller annat material i till exempel ett piano, som ger ljud när den svänger.',
    defJa='ピアノなどにある、{金属|きんぞく}などでできた{細長|ほそなが}い{部分|ぶぶん}。{振動|しんどう}すると{音|おと}が{出|で}る。')
fix('s.tecken.3', defSv='En bokstav, en siffra, ett mellanslag eller något annat litet tecken som @ i en text.',
    defJa='テキストの{中|なか}の{一|ひと}つの{文字|もじ}、{数字|すうじ}、スペース、または「@」のようなほかの{小|ちい}さな{記号|きごう}。')
fix('s.lagra.1', explanation={
    'sv': 'Lagra betyder ungefär spara, men används mest om stora mängder eller om lång tid. Man lagrar uppgifter i en dator, varor i ett lager eller mat i ett förråd. Enligt lagen i EU får man inte lagra uppgifter om personer längre än man behöver dem.',
    'ja': '「lagra」は「spara（{保存|ほぞん}する）」とほぼ{同|おな}じ{意味|いみ}ですが、おもに{大量|たいりょう}のものや{長|なが}い{期間|きかん}について{使|つか}います。コンピューターに{情報|じょうほう}を、{倉庫|そうこ}に{商品|しょうひん}を、{貯蔵庫|ちょぞうこ}に{食|た}べ{物|もの}を「lagra」します。EUの{法律|ほうりつ}では、{必要|ひつよう}な{期間|きかん}より{長|なが}く{個人|こじん}についての{情報|じょうほう}を{保存|ほぞん}してはいけません。'})
fix('s.villkorssats.1', defSv='En del av koden där datorn kontrollerar ett villkor och gör olika saker beroende på svaret.',
    defJa='コンピューターが{条件|じょうけん}を{確|たし}かめて、その{答|こた}えによって{違|ちが}うことをする、コードの{部分|ぶぶん}。',
    explanation={'sv': 'En villkorssats är som en fråga i koden: om något är sant, gör det här, annars gör det där. Med villkorssatser kan en app visa olika saker för olika användare. Ett villkor är bara själva frågan, medan villkorssatsen är hela delen av koden, med frågan och de olika svaren.',
                 'ja': '{条件文|じょうけんぶん}は、コードの{中|なか}の{質問|しつもん}のようなものです。「もし{何|なに}かが{真|しん}なら、これをする。そうでなければ、あれをする」。{条件文|じょうけんぶん}を{使|つか}うと、アプリはユーザーによって{違|ちが}うものを{表示|ひょうじ}できます。「villkor（{条件|じょうけん}）」は{質問|しつもん}そのものだけですが、「villkorssats（{条件文|じょうけんぶん}）」は{質問|しつもん}と{複数|ふくすう}の{答|こた}えを{含|ふく}むコードの{部分|ぶぶん}{全体|ぜんたい}です。'})
fix('s.uppfylla.1',
    examples=[{'sv': 'Landet uppfyllde inte sina löften.', 'ja': 'その{国|くに}は{約束|やくそく}を{果|は}たしませんでした。'},
              {'sv': 'Alla krav måste vara uppfyllda innan landet kan bli medlem.', 'ja': 'その{国|くに}が{加盟|かめい}するには、すべての{条件|じょうけん}が{満|み}たされていなければなりません。'}],
    explanation={'sv': 'Man kan uppfylla ett löfte, ett krav eller en dröm. Att uppfylla ett krav betyder att man är eller gör så som kravet säger, till exempel när man söker ett jobb eller medborgarskap. Motsatsen till att uppfylla ett avtal är att bryta mot det.',
                 'ja': '「uppfylla」は、{約束|やくそく}、{条件|じょうけん}、{夢|ゆめ}などに{使|つか}います。「uppfylla ett krav（{条件|じょうけん}を{満|み}たす）」は、{仕事|しごと}や{市民権|しみんけん}を{申請|しんせい}するときなどに、{求|もと}められているとおりであることを{意味|いみ}します。{協定|きょうてい}を「{果|は}たす」の{反対|はんたい}は「bryta mot（{違反|いはん}する）」です。'},
    frame={'subject': 'Landet', 'complement': 'sina löften'})
fix('s.annars.1',
    examples=[{'sv': 'Ta med en jacka, annars fryser du.', 'ja': '{上着|うわぎ}を{持|も}っていきなさい。そうしないと{寒|さむ}いですよ。'},
              {'sv': 'Om lösenordet stämmer, öppnas appen. Annars kommer ett felmeddelande.', 'ja': 'パスワードが{合|あ}っていれば、アプリが{開|ひら}きます。そうでなければ、エラーメッセージが{出|で}ます。'}],
    explanation={'sv': 'Annars visar vad som händer om det första inte gäller. I koden betyder annars den del som körs när villkoret är falskt.',
                 'ja': '「annars」は、{最初|さいしょ}のことが{当|あ}てはまらないときに{何|なに}が{起|お}こるかを{表|あらわ}します。コードでは、{条件|じょうけん}が{偽|ぎ}のときに{実行|じっこう}される{部分|ぶぶん}を{指|さ}します。'})
fix('s.ramverk.2', explanation={
    'sv': 'Ett ramverk ger färdiga delar och regler för hur koden ska ordnas. Man behöver inte skriva allt själv, men man måste följa ramverkets sätt att arbeta. Många företag väljer ett ramverk som alla i gruppen kan.',
    'ja': 'フレームワークは、{出来上|できあ}がった{部品|ぶひん}と、コードをどう{整理|せいり}するかの{決|き}まりを{与|あた}えてくれます。すべてを{自分|じぶん}で{書|か}かずにすみますが、フレームワークのやり{方|かた}に{従|したが}わなければなりません。チームの{全員|ぜんいん}が{使|つか}えるフレームワークを{選|えら}ぶ{会社|かいしゃ}がたくさんあります。'})
fix('s.ramverk.1', defSv='Regler och ramar som bestämmer hur något ska göras.', defJa='{物事|ものごと}をどのように{進|すす}めるかを{決|き}める{規則|きそく}や{枠|わく}。')
fix('s.ramverk.3', defSv='Ramar eller stora bitar av trä eller metall som tillsammans bär upp något.',
    defJa='{何|なに}かを{支|ささ}える、{木|き}や{金属|きんぞく}の{枠|わく}や{大|おお}きな{部材|ぶざい}でできた{骨組|ほねぐ}み。',
    examples=[{'sv': 'Husets ramverk är gjort av trä.', 'ja': 'その{家|いえ}の{骨組|ほねぐ}みは{木|き}でできています。'}])

reading = ('Vad datorn vet om ett värde', [
 'I koden har varje värde en datatyp. Datatypen säger vilken sorts värde det är och vad datorn kan göra med det. Talet 42 är ett heltal. Talet 3,5 är ett decimaltal, eftersom det har siffror efter kommat. I de flesta programmeringsspråk skriver man 3.5 med en prick i stället för ett komma.',
 'Text kallas en sträng. En sträng är en rad av tecken: bokstäver, siffror, mellanslag och andra tecken. Namnet Kenji är en sträng med fem tecken. Även siffror kan vara en sträng, och då kan datorn inte räkna med dem.',
 'En variabel kan ändras, men ibland behöver man ett värde som aldrig ändras. Det kallas en konstant. Antalet dagar i en vecka är ett bra exempel: det är alltid sju. Datorn lagrar både variabler och konstanter i sitt minne medan koden körs.',
 'Koden måste ofta välja vad den ska göra. Då använder man en villkorssats. Den kontrollerar ett villkor, till exempel om en person är minst 18 år. Om villkoret är uppfyllt gör datorn en sak. Annars gör den något annat.',
 'Få programmerare skriver all kod själva. Ofta bygger de en app eller en webbplats på ett ramverk. Ett ramverk är färdig kod som ger delar och regler, så att man inte behöver börja från början. Man sparar tid, men man måste följa ramverkets sätt att arbeta.'],
 [ch('q1', 'detail', 'Hur skriver man 3,5 i de flesta programmeringsspråk?', ['Med en prick', 'Med ett komma', 'Som en sträng', 'Som ett heltal'],
     'I de flesta programmeringsspråk skriver man 3.5 med en prick i stället för ett komma.', 'ほとんどのプログラミング{言語|げんご}では、コンマの{代|か}わりに{点|てん}を{使|つか}って3.5と{書|か}きます。'),
  tf('q2', 'detail', 'Namnet Kenji är en sträng med fem tecken.', True,
     'Namnet Kenji är en sträng med fem tecken.', '「Kenji」という{名前|なまえ}は5{文字|もじ}の{文字列|もじれつ}です。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Antalet dagar i en vecka ändras aldrig. Det är en …”', ['konstant', 'variabel', 'sträng', 'villkorssats'],
     'Det kallas en konstant.', '{変|か}わらない{値|あたい}は「konstant（{定数|ていすう}）」と{呼|よ}ばれます。'),
  tf('q4', 'inference', 'Om en person är 16 år och villkoret är ”minst 18 år”, gör datorn det som står efter annars.', True,
     'Annars gör den något annat.', '16{歳|さい}では「18{歳|さい}{以上|いじょう}」という{条件|じょうけん}が{満|み}たされないので、コンピューターは「annars（そうでなければ）」の{部分|ぶぶん}を{実行|じっこう}します。'),
  ch('q5', 'inference', 'Varför bygger många programmerare på ett ramverk?', ['De sparar tid', 'De behöver inte följa några regler', 'Koden blir alltid kortare än tio rader', 'Datorn behöver inget minne'],
     'Man sparar tid, men man måste följa ramverkets sätt att arbeta.', 'フレームワークを{使|つか}えば{時間|じかん}を{節約|せつやく}できますが、そのやり{方|かた}に{従|したが}う{必要|ひつよう}があります。')])
conv = ('Ni pratar om hur en dator fattar beslut och om skillnaden mellan text och tal i koden.',
 ['Tänk på en app du använder. Vilka villkor tror du att den kontrollerar?', 'Varför tror du att datorn behöver veta datatypen för ett värde?',
  'Ge exempel på något i livet som är en konstant och något som är en variabel.', 'Vilka fördelar och nackdelar har det att bygga på ett ramverk?'])
gk(29, 'datatyper-och-villkor-i-koden', 'Datatyper och villkor i koden', 'コードのデータ{型|がた}と{条件|じょうけん}',
   'Lär dig förklara vilka sorters värden datorn arbetar med, hur koden väljer mellan två vägar och varför programmerare bygger på färdig kod.',
   'コンピューターが{扱|あつか}う{値|あたい}の{種類|しゅるい}、コードが{二|ふた}つの{道|みち}からどう{選|えら}ぶか、そしてプログラマーがなぜ{出来上|できあ}がったコードの{上|うえ}に{作|つく}るのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['programmering', 'teknik', 'datorer'])

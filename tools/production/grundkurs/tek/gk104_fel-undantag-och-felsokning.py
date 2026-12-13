import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.ogiltig.1', examples=[{'sv': 'Den gamla biljetten är ogiltig.', 'ja': '{古|ふる}い{切符|きっぷ}はもう{使|つか}えません。'}],
    explanation={'sv': 'Ett ogiltigt kort eller en gammal biljett kan man inte använda längre. Motsatsen är giltig.',
                 'ja': '「ogiltig」なカードや{古|ふる}い{切符|きっぷ}は、もう{使|つか}えません。{反対|はんたい}は「giltig（{有効|ゆうこう}な）」です。'})
# s.ogiltig.2 hör till en modul utanför Grundkursen men visas på ordkortet för s.ogiltig.1.
fix('s.ogiltig.2', defSv='Om en röst: som inte räknas, till exempel för att det ligger två olika partier i kuvertet.',
    defJa='{票|ひょう}が{数|かぞ}えられない。たとえば{封筒|ふうとう}に{別|べつ}の{党|とう}の{用紙|ようし}が{二枚|にまい}{入|はい}っている{場合|ばあい}。')
# "program", "fil", "server" och "starta" är ännu inte kända på vägen.
fix('s.krascha.1', defSv='Plötsligt sluta fungera helt, om en dator, en mobil eller en app.',
    defJa='パソコンやスマホ、アプリが{突然|とつぜん}まったく{動|うご}かなくなる。')
fix('s.hänga-sig.1', usageNote={'sv': 'Man säger också att datorn fryser. Om den kraschar slutar den fungera helt.',
                                'ja': '「datorn fryser（パソコンが{固|かた}まる）」とも{言|い}います。「krascha」すると、パソコンは{完全|かんぜん}に{動|うご}かなくなります。'})
fix('s.loggfil.1', defSv='En text i datorn där en app skriver ner vad som händer och när, till exempel alla fel.',
    defJa='アプリが、エラーなど{何|なに}がいつ{起|お}こったかを{書|か}き{残|のこ}す、コンピューターの{中|なか}の{記録|きろく}。',
    explanation={'sv': 'En loggfil är som en dagbok för en app. Appen skriver en rad för varje viktig sak som händer, med datum och tid. När något har gått fel kan man läsa loggfilen och se vad som hände precis innan.',
                 'ja': 'ログファイルは、アプリの{日記|にっき}のようなものです。アプリは{大切|たいせつ}なことが{起|お}こるたびに、{日付|ひづけ}と{時刻|じこく}をつけて{一行|いちぎょう}{書|か}きます。{何|なに}かがうまくいかなかったとき、ログファイルを{読|よ}めば、その{直前|ちょくぜん}に{何|なに}が{起|お}こったかがわかります。'})
fix('s.undantag.2',
    examples=[{'sv': 'Koden tar hand om undantaget, så att appen inte stängs.', 'ja': 'コードが{例外|れいがい}を{処理|しょり}するので、アプリは{閉|と}じません。'},
              {'sv': 'Ett undantag uppstod när internet försvann.', 'ja': 'インターネットが{切|き}れたため、{例外|れいがい}が{発生|はっせい}しました。'}],
    explanation={'sv': 'Ett undantag är ett problem som uppstår medan koden körs, till exempel när någon skriver en bokstav där det ska stå en siffra, eller när internet försvinner. Om ingen del av koden tar hand om undantaget, kraschar appen. Därför skriver programmerare kod som fångar undantag och visar ett tydligt meddelande i stället. En bugg är ett fel i själva koden, medan ett undantag kan uppstå även när koden är rätt skriven.',
                 'ja': '「undantag（{例外|れいがい}）」は、コードが{動|うご}いている{間|あいだ}に{起|お}こる{問題|もんだい}です。たとえば、{数字|すうじ}を{入|い}れるべきところに{文字|もじ}が{入力|にゅうりょく}されたときや、インターネットが{切|き}れたときです。コードのどの{部分|ぶぶん}も{例外|れいがい}を{処理|しょり}しなければ、アプリはクラッシュします。そのためプログラマーは、{例外|れいがい}をとらえて、{代|か}わりにわかりやすいメッセージを{表示|ひょうじ}するコードを{書|か}きます。「bugg（バグ）」はコードそのものの{誤|あやま}りですが、{例外|れいがい}はコードが{正|ただ}しく{書|か}かれていても{起|お}こることがあります。'})
fix('s.undantag.1', examples=[{'sv': 'Jag dricker aldrig kaffe på kvällen, men i dag gör jag ett undantag.', 'ja': '{私|わたし}は{夜|よる}にコーヒーを{飲|の}みませんが、{今日|きょう}は{例外|れいがい}です。'},
                              {'sv': 'Alla kom, med undantag av Sara.', 'ja': 'サラ{以外|いがい}はみんな{来|き}ました。'}])
fix('s.syntaxfel.1',
    examples=[{'sv': 'Koden fungerar inte på grund av ett syntaxfel.', 'ja': '{構文|こうぶん}エラーのせいで、コードが{動|うご}きません。'},
              {'sv': 'Det saknas en parentes, och därför får du ett syntaxfel.', 'ja': 'かっこが{一|ひと}つ{足|た}りないので、{構文|こうぶん}エラーになります。'}],
    explanation={'sv': 'Ett syntaxfel betyder att koden inte följer programmeringsspråkets regler, ungefär som ett grammatikfel i en mening. Det kan vara ett tecken som saknas eller ett stavfel i ett ord som språket använder. Datorn hittar oftast syntaxfel direkt. Ett logiskt fel är svårare: koden följer reglerna, men den gör ändå fel sak.',
                 'ja': '「syntaxfel（{構文|こうぶん}エラー）」は、コードがプログラミング{言語|げんご}の{規則|きそく}に{従|したが}っていないことです。{文|ぶん}の{文法|ぶんぽう}の{間違|まちが}いに{似|に}ています。{記号|きごう}が{一|ひと}つ{足|た}りなかったり、その{言語|げんご}の{単語|たんご}のつづりを{間違|まちが}えたりするのが{原因|げんいん}です。コンピューターはたいてい、{構文|こうぶん}エラーをすぐに{見|み}つけます。「logiskt fel（{論理|ろんり}エラー）」のほうが{難|むずか}しく、コードは{規則|きそく}どおりなのに、{間違|まちが}ったことをします。'})
fix('s.logiskt-fel.1', defSv='Ett fel i hur koden tänker: koden fungerar, men resultatet blir fel.',
    defJa='コードの{考|かんが}え{方|かた}の{誤|あやま}り。コードは{動|うご}くが、{結果|けっか}が{間違|まちが}っている。',
    explanation={'sv': 'Vid ett logiskt fel går koden att köra och verkar fungera, men den gör inte det som programmeraren ville. Den kan till exempel räkna ut 2 + 2 och få 5. Därför är logiska fel ofta svårare att hitta än syntaxfel, som datorn själv säger till om.',
                 'ja': '{論理|ろんり}エラーがあると、コードは{実行|じっこう}できて{動|うご}いているように{見|み}えますが、プログラマーが{望|のぞ}んだことをしません。たとえば、2 + 2を{計算|けいさん}して5になることがあります。そのため{論理|ろんり}エラーは、コンピューター{自身|じしん}が{知|し}らせてくれる「syntaxfel（{構文|こうぶん}エラー）」よりも{見|み}つけにくいことが{多|おお}いのです。'})
fix('s.webbhotell.1', defSv='Ett företag som man betalar för att ens webbplats ska ligga på deras datorer.',
    defJa='{自分|じぶん}のウェブサイトを{置|お}いてもらうために、お{金|かね}を{払|はら}ってそのコンピューターを{借|か}りる{会社|かいしゃ}。',
    explanation={'sv': 'Den som öppnar en webbplats för sitt företag behöver ingen egen dator för den hemma, utan betalar ett webbhotell varje månad. Precis som man hyr ett rum på ett hotell hyr man plats för sin webbplats. Man säger att webbplatsen ligger hos ett webbhotell, och man kan byta webbhotell om man vill. Webbhotellet äger datorerna och ser till att de fungerar hela tiden, dag och natt.',
                 'ja': '{会社|かいしゃ}のウェブサイトを{始|はじ}める{人|ひと}は、そのためのコンピューターを{自分|じぶん}で{持|も}つ{必要|ひつよう}はなく、{毎月|まいつき}レンタルサーバーの{会社|かいしゃ}にお{金|かね}を{払|はら}います。ホテルの{部屋|へや}を{借|か}りるように、ウェブサイトのための{場所|ばしょ}を{借|か}りるのです。「webbplatsen ligger hos ett webbhotell（サイトはレンタルサーバーに{置|お}かれている）」と{言|い}い、{会社|かいしゃ}を{変|か}えることもできます。その{会社|かいしゃ}がコンピューターを{所有|しょゆう}し、{昼|ひる}も{夜|よる}もずっと{動|うご}くように{管理|かんり}します。'})

reading = ('När koden inte gör som man tänkt', [
 'Det finns flera sorters fel i kod. Ett syntaxfel betyder att koden inte följer språkets regler, till exempel att en parentes saknas. Datorn hittar oftast syntaxfel direkt och säger till.',
 'Ett logiskt fel är svårare. Koden följer reglerna och går att köra, men resultatet blir fel. En app kan till exempel räkna ut fel pris. Datorn säger inget, eftersom den bara gör det som står i koden.',
 'Ibland händer något oväntat medan koden körs. Någon skriver till exempel ett ogiltigt kortnummer, med bokstäver i stället för siffror. Ett sådant problem kallas ett undantag. Om koden inte tar hand om det kan appen krascha och plötsligt sluta fungera helt. Den kan också hänga sig, så att ingenting händer när man trycker på skärmen.',
 'För att hitta felet måste man felsöka. Ett bra ställe att börja är loggfilen. Där skriver appen ner vad som händer och när. Om man läser raderna precis innan felet, ser man ofta vad som gick snett.',
 'Fel kan också ligga utanför koden. Många webbplatser ligger hos ett webbhotell, ett företag som har webbplatsen på sina datorer. Om webbhotellet har problem slutar webbplatsen fungera, även om koden är rätt.'],
 [ch('q1', 'detail', 'Vad är ett exempel på ett syntaxfel?', ['En parentes som saknas', 'Ett fel pris', 'Ett ogiltigt kortnummer', 'Ett problem hos webbhotellet'],
     'Ett syntaxfel betyder att koden inte följer språkets regler, till exempel att en parentes saknas.', 'かっこが{足|た}りないなど、コードが{言語|げんご}の{規則|きそく}に{従|したが}っていないのが{構文|こうぶん}エラーです。'),
  tf('q2', 'detail', 'Vid ett logiskt fel säger datorn alltid till.', False,
     'Datorn säger inget, eftersom den bara gör det som står i koden.', 'コンピューターはコードに{書|か}かれたとおりに{動|うご}くだけなので、{論理|ろんり}エラーについては{何|なに}も{言|い}いません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Ingenting händer när jag trycker på skärmen. Mobilen har …”', ['hängt sig', 'felsökt', 'sorterat', 'returnerat'],
     'Den kan också hänga sig, så att ingenting händer när man trycker på skärmen.', '{画面|がめん}を{押|お}しても{何|なに}も{起|お}こらないときは、「hänga sig（フリーズする）」と{言|い}います。'),
  tf('q4', 'inference', 'En webbplats kan sluta fungera även om koden inte har något fel.', True,
     'Om webbhotellet har problem slutar webbplatsen fungera, även om koden är rätt.', 'レンタルサーバーの{会社|かいしゃ}に{問題|もんだい}があれば、コードが{正|ただ}しくてもサイトは{動|うご}かなくなります。'),
  ch('q5', 'inference', 'Varför är loggfilen ett bra ställe att börja felsöka?', ['Där står vad som hände och när', 'Där finns inga fel', 'Den rättar felet själv', 'Den visar priset'],
     'Där skriver appen ner vad som händer och när.', 'ログファイルには、{何|なに}がいつ{起|お}こったかが{書|か}かれているからです。')])
conv = ('Ni pratar om när datorer och appar slutar fungera och om hur man hittar felet.',
 ['När kraschade en dator eller app för dig senast? Vad gjorde du?', 'Hur brukar du felsöka när något inte fungerar, med teknik eller i vardagen?',
  'Varför tror du att logiska fel är svårare att hitta än syntaxfel?', 'Vad skulle du vilja att ett bra felmeddelande säger?'])
gk(104, 'fel-undantag-och-felsokning', 'Fel, undantag och felsökning', 'エラー、{例外|れいがい}、トラブルシューティング',
   'Lär dig skilja mellan olika sorters fel i kod, förklara vad som händer när en app slutar fungera och beskriva hur man letar efter felet.',
   'コードのいろいろな{種類|しゅるい}のエラーを{区別|くべつ}し、アプリが{動|うご}かなくなったときに{何|なに}が{起|お}こるかを{説明|せつめい}して、エラーの{探|さが}し{方|かた}を{話|はな}せるようになります。',
   'B2', reading, conv, tags=['programmering', 'teknik', 'datorer'])

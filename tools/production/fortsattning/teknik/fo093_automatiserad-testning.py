import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.konflikt.2', explanation={
    'sv': 'En konflikt i versionshantering uppstår när två personer har ändrat samma rad på olika sätt. Systemet kan inte veta vilken ändring som är rätt, så en människa måste titta och bestämma. Det kallas att lösa konflikten. Ordet betyder annars att människor är oense och bråkar, men här handlar det bara om kod.',
    'ja': 'バージョン{管理|かんり}での「konflikt（コンフリクト）」は、{二人|ふたり}が{同|おな}じ{行|ぎょう}を{別々|べつべつ}に{変更|へんこう}したときに{起|お}こります。システムにはどちらの{変更|へんこう}が{正|ただ}しいかわからないので、{人|ひと}が{見|み}て{決|き}めなければなりません。これを「lösa konflikten（コンフリクトを{解決|かいけつ}する）」と{言|い}います。ふだんは{人|ひと}どうしの{対立|たいりつ}やもめごとという{意味|いみ}ですが、ここではコードだけの{話|はなし}です。'})
fix('s.återställa.2', defSv='Göra så att en fil, en app eller en inställning blir som den var tidigare.',
    defJa='ファイルやアプリや{設定|せってい}を、{前|まえ}の{状態|じょうたい}に{戻|もど}す。')
fix('s.automatiserad.1', explanation={
    'sv': 'Något som är automatiserat har man gjort så att det sker av sig självt, med hjälp av datorer eller maskiner. Det kan gälla en fabrik, en kassa i butiken eller testerna av en app. Skillnaden mot manuell är vem som gör jobbet: maskinen eller människan.',
    'ja': '「automatiserad」は、コンピューターや{機械|きかい}を{使|つか}って、ひとりでに{行|おこな}われるようにしたものを{表|あらわ}します。{工場|こうじょう}、{店|みせ}のレジ、アプリのテストなどに{使|つか}います。「manuell（{手作業|てさぎょう}の）」との{違|ちが}いは、{機械|きかい}と{人|ひと}のどちらが{作業|さぎょう}をするかです。'})
fix('s.testfall.1', defSv='Ett bestämt exempel som man testar koden med: vad man ger koden och vilket svar man väntar sig.',
    defJa='コードをテストするための{決|き}まった{例|れい}：コードに{何|なに}を{与|あた}え、どんな{答|こた}えを{期待|きたい}するか。',
    explanation={'sv': 'Ett testfall är ett konkret exempel: om man ger koden det här, ska den svara så här. Bra testfall tar med de vanliga fallen men också de konstiga, till exempel ett tomt fält eller ett mycket stort tal. Ett test kan innehålla många testfall.',
                 'ja': '「testfall（テストケース）」は、「これを{与|あた}えたら、こう{答|こた}えるはず」という{具体的|ぐたいてき}な{例|れい}です。よいテストケースは、ふつうの{場合|ばあい}だけでなく、{空|から}の{入力欄|にゅうりょくらん}やとても{大|おお}きな{数|かず}のような、{変|か}わった{場合|ばあい}も{含|ふく}みます。{一|ひと}つのテストに、たくさんのテストケースが{入|はい}ることがあります。'})
fix('s.förväntad.1', explanation={
    'sv': 'Förväntad beskriver det man tror eller räknar med ska hända. När man testar en app jämför man det förväntade resultatet med det svar man får: om de är lika går testet igenom. I nyheterna hör man också om förväntad livslängd. Uttrycket som förväntat betyder att det blev som man trodde.',
    'ja': '「förväntad」は、{起|お}こるはずだと{考|かんが}えていることや{予想|よそう}していることを{表|あらわ}します。アプリのテストでは、{期待|きたい}される{結果|けっか}と{実際|じっさい}の{結果|けっか}を{比|くら}べ、{同|おな}じならテストは{合格|ごうかく}です。ニュースでは「förväntad livslängd（{平均余命|へいきんよみょう}）」という{言葉|ことば}も{聞|き}きます。「som förväntat」は「{予想|よそう}どおり」という{意味|いみ}です。'})
fix('s.fallera.1', explanation={
    'sv': 'Att fallera betyder att något inte fungerar eller inte lyckas. Om ett test fallerar har koden gett ett annat svar än det förväntade. Ordet används också om planer och system: Betalningen fallerade. Det liknar misslyckas, men misslyckas används oftare om människor och fallera oftare om saker och system.',
    'ja': '「fallera」は、{何|なに}かがうまく{働|はたら}かない、{成功|せいこう}しないという{意味|いみ}です。テストが「fallera」したら、コードが{期待|きたい}と{違|ちが}う{答|こた}えを{出|だ}したということです。{計画|けいかく}やシステムにも「Betalningen fallerade（{支払|しはら}いが{失敗|しっぱい}した）」のように{使|つか}います。「misslyckas」に{似|に}ていますが、misslyckasは{人|ひと}について、falleraは{物|もの}やシステムについて{使|つか}うことが{多|おお}いです。'})

reading = ('Tester som körs av sig själva', [
 'Innan en ny version av en app släpps måste man testa att allt fungerar. Förr gjorde människor det för hand: de klickade igenom alla sidor och letade efter fel. Det tog lång tid, och ändå missade de saker. I dag är testerna oftast automatiserade, alltså gjorda så att datorn kör dem själv.',
 'Det vanligaste är enhetstest. Ett enhetstest kontrollerar en enda liten del av koden, till exempel en funktion som räknar ut priset på en bussbiljett. Testet består av flera testfall. Varje testfall säger vad man ger funktionen och vilket svar man väntar sig, till exempel att en vuxen ska betala mer än ett barn. Om svaret inte blir det förväntade, fallerar testet.',
 'Testerna körs ofta på servrar i molnet, varje gång någon laddar upp ny kod. Om något test fallerar får gruppen ett meddelande, och den nya koden blir inte godkänd. Ibland är felet så stort att man måste återställa koden till den senaste versionen som fungerade.',
 'Tester hjälper också när två personer har ändrat samma rad i koden. Då uppstår en konflikt i versionshanteringen, och en människa måste bestämma vilken ändring som ska vara kvar. När konflikten är löst kör man testerna igen för att se att inget har gått sönder.',
 'Man mäter ofta testtäckningen, alltså hur stor del av koden som körs när testerna körs. En hög siffra är bra, men den betyder inte att appen är felfri. Ett test kan köra koden utan att kontrollera svaret. Därför behöver man fortfarande testa för hand ibland, på samma sätt som en användare.'],
 [ch('q1', 'detail', 'Vad kontrollerar ett enhetstest?', ['En enda liten del av koden', 'Hela appen på en gång', 'Hur många som använder appen', 'Vem som har skrivit koden'],
     'Ett enhetstest kontrollerar en enda liten del av koden, till exempel en funktion som räknar ut priset på en bussbiljett.', '{単体|たんたい}テストは、コードの{小|ちい}さな{一部分|いちぶぶん}だけを{確認|かくにん}します。'),
  tf('q2', 'detail', 'Om svaret blir det förväntade, fallerar testet.', False,
     'Om svaret inte blir det förväntade, fallerar testet.', '{答|こた}えが{期待|きたい}どおりでないときに、テストは{失敗|しっぱい}します。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Den nya koden förstörde appen, så vi måste ___ den till förra veckans version.”', ['återställa', 'fallera', 'ladda upp', 'lansera'],
     'Ibland är felet så stort att man måste återställa koden till den senaste versionen som fungerade.', '{前|まえ}の{状態|じょうたい}に{戻|もど}すことを「återställa」と{言|い}います。'),
  tf('q4', 'inference', 'Hög testtäckning betyder inte att appen saknar fel.', True,
     'En hög siffra är bra, men den betyder inte att appen är felfri.', 'カバレッジが{高|たか}くても、アプリにバグがないとは{限|かぎ}りません。'),
  ch('q5', 'detail', 'Vad händer när två personer har ändrat samma rad i koden?', ['Det uppstår en konflikt', 'Testtäckningen ökar', 'Koden laddas upp till molnet', 'Appen lanseras'],
     'Då uppstår en konflikt i versionshanteringen, och en människa måste bestämma vilken ändring som ska vara kvar.', 'バージョン{管理|かんり}でコンフリクトが{起|お}こり、{人|ひと}がどちらの{変更|へんこう}を{残|のこ}すか{決|き}めなければなりません。')])
conv = ('Ni pratar om att kontrollera arbete och om att låta datorer göra det som upprepas.',
 ['Vilka uppgifter på ditt jobb eller i din vardag skulle du vilja automatisera?', 'Har du hittat ett fel i en app eller på en webbplats? Vad hände?',
  'Hur kontrollerar du att ditt eget arbete är rätt innan du lämnar det?', 'Sparar du dina bilder i molnet? Varför eller varför inte?'])
fo(93, 'automatiserad-testning', 'Automatiserad testning', '{自動|じどう}テスト',
   'Lär dig förklara hur man låter datorn kontrollera att koden fungerar, hur ett bra test är byggt och vad man gör när ett test inte går igenom.',
   'コンピューターにコードが{正|ただ}しく{動|うご}くかを{確認|かくにん}させる{方法|ほうほう}、よいテストの{作|つく}り{方|かた}、テストが{通|とお}らないときにどうするかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'programmering', 'kvalitet'])

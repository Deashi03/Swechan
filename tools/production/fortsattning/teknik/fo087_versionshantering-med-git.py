import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kodförråd.1', explanation={
    'sv': 'Ett kodförråd är projektets gemensamma förråd: där finns koden och en lista över alla ändringar. Varje programmerare har ofta en kopia på sin egen dator och skickar sina ändringar till det gemensamma kodförrådet på en server. I vardagligt tal använder nästan alla ett kortare engelskt ord för samma sak.',
    'ja': '「kodförråd（リポジトリ）」は、プロジェクトの{共有|きょうゆう}の{保管庫|ほかんこ}で、コードとすべての{変更|へんこう}の{記録|きろく}が{入|はい}っています。プログラマーはそれぞれ{自分|じぶん}のパソコンにコピーを{持|も}っていることが{多|おお}く、{変更|へんこう}をサーバー{上|じょう}の{共有|きょうゆう}のリポジトリに{送|おく}ります。くだけた{会話|かいわ}では、ほとんどの{人|ひと}が{英語|えいご}から{来|き}た{短|みじか}い{言葉|ことば}「repo（リポ）」を{使|つか}います。'})
fix('s.klona.2', explanation={
    'sv': 'Att klona något digitalt är att göra en kopia som är precis likadan, med allt innehåll. När en programmerare klonar ett kodförråd får hon hela koden och alla tidigare ändringar till sin egen dator. Skillnaden mot att ladda ner en fil är att man får allt på en gång och kan fortsätta arbeta med det. Ordet kommer från biologin, där en klon är en exakt genetisk kopia.',
    'ja': 'デジタルのものを「klona」するとは、{中身|なかみ}をすべて{含|ふく}めてまったく{同|おな}じコピーを{作|つく}ることです。プログラマーがコードの{保管場所|ほかんばしょ}をクローンすると、コード{全体|ぜんたい}とこれまでのすべての{変更|へんこう}が{自分|じぶん}のパソコンに{来|き}ます。ファイルを{一|ひと}つダウンロードするのとの{違|ちが}いは、すべてを{一度|いちど}に{手|て}に{入|い}れて、そのまま{作業|さぎょう}を{続|つづ}けられることです。もとは{生物学|せいぶつがく}の{言葉|ことば}で、クローンは{遺伝的|いでんてき}にまったく{同|おな}じコピーのことです。'})
fix('s.gren.2', defSv='En grupp av arter i ett stamträd som kommer från samma art långt tillbaka i tiden.',
    defJa='{系統樹|けいとうじゅ}の{中|なか}で、ずっと{昔|むかし}の{同|おな}じ{種|しゅ}から{分|わ}かれた{種|しゅ}のまとまり。',
    examples=[{'sv': 'Människan och aporna hör till samma gren av stamträdet.', 'ja': '{人間|にんげん}とサルは、{系統樹|けいとうじゅ}の{同|おな}じ{枝|えだ}に{属|ぞく}しています。'}])
fix('s.gren.3', defSv='En del av ett större område, till exempel inom vetenskap, handel eller idrott.',
    defJa='{科学|かがく}、{商業|しょうぎょう}、スポーツなど、{大|おお}きな{領域|りょういき}の{一部分|いちぶぶん}。')
fix('s.commit.1',
    usageNote={'sv': 'Lånord från engelskan som används på nästan alla svenska arbetsplatser där man skriver kod. Det finns ett svenskt ord för samma sak, men det används sällan.',
               'ja': 'コードを{書|か}くスウェーデンのほとんどの{職場|しょくば}で{使|つか}われている{英語|えいご}からの{外来語|がいらいご}です。{同|おな}じ{意味|いみ}のスウェーデン{語|ご}の{言葉|ことば}もありますが、あまり{使|つか}われません。'},
    explanation={'sv': 'En commit är som en sparad bild av koden i ett visst ögonblick. Man gör en commit när man har gjort klart en liten del, till exempel rättat en bugg, och skriver vad man gjorde. Alla commits tillsammans visar hur projektet har vuxit. Skillnaden mot att bara spara en fil är att varje commit finns kvar, så att man kan gå tillbaka till den.',
                 'ja': '「commit（コミット）」は、ある{瞬間|しゅんかん}のコードを{保存|ほぞん}した{写真|しゃしん}のようなものです。バグを{直|なお}したなど、{小|ちい}さな{部分|ぶぶん}を{終|お}えたときにコミットし、{何|なに}をしたかを{書|か}きます。すべてのコミットが{集|あつ}まって、プロジェクトがどう{育|そだ}ってきたかを{示|しめ}します。ファイルをただ{保存|ほぞん}するのとの{違|ちが}いは、コミットが{一|ひと}つ{一|ひと}つ{残|のこ}るので、そこへ{戻|もど}れることです。'})
fix('s.parallellt.1', explanation={
    'sv': 'Parallellt betyder att två eller flera saker pågår samtidigt utan att blanda sig med varandra. Man kan arbeta parallellt, studera parallellt med jobbet eller köra flera appar parallellt. Med versionshantering kan många arbeta parallellt i samma kod, var och en i sin gren.',
    'ja': '「parallellt」は、{二|ふた}つ{以上|いじょう}のことが{混|ま}ざり{合|あ}わずに{同時|どうじ}に{進|すす}むことを{表|あらわ}します。{並行|へいこう}して{働|はたら}く、{仕事|しごと}と{並行|へいこう}して{勉強|べんきょう}する、{複数|ふくすう}のアプリを{同時|どうじ}に{動|うご}かす、などと{使|つか}います。バージョン{管理|かんり}を{使|つか}えば、{大勢|おおぜい}が{同|おな}じコードで、それぞれ{自分|じぶん}のブランチで{並行|へいこう}して{作業|さぎょう}できます。'})

reading = ('Att skriva kod tillsammans', [
 'När flera personer skriver i samma kod måste någon hålla ordning på alla ändringar. Annars skriver de över varandras arbete. Därför använder man versionshantering. Det vanligaste systemet används av nästan alla som skriver kod i dag.',
 'All kod i ett projekt ligger i ett kodförråd, ofta på en server. Den som börjar arbeta i projektet klonar först kodförrådet, alltså gör en exakt kopia av det på sin egen dator. Då får hon både koden och alla tidigare versioner.',
 'Varje gång man har gjort klart en liten del sparar man en commit. En commit är en ändring med ett kort meddelande om vad man har gjort, till exempel ”rättade fel i betalningen”. Alla commits tillsammans blir projektets historik. Där kan man se vem som ändrade vad och när, och man kan gå tillbaka till en äldre version om något blir fel.',
 'För att många ska kunna arbeta parallellt gör var och en sina ändringar i en egen gren. Grenen är en kopia där man kan prova nya saker utan att påverka den kod som alla använder. När arbetet är klart brukar man ladda upp grenen till kodförrådet.',
 'Sedan skickar man ett ändringsförslag till de andra. De läser koden, ställer frågor och kommer med förslag. När alla är nöjda slås grenen ihop med huvudgrenen, och den nya koden blir en del av appen.'],
 [ch('q1', 'detail', 'Vad gör man först när man börjar arbeta i ett projekt?', ['Klonar kodförrådet', 'Gör en commit', 'Skickar ett ändringsförslag', 'Tar bort historiken'],
     'Den som börjar arbeta i projektet klonar först kodförrådet, alltså gör en exakt kopia av det på sin egen dator.', 'プロジェクトで{働|はたら}き{始|はじ}める{人|ひと}は、まずリポジトリを{自分|じぶん}のパソコンにクローンします。'),
  tf('q2', 'detail', 'I historiken kan man se vem som ändrade vad.', True,
     'Där kan man se vem som ändrade vad och när, och man kan gå tillbaka till en äldre version om något blir fel.', '{履歴|りれき}を{見|み}れば、だれがいつ{何|なに}を{変|か}えたかがわかります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Två grupper arbetar ___ med olika delar av appen.”', ['parallellt', 'tillbaka', 'klonat', 'över'],
     'För att många ska kunna arbeta parallellt gör var och en sina ändringar i en egen gren.', '{同時|どうじ}に、でも{別々|べつべつ}に{作業|さぎょう}することを「parallellt」と{言|い}います。'),
  tf('q4', 'inference', 'Ändringar i en egen gren påverkar direkt den kod som alla använder.', False,
     'Grenen är en kopia där man kan prova nya saker utan att påverka den kod som alla använder.', 'ブランチはコピーなので、みんなが{使|つか}っているコードには{影響|えいきょう}しません。'),
  ch('q5', 'detail', 'Vad gör de andra när de får ett ändringsförslag?', ['De läser koden, ställer frågor och kommer med förslag', 'De tar bort grenen', 'De klonar kodförrådet igen', 'De lanserar appen direkt'],
     'De läser koden, ställer frågor och kommer med förslag.', 'ほかの{人|ひと}たちはコードを{読|よ}み、{質問|しつもん}をし、{提案|ていあん}をします。')])
conv = ('Ni pratar om att arbeta tillsammans i samma text eller kod.',
 ['Har du skrivit i samma dokument som andra samtidigt? Hur gick det?', 'Hur håller du ordning på olika versioner av dina egna texter?',
  'Vad är svårt med att ge och få ändringsförslag?', 'Har du någon gång behövt gå tillbaka till en äldre version av något?'])
fo(87, 'versionshantering-med-git', 'Versionshantering med Git', 'Gitによるバージョン{管理|かんり}',
   'Lär dig förklara hur många personer kan skriva i samma kod samtidigt, hur ändringar sparas och hur nya ändringar granskas innan de blir en del av appen.',
   '{大勢|おおぜい}が{同時|どうじ}に{同|おな}じコードを{書|か}く{方法|ほうほう}、{変更|へんこう}がどう{保存|ほぞん}されるか、{新|あたら}しい{変更|へんこう}がアプリに{入|はい}る{前|まえ}にどう{確認|かくにん}されるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'programmering'])

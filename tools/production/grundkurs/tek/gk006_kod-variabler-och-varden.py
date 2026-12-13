import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Orden: utan "program" och "datorprogram", som ännu inte är kända på vägen.
fix('s.programmera.1', defSv='Skriva kod som säger åt en dator vad den ska göra.',
    defJa='コンピューターに{何|なに}をするかを{指示|しじ}するコードを{書|か}く。')
fix('s.programmerare.1', defSv='En person som skriver kod till datorer och appar.',
    defJa='コンピューターやアプリのコードを{書|か}く{人|ひと}。')
fix('s.kod.1', examples=[{'sv': 'Vad är koden till dörren?', 'ja': 'ドアの{暗証番号|あんしょうばんごう}は{何|なん}ですか。'}])
fix('s.koda.1', defSv='Skriva kod till en dator eller en app.', defJa='コンピューターやアプリのコードを{書|か}く。')
fix('s.kodrad.1', defSv='En rad med kod.', defJa='コードの{一行|いちぎょう}。',
    examples=[{'sv': 'Hon skrev hundra kodrader i dag.', 'ja': '{彼女|かのじょ}は{今日|きょう}、コードを100{行|ぎょう}{書|か}きました。'}])
fix('s.variabel.3', defSv='Ett namn i koden som står för ett värde. Värdet kan ändras medan datorn arbetar med koden.',
    defJa='コードの{中|なか}で{値|あたい}を{表|あらわ}す{名前|なまえ}。コンピューターがコードを{動|うご}かしている{間|あいだ}に、{値|あたい}が{変|か}わることがある。')
fix('s.variabel.1', defSv='Något som forskare mäter och som kan ändras eller vara olika, till exempel ålder eller tid.',
    defJa='{研究者|けんきゅうしゃ}が{測|はか}る、{変|か}わったり{違|ちが}ったりするもの。たとえば{年齢|ねんれい}や{時間|じかん}。',
    examples=[{'sv': 'Forskarna studerade två variabler: ålder och vikt.', 'ja': '{研究者|けんきゅうしゃ}たちは、{年齢|ねんれい}と{体重|たいじゅう}という{二|ふた}つの{変数|へんすう}を{調|しら}べました。'},
              {'sv': 'Om man ändrar flera variabler samtidigt vet man inte vad som påverkade resultatet.', 'ja': '{複数|ふくすう}の{変数|へんすう}を{同時|どうじ}に{変|か}えると、{何|なに}が{結果|けっか}に{影響|えいきょう}したのかわかりません。'}])
fix('s.tilldela.1', examples=[{'sv': 'Routern tilldelar varje dator en adress.', 'ja': 'ルーターは、それぞれのコンピューターにアドレスを{割|わ}り{当|あ}てます。'},
                              {'sv': 'Hon tilldelades ett pris för sin forskning.', 'ja': '{彼女|かのじょ}は{研究|けんきゅう}に{対|たい}して{賞|しょう}を{与|あた}えられました。'}],
    frame={'subject': 'Routern', 'complement': 'en dator en adress'})

reading = ('Från kodrad till variabel', [
 'En dator gör bara det som någon har sagt åt den att göra. Att programmera betyder att skriva ner vad datorn ska göra, steg för steg. Den som gör det som arbete kallas programmerare. Många programmerare arbetar med appar eller spel.',
 'Stegen skrivs i ett programmeringsspråk. Ett programmeringsspråk har egna ord och egna regler, som svenska eller japanska. Men datorn är mycket mer noga än en människa. Om man glömmer ett enda tecken förstår datorn ofta ingenting.',
 'Texten som man skriver kallas kod. Den består av kodrader, och varje kodrad säger åt datorn att göra en sak. Datorn läser oftast raderna i ordning, uppifrån och ner. Ordet koda betyder ungefär samma sak som programmera, men det är lite mer vardagligt.',
 'En viktig del av koden är variabler. En variabel är ett namn som står för ett värde, till exempel ett tal eller en text. Raden ålder = 42 skapar en variabel som heter ålder. Man säger att man tilldelar variabeln värdet 42. Senare kan man ge den ett nytt värde. Därför heter den variabel: värdet kan ändras.',
 'I matematik betyder x = 5 att två saker är lika mycket värda. I många programmeringsspråk betyder likhetstecknet något annat: lägg värdet till höger i variabeln till vänster. Därför kan man skriva x = x + 1. Det är fel i matematik, men i koden betyder det bara att värdet blir ett större.'],
 [ch('q1', 'detail', 'Vad händer ofta om man glömmer ett enda tecken i koden?', ['Datorn förstår ingenting', 'Datorn rättar felet själv', 'Koden blir snabbare', 'Ingenting händer'],
     'Om man glömmer ett enda tecken förstår datorn ofta ingenting.', '{記号|きごう}を{一|ひと}つ{忘|わす}れただけで、コンピューターは{何|なに}もわからなくなることがよくあります。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Raden x = 5 … variabeln x värdet 5.”', ['tilldelar', 'kodar', 'programmerar', 'läser'],
     'Man säger att man tilldelar variabeln värdet 42.', '{変数|へんすう}に{値|あたい}を{入|い}れることを「tilldela（{割|わ}り{当|あ}てる）」と{言|い}います。'),
  tf('q3', 'detail', 'Koda är ett mer formellt ord än programmera.', False,
     'Ordet koda betyder ungefär samma sak som programmera, men det är lite mer vardagligt.', '「koda」は「programmera」とほぼ{同|おな}じ{意味|いみ}ですが、もっとくだけた{言葉|ことば}です。'),
  tf('q4', 'inference', 'Efter raderna x = 1 och x = x + 1 har variabeln x värdet 2.', True,
     'Det är fel i matematik, men i koden betyder det bara att värdet blir ett större.', 'x = x + 1は「xの{値|あたい}を1{増|ふ}やす」という{意味|いみ}なので、1が2になります。'),
  ch('q5', 'inference', 'Varför heter en variabel just variabel?', ['Värdet kan ändras', 'Den är alltid ett tal', 'Den står alltid först på raden', 'Den finns i alla språk'],
     'Därför heter den variabel: värdet kan ändras.', '{値|あたい}が{変|か}わりうるので、「variabel（{変数|へんすう}）」と{呼|よ}ばれます。')])
conv = ('Ni pratar om att programmera: vad det är, vem som gör det och om ni själva har skrivit kod.',
 ['Har du någon gång skrivit kod? Vad gjorde koden?', 'Vilka appar använder du varje dag, och vad tror du är svårt med att göra dem?',
  'Varför tror du att datorn behöver så noga regler?', 'Skulle du vilja arbeta som programmerare? Varför eller varför inte?'])
gk(6, 'kod-variabler-och-varden', 'Kod, variabler och värden', 'コード、{変数|へんすう}と{値|あたい}',
   'Lär dig förklara vad det betyder att programmera, hur kod är uppbyggd och hur en variabel får ett värde som kan ändras.',
   'プログラミングとは{何|なに}か、コードがどのようにできているか、そして{変数|へんすう}がどのように{変|か}わりうる{値|あたい}を{持|も}つかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['programmering', 'teknik', 'datorer'])

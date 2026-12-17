import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.skadeprogram.1', defSv='En farlig app eller mjukvara som smyger sig in i en dator och skadar eller styr den.',
    defJa='コンピューターにこっそり{入|はい}り{込|こ}み、{壊|こわ}したり{操|あやつ}ったりする{危険|きけん}なアプリやソフトウェア。',
    explanation={'sv': 'Ett skadeprogram är mjukvara som är gjord för att göra skada. Det kan gömma sig i en bilaga eller på en webbsida, och när det kommer in i datorn kan det samla in hemliga uppgifter, förstöra dokument eller låta en hackare styra datorn. Ett virus är en sorts skadeprogram.',
                 'ja': '「skadeprogram」は、{害|がい}を{与|あた}えるために{作|つく}られたソフトウェアです。{添付|てんぷ}ファイルやウェブサイトに{隠|かく}れ、コンピューターに{入|はい}ると、{秘密|ひみつ}の{情報|じょうほう}を{集|あつ}めたり、{文書|ぶんしょ}を{壊|こわ}したり、ハッカーにコンピューターを{操|あやつ}らせたりします。ウイルスは{悪意|あくい}のあるソフトの{一種|いっしゅ}です。'})
fix('s.programvara.1', defSv='Den kod och de appar som får en dator att göra olika saker. Man kan inte ta på dem.',
    defJa='パソコンにいろいろなことをさせるコードやアプリ。{手|て}で{触|さわ}ることはできない。',
    explanation={'sv': 'Programvara är allt det i datorn som får den att arbeta, till exempel en webbläsare eller en app för att skriva texter. Man kan inte ta på programvara, men man kan köpa den och uppdatera den.',
                 'ja': 'ソフトウェアは、ウェブブラウザや{文章|ぶんしょう}を{書|か}くアプリなど、パソコンを{動|うご}かしているもの{全体|ぜんたい}のことです。{手|て}で{触|さわ}ることはできませんが、{買|か}ったり{更新|こうしん}したりできます。'})
fix('s.utpressningsprogram.1', defSv='Ett skadeprogram som låser dokumenten och bilderna i en dator, så att man måste betala pengar för att få tillbaka dem.',
    defJa='パソコンの{中|なか}の{文書|ぶんしょ}や{画像|がぞう}にかぎをかけ、{取|と}り{戻|もど}すためにお{金|かね}を{払|はら}わせようとするマルウェア。',
    examples=[{'sv': 'Sjukhuset drabbades av ett utpressningsprogram, och läkarna kunde inte se uppgifterna om patienterna.', 'ja': '{病院|びょういん}はランサムウェアの{被害|ひがい}にあい、{医師|いし}たちは{患者|かんじゃ}の{情報|じょうほう}を{見|み}ることができなくなりました。'},
              {'sv': 'Ett utpressningsprogram låste alla dokument på företagets datorer.', 'ja': 'ランサムウェアが{会社|かいしゃ}のパソコンの{文書|ぶんしょ}をすべてロックしました。'}],
    explanation={'sv': 'Ett utpressningsprogram krypterar dokumenten, så att man inte kan öppna dem. Sedan står det på skärmen att man måste betala för att få en nyckel. Polisen råder att inte betala, eftersom man inte vet om man får tillbaka dokumenten.',
                 'ja': 'ランサムウェアは{文書|ぶんしょ}を{暗号化|あんごうか}して、{開|ひら}けないようにします。そして、かぎを{受|う}け{取|と}るにはお{金|かね}を{払|はら}うように、と{画面|がめん}に{表示|ひょうじ}します。{文書|ぶんしょ}が{戻|もど}ってくるかどうかわからないので、{警察|けいさつ}は{払|はら}わないように{勧|すす}めています。'})
fix('s.trojan.1', defSv='Ett skadeprogram som ser ut som en vanlig och bra app, men som i hemlighet skadar datorn eller släpper in andra skadeprogram.',
    defJa='ふつうの{役|やく}に{立|た}つアプリのように{見|み}えるが、こっそりパソコンに{害|がい}を{与|あた}えたり、{別|べつ}のマルウェアを{入|い}れたりするマルウェア。',
    explanation={'sv': 'En trojan lurar användaren att själv lägga in den i datorn, eftersom den ser ut som något bra, till exempel ett gratis spel eller ett praktiskt verktyg. Namnet kommer från den grekiska berättelsen om den trojanska hästen, där soldater gömde sig inne i en stor häst av trä. Ett virus sprider sig själv, men en trojan måste man själv råka lägga in.',
                 'ja': 'トロイの{木馬|もくば}は、{無料|むりょう}のゲームや{便利|べんり}なツールなど、よいものに{見|み}せかけて、{利用者|りようしゃ}に{自分|じぶん}でパソコンに{入|い}れさせます。{名前|なまえ}は、{兵士|へいし}たちが{大|おお}きな{木|き}の{馬|うま}の{中|なか}に{隠|かく}れたというギリシャの{物語|ものがたり}から{来|き}ています。ウイルスは{自分|じぶん}で{広|ひろ}がりますが、トロイの{木馬|もくば}は{利用者|りようしゃ}が{自分|じぶん}でうっかり{入|い}れてしまうものです。'})
fix('s.ladda-ner.1', defSv='Hämta något från nätet, till exempel en bild eller en app, och spara det i sin dator eller mobil.',
    defJa='{画像|がぞう}やアプリなどをネットから{取|と}ってきて、パソコンやスマホに{保存|ほぞん}する。')
fix('s.antivirusprogram.1', defSv='Programvara som letar efter virus och andra skadeprogram i en dator och tar bort dem.',
    defJa='パソコンの{中|なか}のウイルスやその{他|ほか}のマルウェアを{探|さが}して、{取|と}り{除|のぞ}くソフトウェア。',
    examples=[{'sv': 'Antivirusprogrammet hittade ett virus i en app som jag hade laddat ner.', 'ja': 'ウイルス{対策|たいさく}ソフトが、ダウンロードしたアプリの{中|なか}にウイルスを{見|み}つけました。'}])

reading = ('Skadeprogram och hur man skyddar sig', [
 'Programvara är det som får en dator eller en mobil att göra olika saker. Den mesta programvaran är till hjälp, men en del är gjord för att skada. Ett skadeprogram smyger sig in i datorn och förstör saker, samlar in hemliga uppgifter eller styr datorn. Det finns flera sorter, och de skiljer sig åt i hur de sprider sig och vad de gör.',
 'Ett virus kopierar sig själv och sprider sig från dator till dator, ungefär som ett virus i kroppen sprider sig mellan människor. En trojan sprider sig inte själv. Den ser ut som ett vanligt och bra verktyg, och användaren lägger själv in den. Namnet kommer från berättelsen om den trojanska hästen, där grekiska soldater gömde sig i en häst av trä.',
 'Ett spionprogram märks ofta inte alls. Det samlar i hemlighet in vad man skriver, till exempel lösenord, och skickar det till någon annan. Ett utpressningsprogram gör tvärtom väldigt tydligt att det finns där. Det låser alla dokument och visar ett meddelande om att man måste betala för att få tillbaka dem. Både sjukhus, skolor och små företag har drabbats.',
 'Polisen råder alla att inte betala. Man vet inte om man får tillbaka sina dokument, och pengarna går till nya brott. Den som drabbas ska i stället polisanmäla det som har hänt. Det är också därför det är viktigt att ha en kopia av allt viktigt på ett annat ställe.',
 'Det bästa skyddet är att tänka efter innan man laddar ner något. Man ska inte lita på gratis appar från okända webbplatser och inte öppna bilagor i mejl som man inte väntade på. Ett antivirusprogram letar efter kända skadeprogram och tar bort dem, men det hittar inte allt. Därför behöver man också uppdatera programvaran ofta.'],
 [ch('q1', 'detail', 'Hur skiljer sig en trojan från ett virus?', ['Den sprider sig inte själv', 'Den är större', 'Den låser alla dokument', 'Den finns bara i mobiler'],
     'En trojan sprider sig inte själv.', 'トロイの{木馬|もくば}は{自分|じぶん}では{広|ひろ}がらず、{利用者|りようしゃ}が{自分|じぶん}で{入|い}れてしまいます。'),
  tf('q2', 'detail', 'Ett spionprogram visar tydligt att det finns i datorn.', False,
     'Ett spionprogram märks ofta inte alls.', 'スパイウェアは、たいていまったく{気|き}づかれません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Datorn var långsam, men ___ hittade ett virus och tog bort det.”', ['antivirusprogrammet', 'spionprogrammet', 'utpressningsprogrammet', 'trojanen'],
     'Ett antivirusprogram letar efter kända skadeprogram och tar bort dem, men det hittar inte allt.', 'ウイルスを{見|み}つけて{取|と}り{除|のぞ}くのは、ウイルス{対策|たいさく}ソフトです。'),
  tf('q4', 'inference', 'Enligt texten räcker det inte med ett antivirusprogram för att vara säker.', True,
     'Därför behöver man också uppdatera programvaran ofta.', 'ウイルス{対策|たいさく}ソフトはすべてを{見|み}つけるわけではないので、ソフトウェアをよく{更新|こうしん}する{必要|ひつよう}もあります。'),
  ch('q5', 'detail', 'Vad ska man göra om ett utpressningsprogram har låst datorn?', ['Polisanmäla det och inte betala', 'Betala så snabbt som möjligt', 'Ladda ner ett nytt spel', 'Skicka lösenordet till hackarna'],
     'Den som drabbas ska i stället polisanmäla det som har hänt.', '{被害|ひがい}にあった{人|ひと}は、お{金|かね}を{払|はら}わずに{警察|けいさつ}に{届|とど}け{出|で}るべきです。')])
conv = ('Ni pratar om hur ni skyddar era datorer och mobiler.',
 ['Har du eller någon du känner fått ett skadeprogram? Vad hände?', 'Hur vet du om du kan lita på en app innan du laddar ner den?',
  'Har du ett antivirusprogram? Varför eller varför inte?', 'Vad skulle du göra om datorn plötsligt bad dig betala för att öppna dina dokument?'])
fo(13, 'skadlig-programvara', 'Skadlig programvara', '{悪意|あくい}のあるソフトウェア',
   'Lär dig förklara hur olika sorters skadeprogram fungerar och sprider sig, och ge råd om hur man skyddar sig och vad man gör om man drabbas.',
   'いろいろなマルウェアがどのように{働|はたら}き、{広|ひろ}がるのかを{説明|せつめい}し、{身|み}を{守|まも}る{方法|ほうほう}や{被害|ひがい}にあったときにすることを{助言|じょげん}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'säkerhet', 'it'],
   factSources=[('Skadlig kod delas ofta in i virus, trojaner, spionprogram och utpressningsprogram.', 'MSB och CERT-SE (cert.se)', 'aldrig'),
                ('Polisen avråder från att betala till brottslingar bakom utpressningsprogram.', 'Polisen (polisen.se)', 'årligen')])

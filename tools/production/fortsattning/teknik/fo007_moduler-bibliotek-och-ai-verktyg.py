import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.modul.2', defSv='En del av en app eller ett system som har en egen uppgift och som man kan skriva och ändra för sig.',
    defJa='アプリやシステムの{中|なか}で、{独自|どくじ}の{役割|やくわり}をもち、{単独|たんどく}で{書|か}いたり{変更|へんこう}したりできる{部分|ぶぶん}。',
    examples=[{'sv': 'Appen har en modul för betalningar och en modul för kartor.', 'ja': 'そのアプリには、{支払|しはら}いのモジュールと{地図|ちず}のモジュールがあります。'},
              {'sv': 'Vi delade upp den stora koden i flera mindre moduler.', 'ja': '{大|おお}きなコードを、いくつかの{小|ちい}さなモジュールに{分|わ}けました。'}],
    explanation={'sv': 'En modul är en avgränsad del av en app eller ett system, till exempel den del som tar hand om betalningar. Varje modul har en tydlig uppgift, och man kan ändra den utan att ändra resten. Därför delar man upp stor mjukvara i moduler. Ordet används också om delar av hus och kurser.',
                 'ja': '「modul」は、{支払|しはら}いを{担当|たんとう}する{部分|ぶぶん}のように、アプリやシステムの{中|なか}で{区切|くぎ}られた{一部分|いちぶぶん}です。それぞれのモジュールにははっきりした{役割|やくわり}があり、ほかの{部分|ぶぶん}を{変|か}えずに{変更|へんこう}できます。そのため、{大|おお}きなソフトウェアはモジュールに{分|わ}けて{作|つく}ります。{家|いえ}や{講座|こうざ}の{部分|ぶぶん}にも{使|つか}う{言葉|ことば}です。'})
fix('s.modul.1', examples=[{'sv': 'Huset byggdes av moduler som kom färdiga från en fabrik.', 'ja': 'その{家|いえ}は、{工場|こうじょう}から{完成品|かんせいひん}のまま{届|とど}いたユニットで{建|た}てられました。'}])
fix('s.källkod.1', defSv='Den text som man skriver när man gör en app eller annan mjukvara, och som datorn sedan gör om till något den kan köra.',
    defJa='アプリなどのソフトウェアを{作|つく}るときに{書|か}く{文字|もじ}の{列|れつ}で、あとでコンピューターが{実行|じっこう}できる{形|かたち}に{変換|へんかん}するもの。',
    explanation={'sv': 'Källkod är de rader med kod som människor skriver och kan läsa, till exempel x = 5. Datorn gör sedan om källkoden till ettor och nollor som den kan köra. Den som har källkoden kan ändra mjukvaran. Ordet kod används ofta i samma betydelse i vardagen.',
                 'ja': '「källkod（ソースコード）」は、たとえば「x = 5」のように、{人|ひと}が{書|か}いて{読|よ}めるコードの{行|ぎょう}のことです。コンピューターはそれを、{実行|じっこう}できる{一|いち}と{零|ゼロ}の{形|かたち}に{変|か}えます。ソースコードを{持|も}っている{人|ひと}は、ソフトウェアを{変更|へんこう}できます。ふだんは「kod」だけでも{同|おな}じ{意味|いみ}でよく{使|つか}います。'})
fix('s.arkitektur.2', explanation={'sv': 'Arkitektur om mjukvara betyder hela planen för hur ett system är byggt: vilka moduler som finns, vad var och en gör och hur de talar med varandra. Ordet kommer från byggnader, där man ritar huset innan det byggs. En bra arkitektur gör att systemet är lätt att förstå och ändra.',
                 'ja': 'ソフトウェアでいう「arkitektur」は、システムがどう{作|つく}られているかの{全体|ぜんたい}の{設計|せっけい}です。どんなモジュールがあり、それぞれ{何|なに}をし、{互|たが}いにどうやりとりするかを{表|あらわ}します。もとは{建物|たてもの}の{言葉|ことば}で、{家|いえ}を{建|た}てる{前|まえ}に{図面|ずめん}を{描|か}くことから{来|き}ています。よい{構成|こうせい}のシステムは、{理解|りかい}しやすく{変更|へんこう}しやすいです。'})
fix('s.bibliotek.2', defSv='Färdig kod som andra har skrivit och som man kan använda i sin egen kod.',
    defJa='ほかの{人|ひと}が{書|か}いた、{自分|じぶん}のコードで{使|つか}える{完成|かんせい}したコード。',
    explanation={'sv': 'Ett bibliotek med kod är färdig kod som löser en vanlig uppgift, till exempel att räkna med datum eller visa en karta. I stället för att skriva allt själv tar man in biblioteket och använder dess funktioner. Ordet kommer från biblioteket med böcker: en samling som många kan låna ur. Ett ramverk är större och bestämmer mer av hur appen ska byggas.',
                 'ja': 'プログラミングでいう「bibliotek（ライブラリ）」は、{日付|ひづけ}の{計算|けいさん}や{地図|ちず}の{表示|ひょうじ}など、よくある{作業|さぎょう}をする{既製|きせい}のコードです。{全部|ぜんぶ}{自分|じぶん}で{書|か}く{代|か}わりに、ライブラリを{取|と}り{込|こ}んでその{機能|きのう}を{使|つか}います。{本|ほん}の{図書館|としょかん}と{同|おな}じく、{多|おお}くの{人|ひと}が{借|か}りて{使|つか}える{集|あつ}まりという{意味|いみ}から{来|き}ています。「ramverk（フレームワーク）」はもっと{大|おお}きく、アプリの{作|つく}り{方|かた}をより{多|おお}く{決|き}めます。'})
fix('s.paket.2', explanation={'sv': 'Ett paket är kod som någon har packat ihop med ett namn och ett nummer som ändras varje gång koden blir ny. Då kan andra lätt lägga in koden i sin egen kod. Ofta innehåller ett paket ett bibliotek. Man säger att man lägger till, uppdaterar eller tar bort ett paket.',
                 'ja': '「paket（パッケージ）」は、だれかが{名前|なまえ}と、コードが{新|あたら}しくなるたびに{変|か}わる{番号|ばんごう}をつけてまとめたコードです。そのため、ほかの{人|ひと}が{自分|じぶん}のコードに{簡単|かんたん}に{入|い}れられます。{中身|なかみ}はライブラリであることが{多|おお}いです。パッケージを「lägga till（{追加|ついか}する）」「uppdatera（{更新|こうしん}する）」「ta bort（{削除|さくじょ}する）」と{言|い}います。'})
fix('s.generera.2', defSv='Skapa något automatiskt med hjälp av en dator.',
    defJa='コンピューターを{使|つか}って、{自動的|じどうてき}に{何|なに}かを{作|つく}る。',
    explanation={'sv': 'Att generera betyder här att en dator skapar något av sig själv: en text, en bild, en kod eller en lista med förslag. Man säger att datorn genererar ett svar. Skillnaden mot skriva och rita är att det är maskinen som gör jobbet, inte människan. I andra sammanhang betyder generera att få något att uppstå, till exempel el eller pengar.',
                 'ja': 'ここでの「generera」は、コンピューターが{自分|じぶん}で{文章|ぶんしょう}、{画像|がぞう}、コード、{提案|ていあん}のリストなどを{作|つく}り{出|だ}すことです。「datorn genererar ett svar（コンピューターが{答|こた}えを{生成|せいせい}する）」のように{言|い}います。「skriva（{書|か}く）」や「rita（{描|か}く）」との{違|ちが}いは、{作業|さぎょう}をするのが{人|ひと}ではなく{機械|きかい}だという{点|てん}です。{別|べつ}の{場面|ばめん}では、{電気|でんき}やお{金|かね}などを{生|う}み{出|だ}すという{意味|いみ}でも{使|つか}います。'},
    frame={'subject': 'Datorn', 'complement': 'en text'})
fix('s.generera.1', examples=[{'sv': 'Solcellerna på taket genererar el till hela huset.', 'ja': '{屋根|やね}の{太陽電池|たいようでんち}は、{家全体|いえぜんたい}の{電気|でんき}を{生|う}み{出|だ}します。'}])
fix('s.AI-assistent.1', defSv='En app som bygger på en språkmodell och som svarar på frågor och hjälper till med uppgifter när man skriver eller pratar med den.',
    defJa='{言語|げんご}モデルを{使|つか}ったアプリで、{文字|もじ}を{打|う}ったり{話|はな}しかけたりすると、{質問|しつもん}に{答|こた}えたり{作業|さぎょう}を{手伝|てつだ}ったりしてくれるもの。',
    explanation={'sv': 'En AI-assistent är en app som man kan ställa frågor till och be om hjälp, ungefär som en hjälpsam kollega. En chattbot på ett företags webbplats svarar ofta bara på frågor om just det företaget, men en AI-assistent kan hjälpa till med många olika saker.',
                 'ja': '「AI-assistent」は、{親切|しんせつ}な{同僚|どうりょう}のように、{質問|しつもん}したり{助|たす}けを{頼|たの}んだりできるアプリです。{会社|かいしゃ}のウェブサイトのチャットボットはその{会社|かいしゃ}についての{質問|しつもん}にしか{答|こた}えないことが{多|おお}いですが、AIアシスタントはいろいろなことを{手伝|てつだ}ってくれます。'})
fix('s.AI-verktyg.1', defSv='En app eller en funktion som bygger på samma slags teknik som en AI-assistent och som man använder för att göra en viss uppgift.',
    defJa='AIアシスタントと{同|おな}じような{技術|ぎじゅつ}を{使|つか}ったアプリや{機能|きのう}で、ある{作業|さぎょう}をするために{使|つか}うもの。')
fix('s.ordförslag.1', explanation={'sv': 'Ordförslag är de små orden ovanför tangentbordet som telefonen tror att du vill skriva sedan. Telefonen gissar utifrån vad som brukar komma efter de ord du redan har skrivit. En språkmodell fungerar på ett liknande sätt, men i mycket större skala.',
                 'ja': '「ordförslag」は、キーボードの{上|うえ}に{出|で}てくる、{次|つぎ}に{打|う}ちたいと{電話|でんわ}が{考|かんが}えた{言葉|ことば}のことです。{電話|でんわ}は、すでに{打|う}った{言葉|ことば}のあとに{何|なに}がよく{来|く}るかから{推測|すいそく}します。{言語|げんご}モデルも{似|に}た{仕組|しく}みですが、{規模|きぼ}がずっと{大|おお}きいです。'})

reading = ('Hur en app byggs i delar', [
 'En app kan se enkel ut på skärmen, men bakom den finns ofta tusentals rader källkod. Källkod är den text som utvecklare skriver och kan läsa. För att koden ska gå att förstå delar man upp den i moduler. En modul har en egen uppgift, till exempel att ta hand om betalningar eller kartor.',
 'Hur modulerna hänger ihop kallas appens arkitektur. En bra arkitektur liknar en bra plan för ett hus: varje rum har en tydlig funktion, och man kan bygga om ett rum utan att riva hela huset. Om arkitekturen är dålig kan en liten förändring på ett ställe ge fel på ett helt annat ställe.',
 'Ingen skriver all kod själv. De flesta appar använder bibliotek, alltså färdig kod som andra har skrivit, till exempel för att räkna med datum. Biblioteken delas ofta ut som paket. Ett paket har ett namn och ett nummer, så att man vet hur ny koden är. En vanlig app kan använda flera hundra paket.',
 'I dag tar många utvecklare också hjälp av en AI-assistent. Den kan svara på frågor om koden och förklara varför något inte fungerar. Det finns också AI-verktyg som genererar kod medan man skriver. Ett sådant verktyg fungerar ungefär som ordförslagen i telefonen: det gissar vad som brukar komma sedan, men det föreslår hela rader i stället för ett ord i taget.',
 'Den genererade koden måste ändå läsas och testas av en människa. När allt fungerar kan företaget till slut lansera appen, alltså släppa den till alla användare och göra reklam för den. Sedan fortsätter arbetet: modulerna blir bättre, och gamla paket byts mot nya.'],
 [ch('q1', 'detail', 'Vad är källkod enligt texten?', ['Den text som utvecklare skriver och kan läsa', 'En plan för hur modulerna hänger ihop', 'Ett paket med färdig kod', 'Ett lösenord till appen'],
     'Källkod är den text som utvecklare skriver och kan läsa.', 'ソースコードは、{開発者|かいはつしゃ}が{書|か}いて{読|よ}むことのできる{文字|もじ}の{列|れつ}です。'),
  tf('q2', 'inference', 'Med en dålig arkitektur kan en förändring i en modul ge fel i en annan modul.', True,
     'Om arkitekturen är dålig kan en liten förändring på ett ställe ge fel på ett helt annat ställe.', '{構成|こうせい}が{悪|わる}いと、ある{場所|ばしょ}の{小|ちい}さな{変更|へんこう}が、まったく{別|べつ}の{場所|ばしょ}でエラーを{起|お}こすことがあります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Företaget ska ___ den nya appen i maj.”', ['lansera', 'generera', 'dela upp', 'läsa'],
     'När allt fungerar kan företaget till slut lansera appen, alltså släppa den till alla användare och göra reklam för den.', '{新|あたら}しいアプリを{世|よ}に{出|だ}して{宣伝|せんでん}することを「lansera」と{言|い}います。'),
  tf('q4', 'detail', 'Enligt texten skriver de flesta utvecklare all kod själva.', False,
     'Ingen skriver all kod själv.', 'すべてのコードを{自分|じぶん}で{書|か}く{人|ひと}はいません。ほとんどのアプリはライブラリを{使|つか}っています。'),
  ch('q5', 'detail', 'Hur liknar AI-verktyget ordförslagen i telefonen?', ['Det gissar vad som brukar komma sedan', 'Det hittar fel i koden', 'Det översätter koden till svenska', 'Det lanserar appen'],
     'Ett sådant verktyg fungerar ungefär som ordförslagen i telefonen: det gissar vad som brukar komma sedan, men det föreslår hela rader i stället för ett ord i taget.', 'どちらも{次|つぎ}によく{来|く}るものを{推測|すいそく}しますが、AIツールは{一語|いちご}ずつではなく{行|ぎょう}{全体|ぜんたい}を{提案|ていあん}します。')])
conv = ('Ni pratar om appar ni använder och om AI som hjälp när man skriver.',
 ['Vilken app använder du mest, och vilka delar tror du att den är uppdelad i?', 'Har du använt en AI-assistent? Vad bad du den om?',
  'Litar du på text eller kod som en dator har genererat? Varför eller varför inte?', 'Vilka ordförslag får du oftast i telefonen, på svenska och på japanska?'])
fo(7, 'moduler-bibliotek-och-ai-verktyg', 'Moduler, bibliotek och AI-verktyg', 'モジュール、ライブラリ、AIツール',
   'Lär dig förklara hur en app byggs av mindre delar och färdig kod, och hur utvecklare tar hjälp av AI när de skriver.',
   'アプリが{小|ちい}さな{部分|ぶぶん}と{既製|きせい}のコードからどう{作|つく}られるか、{開発者|かいはつしゃ}が{書|か}くときにAIをどう{使|つか}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'programmering', 'AI'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.läsanvisning.1', examples=[
 {'sv': 'Enligt läsanvisningen ska vi läsa sidorna 20 till 45 till seminariet.', 'ja': '{読|よ}む{範囲|はんい}の{案内|あんない}によると、ゼミまでに20ページから45ページまでを{読|よ}むことになっています。'},
 {'sv': 'Läsanvisningarna ligger på kursens sida på nätet.', 'ja': '{読書|どくしょ}の{指示|しじ}は、ネット{上|じょう}の{科目|かもく}のページにあります。'}])
fix('s.redovisa.2', examples=[
 {'sv': 'Föreningen måste redovisa vad den har använt pengarna till.', 'ja': 'その{団体|だんたい}は、お{金|かね}を{何|なに}に{使|つか}ったかを{報告|ほうこく}しなければなりません。'}])
fix('s.förbereda-sig.1',
 defSv='Göra det som behövs innan något händer, så att allt är klart.',
 defJa='{何|なに}かが{起|お}こる{前|まえ}に、{必要|ひつよう}なことをして、すべて{用意|ようい}ができているようにする。',
 examples=[{'sv': 'Hon förbereder sig inför mötet.', 'ja': '{彼女|かのじょ}は{会議|かいぎ}に{向|む}けて{準備|じゅんび}をしています。'}])
fix('s.lärarledd.1',
 examples=[{'sv': 'Kursen har bara sex timmar lärarledd tid i veckan.', 'ja': 'その{科目|かもく}には、{教員|きょういん}による{授業|じゅぎょう}の{時間|じかん}が{週|しゅう}に6{時間|じかん}しかありません。'},
           {'sv': 'Studenterna ville ha fler lärarledda seminarier.', 'ja': '{学生|がくせい}たちは、{教員|きょういん}が{指導|しどう}するゼミをもっと{増|ふ}やしてほしいと{思|おも}っていました。'}])
fix('s.laboration.1',
 examples=[{'sv': 'På laborationen studerade vi vatten från sjön.', 'ja': '{実験|じっけん}で、{私|わたし}たちは{湖|みずうみ}の{水|みず}を{調|しら}べました。'},
           {'sv': 'Efter laborationen skrev vi en kort text om resultatet.', 'ja': '{実験|じっけん}のあと、{私|わたし}たちは{結果|けっか}について{短|みじか}い{文章|ぶんしょう}を{書|か}きました。'}],
 explanation={'sv': 'Laborationer är vanliga i ämnen som kemi, biologi och fysik. Studenterna arbetar ofta två och två och skriver sedan en kort text om vad de har gjort och vad de har sett.',
              'ja': '「laboration」は{化学|かがく}、{生物|せいぶつ}、{物理|ぶつり}などでよくあります。{学生|がくせい}は2{人|ふたり}{組|ぐみ}で{作業|さぎょう}することが{多|おお}く、そのあと{何|なに}をしたか、{何|なに}が{見|み}えたかについて{短|みじか}い{文章|ぶんしょう}を{書|か}きます。'})
fix('s.plagiat.1',
 synonyms=[{'senseId': 's.plagiera.1', 'relation': 'related'}],
 examples=[{'sv': 'Läraren upptäckte att texten var ett plagiat.', 'ja': '{先生|せんせい}は、その{文章|ぶんしょう}が{盗用|とうよう}だと{気|き}づきました。'},
           {'sv': 'Datorn visade att halva texten var plagiat.', 'ja': 'コンピューターで、{文章|ぶんしょう}の{半分|はんぶん}が{盗用|とうよう}だとわかりました。'}],
 usageNote={'sv': 'Plagiat är det som någon har tagit. Man kan säga både att en text är ett plagiat och att den är plagiat.',
            'ja': '「plagiat」は、{人|ひと}から{取|と}ったもののことです。「en text är ett plagiat」とも、{冠詞|かんし}なしで「den är plagiat」とも{言|い}えます。'},
 explanation={'sv': 'Det är inte tillåtet att lämna in ett plagiat. Det räknas som plagiat om man kopierar text utan citattecken och utan att hänvisa till källan, även om det bara är några meningar. Universiteten använder datorer för att hitta plagiat. Den som lämnar in ett plagiat kan få lämna universitetet en tid.',
              'ja': '「plagiat」は{不正行為|ふせいこうい}です。かぎかっこも{出典|しゅってん}の{表示|ひょうじ}もなしに{文章|ぶんしょう}を{写|うつ}すと、たとえ{数文|すうぶん}だけでも{盗用|とうよう}とみなされます。{大学|だいがく}は{盗用|とうよう}を{見|み}つけるためにコンピューターを{使|つか}っています。{盗用|とうよう}した{文章|ぶんしょう}を{提出|ていしゅつ}すると、しばらく{大学|だいがく}に{来|こ}られなくなることがあります。'})
reading = ('Mer än föreläsningar', [
 'På ett svenskt universitet är den lärarledda tiden ofta kort, kanske bara sex till tio timmar i veckan. Resten av tiden ska studenterna läsa och arbeta själva. Många föreläsningar är inspelade, så att man kan se dem igen hemma.',
 'En viktig del av kursen är seminariet. Då träffas en seminariegrupp på tio eller tolv studenter med en lärare. Före seminariet får alla en läsanvisning, som visar vilka sidor de ska läsa och vilka frågor de ska tänka på. Den som har förberett sig väl kan vara med i samtalet.',
 'På seminariet ventilerar gruppen ofta en text. Det betyder att man säger vad som är bra och vad som kan bli bättre. Ibland ska en grupp också redovisa ett arbete. En redovisning tar oftast tio eller femton minuter, och efteråt får de andra ställa frågor.',
 'I ämnen som kemi och biologi har studenterna också laborationer. Där gör de försök, ofta två och två, och skriver sedan en kort text om resultatet.',
 'I alla texter som man lämnar in måste man skriva var uppgifterna kommer ifrån. Om man tar en annan persons text och säger att den är ens egen, är det ett plagiat. Det är inte tillåtet, och den som gör så kan få lämna universitetet en tid.'],
 [ch('q1', 'detail', 'Vad står det i en läsanvisning?', ['Vilka sidor man ska läsa', 'Hur lång en redovisning ska vara', 'Vilka studenter som är med i gruppen', 'När laborationen börjar'],
     'Före seminariet får alla en läsanvisning, som visar vilka sidor de ska läsa och vilka frågor de ska tänka på.',
     '{読書|どくしょ}の{指示|しじ}には、{読|よ}むページと{考|かんが}えておく{質問|しつもん}が{書|か}いてあります。'),
  tf('q2', 'detail', 'En redovisning tar oftast en hel timme.', False,
     'En redovisning tar oftast tio eller femton minuter, och efteråt får de andra ställa frågor.',
     '{発表|はっぴょう}はたいてい10{分|ぷん}か15{分|ふん}です。'),
  tf('q3', 'inference', 'En student på universitetet måste arbeta mycket på egen hand.', True,
     'Resten av tiden ska studenterna läsa och arbeta själva.',
     '{教員|きょういん}がいる{時間|じかん}は{短|みじか}く、{残|のこ}りの{時間|じかん}は{自分|じぶん}で{勉強|べんきょう}します。'),
  ch('q4', 'usage', 'Vad gör man när man ventilerar en text?', ['Säger vad som är bra och vad som kan bli bättre', 'Läser texten högt för läraren', 'Skriver om hela texten', 'Tar texten från nätet'],
     'Det betyder att man säger vad som är bra och vad som kan bli bättre.',
     '「ventilera」とは、{文章|ぶんしょう}のよい{点|てん}とよくできる{点|てん}を{話|はな}し{合|あ}うことです。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Hon tog hela texten från nätet och sa att den var hennes. Det är ett …”', ['plagiat', 'seminarium', 'försök', 'resultat'],
     'Om man tar en annan persons text och säger att den är ens egen, är det ett plagiat.',
     'ほかの{人|ひと}の{文章|ぶんしょう}を{自分|じぶん}のものだと{言|い}うのは{盗用|とうよう}（plagiat）です。')])
conv = ('Ni pratar om seminarier, redovisningar och att arbeta själv.',
 ['Hur förbereder du dig inför ett seminarium eller ett möte?', 'Tycker du om att redovisa inför en grupp? Varför eller varför inte?',
  'Är det bättre med mycket eller lite lärarledd tid? Varför?', 'Varför är plagiat ett stort problem på universitetet?'])
gk(31, 'seminarier-och-redovisningar', 'Seminarier och redovisningar', 'ゼミと{発表|はっぴょう}',
   'Lär dig hur studenterna arbetar utanför föreläsningarna: hur de förbereder sig, pratar om texter i en liten grupp, redovisar och gör försök, och varför de inte får ta andras texter.',
   '{講義|こうぎ}{以外|いがい}で{学生|がくせい}がどのように{学|まな}ぶかを{学|まな}びます。{準備|じゅんび}のしかた、{小|ちい}さなグループで{文章|ぶんしょう}について{話|はな}し{合|あ}うこと、{発表|はっぴょう}や{実験|じっけん}、そしてほかの{人|ひと}の{文章|ぶんしょう}を{使|つか}ってはいけない{理由|りゆう}がわかります。',
   'B2', reading, conv, tags=['utbildning', 'universitet'])

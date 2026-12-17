import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.skriptspråk.1', defSv='Ett språk som man skriver kod i för att få en webbsida att göra saker, till exempel reagera när man trycker på en knapp.',
    defJa='ウェブページに{動|うご}きをつけるためのコードを{書|か}く{言語|げんご}。たとえばボタンが{押|お}されたときに{反応|はんのう}させる。')
fix('s.interaktiv.1', explanation={
    'sv': 'Interaktiv betyder att det går åt två håll: besökaren gör något, och sedan händer något. En interaktiv utställning har till exempel knappar, saker man får ta i eller frågor man får svara på. Många museer gör interaktiva utställningar för att barn och unga ska bli mer intresserade.',
    'ja': '「interaktiv」は、{一方通行|いっぽうつうこう}ではなく、{来館者|らいかんしゃ}が{何|なに}かをすると{何|なに}かが{起|お}こる、という{意味|いみ}です。{体験型|たいけんがた}の{展示|てんじ}には、ボタン、{触|さわ}れる{物|もの}、{答|こた}えられるクイズなどがあります。{子|こ}どもや{若者|わかもの}の{関心|かんしん}を{引|ひ}くために、{体験型|たいけんがた}の{展示|てんじ}をつくる{博物館|はくぶつかん}が{多|おお}いです。'})
fix('s.klicka.2', defSv='Ge ifrån sig ett kort, torrt ljud, som ett lås när man stänger en dörr.',
    defJa='ドアを{閉|し}めたときの{鍵|かぎ}のような、{短|みじか}く{乾|かわ}いた{音|おと}を{出|だ}す。')
fix('s.händelse.2', defSv='Ett eller flera av de möjliga resultaten av ett försök, till exempel att få ett jämnt tal när man kastar en tärning.',
    defJa='{試行|しこう}で{起|お}こりうる{結果|けっか}のうちの1つ、または{複数|ふくすう}をまとめたもの。たとえば、さいころを{投|な}げて{偶数|ぐうすう}が{出|で}ること。',
    examples=[{'sv': 'Händelsen ”jämnt tal” består av resultaten 2, 4 och 6.', 'ja': '「{偶数|ぐうすう}が{出|で}る」という{事象|じしょう}は、2、4、6の{結果|けっか}からなります。'}])
fix('s.statisk.1', examples=[
    {'sv': 'Sidan är statisk: den ser alltid likadan ut.', 'ja': 'そのページは{静的|せいてき}で、いつも{同|おな}じように{見|み}えます。'},
    {'sv': 'Förr var de flesta webbplatser statiska.', 'ja': '{昔|むかし}は、ほとんどのウェブサイトが{静的|せいてき}でした。'}],
    explanation={
    'sv': 'Något som är statiskt står still. En statisk webbsida visar samma text och samma bilder för alla, tills någon ändrar koden. Ordet används också om en situation där inget händer.',
    'ja': '「statisk」は、{止|と}まっていて{動|うご}かないことです。{静的|せいてき}なウェブページは、{誰|だれ}かがコードを{書|か}き{換|か}えるまで、{誰|だれ}にでも{同|おな}じ{文章|ぶんしょう}と{画像|がぞう}を{見|み}せます。{何|なに}も{起|お}こらない{状況|じょうきょう}についても{使|つか}います。'})
fix('s.statisk.2', examples=[{'sv': 'Håret står rakt upp av statisk el.', 'ja': '{静電気|せいでんき}で{髪|かみ}が{逆立|さかだ}っています。'}])
fix('s.dynamisk.2', examples=[
    {'sv': 'En dynamisk sida kan visa nya priser varje minut.', 'ja': '{動的|どうてき}なページは、{毎分|まいふん}{新|あたら}しい{値段|ねだん}を{表示|ひょうじ}できます。'},
    {'sv': 'Nyheterna på sidan är dynamiska: de byts hela tiden.', 'ja': 'そのページのニュースは{動的|どうてき}で、いつも{入|い}れ{替|か}わっています。'}],
    explanation={
    'sv': 'En dynamisk webbsida hämtar nytt innehåll medan man använder den, till exempel väder, priser eller nya kommentarer. Motsatsen är en statisk sida, som ser likadan ut tills någon ändrar koden. I vanligt språk betyder dynamisk att någon har mycket energi.',
    'ja': '{動的|どうてき}なウェブページは、{使|つか}っている{間|あいだ}に{天気|てんき}や{値段|ねだん}、{新|あたら}しいコメントなどの{内容|ないよう}を{取|と}り{込|こ}みます。{反対|はんたい}は{静的|せいてき}なページで、{誰|だれ}かがコードを{書|か}き{換|か}えるまで{同|おな}じように{見|み}えます。ふだんの{言葉|ことば}では、「dynamisk」は{人|ひと}が{活動的|かつどうてき}なことを{表|あらわ}します。'})
fix('s.scrolla.1', defSv='Flytta text eller bilder uppåt eller nedåt i en mobil eller en dator, till exempel med fingret.',
    defJa='{指|ゆび}などで、スマホやパソコンの{文字|もじ}や{画像|がぞう}を{上|うえ}や{下|した}へ{動|うご}かす。')
fix('s.laddningstid.2', examples=[
    {'sv': 'Stora bilder gör laddningstiden längre.', 'ja': '{大|おお}きな{画像|がぞう}があると{読|よ}み{込|こ}み{時間|じかん}が{長|なが}くなります。'},
    {'sv': 'Vi måste korta laddningstiden på vår webbplats.', 'ja': '{私|わたし}たちのウェブサイトの{読|よ}み{込|こ}み{時間|じかん}を{短|みじか}くしなければなりません。'}],
    explanation={
    'sv': 'Laddningstiden är de sekunder man väntar innan sidan syns. Är laddningstiden lång lämnar många besökare sidan. Ordet används också om tiden det tar att fylla en mobil eller en bil med el.',
    'ja': '{読|よ}み{込|こ}み{時間|じかん}とは、ページが{表示|ひょうじ}されるまで{待|ま}つ{数秒|すうびょう}のことです。これが{長|なが}いと、{多|おお}くの{訪問者|ほうもんしゃ}はページを{離|はな}れてしまいます。スマホや{車|くるま}に{電気|でんき}をためるのにかかる{時間|じかん}についても{使|つか}われます。'})
fix('s.laddningstid.1', defSv='Den tid det tar att fylla till exempel en mobil eller en bil med el.',
    defJa='スマホや{電気自動車|でんきじどうしゃ}などに{電気|でんき}をためるのにかかる{時間|じかん}。')

reading = ('Sidor som svarar', [
 'En webbsida som bara är byggd med HTML och en stilmall är statisk. Den visar samma text och samma bilder för alla, tills någon ändrar koden. För att sidan ska kunna göra något medan man använder den behövs ett skriptspråk. Det vanligaste skriptspråket på webben är JavaScript, och det körs direkt i webbläsaren.',
 'Med JavaScript blir sidan interaktiv. Den som skriver koden bestämmer vad som ska hända efter en viss händelse. En händelse kan vara att någon klickar på en knapp, skriver en bokstav eller scrollar ner på sidan. När besökaren klickar på ”Visa mer” kan sidan till exempel visa fler bilder utan att hela sidan öppnas på nytt.',
 'En dynamisk sida kan också hämta nytt innehåll medan man tittar, till exempel väder, priser eller kommentarer. På sociala medier kan man blockera en person som skriver elaka kommentarer, så att hen inte längre kan skriva till en.',
 'JavaScript kan också öppna ett popupfönster över sidan. Det kan vara bra för en viktig fråga, men många besökare blir arga när fönster plötsligt dyker upp. Därför stoppar de flesta webbläsare popupfönster som besökaren inte själv har bett om.',
 'Mycket kod har ett pris. Webbläsaren måste hämta och köra all kod, och då blir laddningstiden längre. Om sidan är långsam lämnar många besökare den innan den syns. En bra sida är alltså interaktiv men inte tyngre än den behöver vara.'],
 [ch('q1', 'detail', 'Vad är det vanligaste skriptspråket på webben?', ['JavaScript', 'HTML', 'En stilmall', 'En webbläsare'],
     'Det vanligaste skriptspråket på webben är JavaScript, och det körs direkt i webbläsaren.', 'ウェブでいちばんよく{使|つか}われるスクリプト{言語|げんご}はJavaScriptで、ブラウザの{中|なか}で{直接|ちょくせつ}{動|うご}きます。'),
  tf('q2', 'detail', 'En statisk sida visar olika saker för olika personer.', False,
     'Den visar samma text och samma bilder för alla, tills någon ändrar koden.', '{静的|せいてき}なページは、コードが{変|か}わるまで{誰|だれ}にでも{同|おな}じ{内容|ないよう}を{見|み}せます。'),
  ch('q3', 'usage', 'Vilket av följande är en händelse i koden?', ['Någon klickar på en knapp', 'Sidan har en bakgrundsfärg', 'Texten är svart', 'Webbplatsen har tio sidor'],
     'En händelse kan vara att någon klickar på en knapp, skriver en bokstav eller scrollar ner på sidan.', 'イベントとは、ボタンのクリックや{文字|もじ}の{入力|にゅうりょく}、スクロールなど、{利用者|りようしゃ}がすることです。'),
  tf('q4', 'inference', 'Om en sida har mycket kod kan det ta längre tid innan den syns.', True,
     'Webbläsaren måste hämta och köra all kod, och då blir laddningstiden längre.', 'コードが{多|おお}いと、ブラウザがそれを{読|よ}み{込|こ}んで{実行|じっこう}するので、{読|よ}み{込|こ}み{時間|じかん}が{長|なが}くなります。'),
  ch('q5', 'inference', 'Varför stoppar de flesta webbläsare vissa popupfönster?', ['Många besökare tycker inte om dem', 'De gör sidan statisk', 'De tar bort bilderna', 'De blockerar elaka personer'],
     'Det kan vara bra för en viktig fråga, men många besökare blir arga när fönster plötsligt dyker upp.', '{突然|とつぜん}ウィンドウが{出|で}てくると{腹|はら}を{立|た}てる{訪問者|ほうもんしゃ}が{多|おお}いので、ブラウザは{頼|たの}まれていないポップアップを{止|と}めます。')])
conv = ('Ni pratar om webbsidor och appar som ni använder varje dag.',
 ['Vilken webbsida eller app tycker du är mest interaktiv? Vad kan man göra där?', 'Hur länge kan du vänta på att en sida laddas innan du ger upp?',
  'Vad tycker du om popupfönster? När kan de vara bra?', 'Har du någon gång blockerat en person på nätet? Varför gör man det?'])
gk(135, 'interaktiva-webbsidor', 'Interaktiva webbsidor', 'インタラクティブなウェブページ',
   'Lär dig förklara vad som gör att en webbsida kan svara när man gör något, och vad det kostar i tid när en sida har mycket kod.',
   'ウェブページが{利用者|りようしゃ}の{操作|そうさ}に{反応|はんのう}できるしくみと、コードが{多|おお}いページで{時間|じかん}がかかる{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['webb', 'programmering', 'teknik'])

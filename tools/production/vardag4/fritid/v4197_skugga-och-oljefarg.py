import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.skugga-verb.2', explanation={'sv': 'När man skuggar en teckning gör man den mörkare där ljuset inte når, ofta med sidan av pennan. Då ser en cirkel plötsligt ut som en boll. Man kan också skugga med många tunna streck bredvid varandra.',
  'ja': '{絵|え}に{陰影|いんえい}をつけるときは、{光|ひかり}が{届|とど}かないところを、よく{鉛筆|えんぴつ}の{横|よこ}を{使|つか}って{暗|くら}くします。すると、ただの{円|えん}が{急|きゅう}にボールのように{見|み}えます。{細|ほそ}い{線|せん}をたくさん{並|なら}べて{引|ひ}いて{陰影|いんえい}をつけることもできます。'})

reading = ('Ljus i november', [
 'I november är det mörkt i Stockholm redan klockan fyra. En lördag går Naoko till ett stort konstmuseum för att titta på gamla målningar. Belysningen i salarna är svag, eftersom starkt ljus kan skada gamla färger.',
 'Hon stannar länge framför en tavla där ett enda stearinljus är bildens ljuskälla. Ansiktena runt bordet är ljusa, men resten av rummet är dunkelt. Den starka kontrasten mellan ljus och mörker gör bilden dramatisk.',
 'Hemma vill Naoko prova själv. Hon lägger ett ägg på bordet och tänder en lampa till vänster. Lampan lyser upp ena sidan av ägget. Den andra sidan får en egenskugga, och på bordet ligger en slagskugga. Hon skuggar ägget med pennan, skrafferar bordet och sätter till sist en liten högdager där ljuset är starkast.',
 'På söndagen målar hon ägget i olja. Hon blandar färgen med lite linolja, så att den blir mjukare. Ett ställe blir fel, men det gör inget: oljefärg kan man måla över när den har torkat. Till sist skriver hon sitt namn på baksidan av duken med en vattenfast penna.',
 'Efteråt gör hon rent penslarna med terpentin och öppnar fönstret, eftersom lukten är stark. Hon minns en bok av en känd japansk författare som skrev om skönheten i skuggor. ”Kanske är det därför jag tycker om november”, skriver hon till sin vän Saki.',
 ],
 [
  ch('q1', 'detail', 'Vad använder Naoko terpentin till?', ['Att göra rent penslarna', 'Att blanda färgen', 'Att skriva på duken', 'Att tvätta händerna'],
     'Efteråt gör hon rent penslarna med terpentin och öppnar fönstret, eftersom lukten är stark.', 'ナオコはテレピン{油|ゆ}で{筆|ふで}をきれいにします。においが{強|つよ}いので{窓|まど}を{開|あ}けます。'),
  ch('q2', 'detail', 'Vad är ljuskällan i tavlan som Naoko tittar på?', ['Ett stearinljus', 'Solen', 'En lampa i taket', 'Månen'],
     '… där ett enda stearinljus är bildens ljuskälla.', 'ろうそくが{一本|いっぽん}だけ、{光源|こうげん}になっています。'),
  ch('q3', 'usage', 'Var hamnar slagskuggan när Naoko ritar ägget?', ['På bordet', 'På äggets vänstra sida', 'På lampan', 'I högdagern'],
     'Den andra sidan får en egenskugga, och på bordet ligger en slagskugga.', '{影|かげ}はテーブルの{上|うえ}にできます。'),
  tf('q4', 'detail', 'Lampan står till höger om ägget.', False,
     'Hon lägger ett ägg på bordet och tänder en lampa till vänster.', 'ランプは{卵|たまご}の{左|ひだり}にあります。'),
  tf('q5', 'inference', 'Naoko tycker om den mörka tiden på året.', True,
     '”Kanske är det därför jag tycker om november”, skriver hon …', 'ナオコは11{月|がつ}が{好|す}きだと{書|か}いています。'),
 ])
conv = ('Ni pratar om ljus och mörker, i konst och i vardagen.',
 ['Hur påverkar mörkret på vintern dig?', 'Tycker du om starkt ljus eller dunkel belysning hemma?', 'Har du sett en målning eller ett foto med dramatiskt ljus som du minns?', 'Är skuggor och det dunkla vackra, tycker du?'])
fs = [{'text': 'Den japanska författaren Tanizaki Jun’ichirō skrev 1933 en essä om skönheten i skuggor och halvmörker.', 'source': 'Encyclopædia Britannica, uppslaget ”Tanizaki Jun’ichirō”', 'checked': '2026-11-27', 'recheck': 'aldrig'}, {'text': 'Museer håller belysningen svag i salar med känsliga målningar, eftersom starkt ljus kan bleka färger.', 'source': 'Nationalencyklopedin, uppslaget ”konservering”', 'checked': '2026-11-27', 'recheck': 'aldrig'}]
v4(197, 'skugga-och-oljefarg', 'Skugga och oljefärg', '{陰影|いんえい}と{油絵|あぶらえ}の{具|ぐ}',
   'Lär dig beskriva hur ljus och skugga syns i en bild, hur man skuggar en teckning och hur man arbetar med oljefärg från första penseldrag till rena penslar.',
   '{絵|え}の{中|なか}の{光|ひかり}と{影|かげ}の{見|み}え{方|かた}、デッサンに{陰影|いんえい}をつける{方法|ほうほう}、そして{油絵|あぶらえ}の{具|ぐ}で{描|か}き{始|はじ}めてから{筆|ふで}を{洗|あら}うまでの{作業|さぎょう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['konst', 'måla', 'ljus'], factSources=fs)

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.dialektområde.1', explanation={
    'sv': 'Ett dialektområde ritas som en färgad yta på en karta. Inom området har dialekterna mycket gemensamt, till exempel samma uttal av r. Gränserna är inte skarpa, och de följer inte alltid landskapen. En landsdel är däremot ett sätt att dela in landet på kartan, som inte har med hur man talar att göra.',
    'ja': '{方言区域|ほうげんくいき}は、{地図|ちず}の{上|うえ}に{色|いろ}のついた{範囲|はんい}として{描|えが}かれます。その{区域|くいき}の{中|なか}の{方言|ほうげん}には、たとえば r の{発音|はつおん}が{同|おな}じなど、{共通点|きょうつうてん}が{多|おお}くあります。{境界|きょうかい}ははっきりしておらず、{地方|ちほう}の{境|さかい}と{一致|いっち}するとは{限|かぎ}りません。それに{対|たい}して「landsdel（{地方|ちほう}）」は、{話|はな}し{方|かた}とは{関係|かんけい}なく、{国|くに}を{地図|ちず}の{上|うえ}で{分|わ}ける{区分|くぶん}です。'})
fix('s.skånska.1', explanation={
    'sv': 'Skånska är kanske den dialekt som andra svenskar känner igen lättast. Man skorrar på r, dialekten har många diftonger, och den har påverkats av språket i Danmark, eftersom Skåne hörde till Danmark fram till 1658. Man säger att någon pratar bred skånska om dialekten är mycket tydlig.',
    'ja': 'スコーネ{方言|ほうげん}は、ほかのスウェーデン{人|じん}がいちばん{聞|き}き{分|わ}けやすい{方言|ほうげん}かもしれません。r を{喉|のど}の{奥|おく}で{発音|はつおん}し、{二重母音|にじゅうぼいん}が{多|おお}く、スコーネが1658{年|ねん}までデンマーク{領|りょう}だったため、デンマークの{言葉|ことば}の{影響|えいきょう}を{受|う}けています。{方言|ほうげん}がとても{強|つよ}いときは「bred skånska（{強|つよ}いスコーネ{方言|ほうげん}）」と{言|い}います。'})

reading = ('Skånska, gotländska och norrländska', [
 'Saki har flyttat till Malmö för ett nytt jobb. Första veckan förstår hon nästan ingenting när kollegorna pratar. – Det är skånska, skrattar kollegan Per. Vi skorrar på r och har många diftonger.',
 'Saki köper en bok om svenska dialekter. I boken finns en karta som visar olika dialektområden. Forskarna delar in de svenska dialekterna i sex stora grupper, till exempel norrländska mål och gotländska mål.',
 'Varför är skånskan så speciell? Skåne var en del av Danmark fram till 1658, och danskan har påverkat dialekten. Grannlandet ligger bara några mil bort, på andra sidan Öresund.',
 'Saki läser vidare om andra landsdelar. På Gotland har gotländskan kvar gamla diftonger. I Dalarna finns dalmål som är så olika standardsvenskan att andra svenskar ofta inte förstår dem. I Norrland är avstånden stora, och norrländskan har flera särdrag, till exempel en lugn melodi.',
 'Finlandssvenska talas i Finland, på andra sidan Östersjön, där svenska är ett av två officiella språk. Förr gick gränserna mellan dialekterna ofta vid skogar, berg och sjöar, där människor i olika områden hade lite kontakt med varandra. I dag blir många dialekter mer lika standardsvenskan. Det är en språkförändring som har pågått länge, bland annat på grund av skolan, radion och tv. – Det är som i Japan, tänker Saki. Dialekten i Osaka låter helt annorlunda än dialekten i Tokyo, men alla förstår det gemensamma språket.',
 ], [
  ch('q1', 'detail', 'Vad säger Per om skånskan?', ['Att man skorrar på r och har många diftonger', 'Att den låter som engelska', 'Att den är lätt att förstå', 'Att den bara talas av äldre'],
     'Vi skorrar på r och har många diftonger.', 'r を{喉|のど}の{奥|おく}で{発音|はつおん}し、{二重母音|にじゅうぼいん}が{多|おお}いと{言|い}っています。'),
  ch('q2', 'usage', 'Vad visar kartan i Sakis bok?', ['Var man talar olika dialekter', 'Var de stora städerna ligger', 'Hur man reser i Sverige', 'Var Sakis nya jobb finns'],
     'I boken finns en karta som visar olika dialektområden.', 'その{地図|ちず}は、どこでどんな{方言|ほうげん}が{話|はな}されているか、つまり{方言区域|ほうげんくいき}を{示|しめ}しています。'),
  ch('q3', 'inference', 'Varför har danskan påverkat skånskan?', ['Skåne var en del av Danmark fram till 1658', 'Alla i Skåne lär sig engelska i skolan', 'Skåne ligger på Gotland', 'Många från Danmark flyttade till Norrland'],
     'Skåne var en del av Danmark fram till 1658, och danskan har påverkat dialekten.', 'スコーネは1658{年|ねん}までデンマークの{一部|いちぶ}だったからです。'),
  tf('q4', 'detail', 'Andra svenskar har ofta svårt att förstå dalmål.', True,
     'I Dalarna finns dalmål som är så olika standardsvenskan att andra svenskar ofta inte förstår dem.', 'ダーラナ{方言|ほうげん}はほかのスウェーデン{人|じん}にはわかりにくいことがよくあります。'),
  tf('q5', 'inference', 'Finlandssvenska är ett helt annat språk än svenska.', False,
     'Finlandssvenska talas i Finland, på andra sidan Östersjön, där svenska är ett av två officiella språk.', 'フィンランドのスウェーデン{語|ご}は、スウェーデン{語|ご}の{一種|いっしゅ}です。'),
 ])
conv = ('Ni pratar om dialekter i Sverige och i era hemländer.',
 ['Vilka svenska dialekter har du hört? Vilken är svårast att förstå?', 'Vilka dialektområden finns det i ditt hemland?', 'Talar du själv en dialekt? I vilka situationer?', 'Varför tror du att dialekterna skiljer sig så mycket i olika landsdelar?'])
fd(61, 'svenska-dialektomraden', 'Svenska dialektområden', 'スウェーデンの{方言区域|ほうげんくいき}',
   'Lär dig beskriva de stora svenska dialektområdena, vad som gör några dialekter speciella och varför de skiljer sig åt.',
   'スウェーデンの{大|おお}きな{方言区域|ほうげんくいき}と、いくつかの{方言|ほうげん}の{特徴|とくちょう}、そしてなぜ{違|ちが}いがあるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['språk', 'dialekter'])

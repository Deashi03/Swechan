import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.taktart.1', explanation={'sv': 'Taktarten säger hur slagen i musiken grupperas: i två (musik som man går efter), i tre (vals) eller i fyra (de flesta låtar på radio). Taktarten skrivs som två siffror, till exempel 3/4. Skillnaden mot tempo är att taktarten säger hur många slag det är i varje grupp, medan tempo säger hur snabbt slagen kommer.',
    'ja': '「taktart」は、{音楽|おんがく}の{拍|はく}がどうまとまっているかを{示|しめ}します。{二|ふた}つずつ（{行進|こうしん}するときの{音楽|おんがく}）、{三|みっ}つずつ（ワルツ）、{四|よっ}つずつ（ラジオで{流|なが}れる{曲|きょく}の{大部分|だいぶぶん}）などです。「3/4」のような{二|ふた}つの{数字|すうじ}で{書|か}かれます。「tempo」との{違|ちが}いは、taktart が{一|ひと}まとまりの{拍|はく}の{数|かず}を、tempo が{拍|はく}の{速|はや}さを{表|あらわ}すことです。'})
fix('s.betoning.3', explanation={'sv': 'I musik betyder betoning att vissa slag är starkare än andra, och det är betoningen som gör att man hör vilken takt det är. I musik i tvåtakt är det första av två slag starkt, i en vals det första av tre. Betoning i musik och betoning i tal fungerar likadant: något är starkare än det som finns runt omkring.',
    'ja': '{音楽|おんがく}での「betoning」は、ある{拍|はく}がほかより{強|つよ}いことで、それによって{何拍子|なんびょうし}なのかがわかります。{二拍子|にびょうし}の{音楽|おんがく}では{二拍|にはく}のうち{最初|さいしょ}の{拍|はく}が、ワルツでは{三拍|さんぱく}のうち{最初|さいしょ}の{拍|はく}が{強|つよ}くなります。{音楽|おんがく}のアクセントも{話|はな}し{言葉|ことば}のアクセントも、まわりより{強|つよ}い{部分|ぶぶん}があるという{点|てん}で{同|おな}じです。'})
fix('s.marsch.2', explanation={'sv': 'En marsch är musik med en jämn takt i två, så att många kan gå i samma steg. Man hör ofta marscher när soldaterna går vid Stockholms slott.',
    'ja': '「marsch」は、{大勢|おおぜい}が{同|おな}じ{歩調|ほちょう}で{歩|ある}けるような、{一定|いってい}の{二拍子|にびょうし}の{音楽|おんがく}です。ストックホルム{王宮|おうきゅう}で{兵士|へいし}が{行進|こうしん}するときによく{聞|き}こえます。'})

reading = ('Kenji och metronomen', [
 'Kenji har spelat piano på studieförbundet i tre månader. Han kan flera låtar, men läraren Anna säger att han har ett problem: han har svårt att hålla takten. När låten blir svår spelar han snabbare, och när han är osäker brukar han sakta ner.',
 '– Du behöver en metronom, säger Anna. Hon ställer in den på 80 slag per minut. Det är ett lugnt tempo. – Lyssna på ljudet och stampa med foten på varje slag.',
 'Anna räknar in: ett, två, tre, fyra. Kenji börjar spela. I början kommer han i otakt, men efter några minuter går det bättre. Anna förklarar att låten är i fyrtakt, den vanligaste taktarten i musik på radio. Betoningen ligger på det första slaget i varje takt.',
 'Sedan visar hon en marsch och en vals. Kenji hör skillnaden direkt: marschen går i två, valsen i tre. – I Japan finns det också musik med stora trummor och stark rytm, säger Kenji. Där är trummorna som en metronom för hela publiken.',
 'Efter en månad med metronomen spelar Kenji med de andra i gruppen. När de spelar en gammal rocklåt klappar Anna i takt och skrattar. – Nu svänger det! säger hon. Hemma nynnar Kenji på låten hela kvällen. Han har inte lärt sig låttexten ännu, men refrängen kan han redan.',
 ], [
  ch('q1', 'detail', 'Vilket problem har Kenji enligt läraren?', ['Han har svårt att hålla takten', 'Han kan inga låtar', 'Han spelar för tyst', 'Han kommer alltid för sent'],
     'Kenji har spelat piano på studieförbundet i tre månader. Han kan flera låtar, men läraren Anna säger att han har ett problem: han har svårt att hålla takten.', 'リズムを{保|たも}つのが{苦手|にがて}だということです。'),
  ch('q2', 'detail', 'Vad ska Kenji göra på varje slag från metronomen?', ['Stampa med foten', 'Sjunga en ton', 'Spela en ny låt', 'Räkna högt till tio'],
     '– Lyssna på ljudet och stampa med foten på varje slag.', '{拍|はく}ごとに{足|あし}を{踏|ふ}み{鳴|な}らすように{言|い}われました。'),
  ch('q3', 'usage', 'Vad betyder det att låten är i fyrtakt?', ['Att det är fyra slag i varje takt', 'Att låten är fyra minuter lång', 'Att fyra personer spelar', 'Att låten har fyra verser'],
     'Anna förklarar att låten är i fyrtakt, den vanligaste taktarten i musik på radio.', '{一小節|いちしょうせつ}に{四拍|よんはく}あるという{意味|いみ}です。'),
  tf('q4', 'detail', 'Valsen går i tre.', True,
     'Kenji hör skillnaden direkt: marschen går i två, valsen i tre.', 'ワルツは{三拍子|さんびょうし}です。'),
  tf('q5', 'inference', 'Anna är missnöjd med gruppen i slutet.', False,
     'När de spelar en gammal rocklåt klappar Anna i takt och skrattar. – Nu svänger det! säger hon. Hemma nynnar Kenji på låten hela kvällen. Han har inte lärt sig låttexten ännu, men refrängen kan han redan.', 'アンナは{笑|わら}って「ノリがいい！」と{言|い}っているので、{満足|まんぞく}しています。'),
 ])
conv = ('Ni pratar om takt, tempo och om att spela tillsammans.',
 ['Har du lätt eller svårt att hålla takten när du dansar eller klappar?', 'Tycker du om snabba eller lugna låtar?', 'Har du använt en metronom någon gång?', 'Vilken musik får dig att vilja stampa takten?'])
v3(58, 'takt-och-tempo', 'Takt och tempo', '{拍子|ひょうし}とテンポ',
   'Lär dig tala om musikens takt och tempo: att räkna in, att stampa och klappa i takt, att musik kan svänga och vad en låt består av.',
   '{音楽|おんがく}の{拍子|ひょうし}とテンポについて、カウントを{取|と}ること、{足|あし}を{踏|ふ}み{鳴|な}らしたり{手|て}をたたいたりして{拍子|ひょうし}を{取|と}ること、ノリのいい{音楽|おんがく}、{曲|きょく}の{組|く}み{立|た}てを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])

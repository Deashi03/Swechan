import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.felställning.1', synonyms=[{'senseId': 's.bruten.1', 'relation': 'related'}], defSv='När ett ben som har gått av har flyttat sig, så att delarna inte ligger rätt.',
    defJa='{折|お}れた{骨|ほね}がずれて、{正|ただ}しい{位置|いち}にないこと。',
    explanation={
    'sv': 'Felställning betyder att de två delarna av ett ben som har gått av har flyttat sig från varandra, så att benet ser snett eller konstigt ut. Då måste läkaren dra benet rätt, ibland under en operation, innan man sätter gips. Om man inte rättar till felställningen kan benet läka snett.',
    'ja': '「felställning」は、{折|お}れた{骨|ほね}の{二|ふた}つの{部分|ぶぶん}がずれて、{骨|ほね}が{曲|ま}がったり{変|へん}な{形|かたち}に{見|み}えたりすることです。そのときは、ギプスをする{前|まえ}に、{医師|いし}が{骨|ほね}を{引|ひ}っ{張|ぱ}って{正|ただ}しい{位置|いち}に{戻|もど}します。{手術|しゅじゅつ}をすることもあります。ずれを{直|なお}さないと、{骨|ほね}が{曲|ま}がったまま{治|なお}ることがあります。'},
    usageNote={
    'sv': 'Att ett ben har gått av betyder bara att det har brutits. Vid en felställning har delarna dessutom flyttat sig, och läkaren ser det ofta på en röntgenbild.',
    'ja': '「{骨|ほね}が{折|お}れた」というのは、{折|お}れたことだけを{意味|いみ}します。「felställning」では、さらに{骨|ほね}の{部分|ぶぶん}がずれていて、{医師|いし}はよくレントゲン{写真|しゃしん}でそれを{確認|かくにん}します。'})
fix('s.spjäla.1', explanation={
    'sv': 'Att spjäla betyder att man sätter något stadigt längs en skadad kroppsdel, så att den inte rör sig. Om man tror att ett ben har gått av och man är långt från vården, kan man spjäla det med till exempel en pinne, en tidning eller en kartong och sätta fast den med tejp eller ett band. Det minskar smärtan och skyddar skadan.',
    'ja': '「spjäla」は、けがをした{体|からだ}の{部分|ぶぶん}が{動|うご}かないように、しっかりしたものを{沿|そ}わせて{当|あ}てることです。{骨|ほね}が{折|お}れたと{思|おも}い、{医療機関|いりょうきかん}から{遠|とお}いところにいる{場合|ばあい}は、{棒|ぼう}や{新聞|しんぶん}、{段|だん}ボールなどを{当|あ}てて、テープやひもで{固定|こてい}できます。{痛|いた}みが{和|やわ}らぎ、けがを{守|まも}ることができます。'})
reading = ('Kurs i första hjälpen', [
 'En lördag i juni går Emma och Simon en kurs i första hjälpen. De har en liten son och ett hus vid en sjö. – Små barn kan drunkna i mycket lite vatten, säger läraren. Ha alltid en livboj nära bryggan, och lämna aldrig barnet ensamt vid vattnet.',
 'Sedan visar läraren vad man gör om någon råkar sätta i halsen. – Om personen inte kan hosta, ge fem ryggslag mellan skulderbladen. Om det inte hjälper gör man fem buktryck. Man fortsätter så tills det lossnar. Emma och Simon övar på en docka.',
 'Efter lunch handlar det om sår. Ett stort och djupt sår ska läkaren sy ihop. Ett litet sår tvättar man med vatten och sätter plåster på. – Pilla inte på sårskorpan, säger läraren. Om såret blir rött, varmt och ömt kan det vara infekterat, och då ska man kontakta vården.',
 'Till sist får de lära sig att spjäla en arm med en tidning och en halsduk. – Ser armen sned ut kan det vara en felställning, säger läraren. Då ska man inte försöka dra den rätt själv.',
 'På kvällen säger Simon: – Jag hoppas att vi aldrig behöver göra det här. Men nu vet vi i alla fall vad vi ska göra.',
 ], [
  ch('q1', 'detail', 'Vad ska man ha nära bryggan enligt läraren?', ['En livboj', 'En docka', 'En halsduk', 'En tidning'],
     'Ha alltid en livboj nära bryggan, och lämna aldrig barnet ensamt vid vattnet.', '{桟橋|さんばし}の{近|ちか}くにいつも{救命浮輪|きゅうめいうきわ}を{置|お}いておくように{言|い}っています。'),
  ch('q2', 'usage', 'Vad gör man först om någon inte kan hosta och har något i halsen?', ['Ger fem ryggslag', 'Gör fem buktryck', 'Ger personen vatten', 'Ringer en vän'],
     '– Om personen inte kan hosta, ge fem ryggslag mellan skulderbladen.', 'まず{肩甲骨|けんこうこつ}の{間|あいだ}を5{回|かい}たたきます。'),
  tf('q3', 'detail', 'Alla sår ska läkaren sy ihop.', False,
     'Ett litet sår tvättar man med vatten och sätter plåster på.', '{小|ちい}さな{傷|きず}は{水|みず}で{洗|あら}って{絆創膏|ばんそうこう}を{貼|は}ります。'),
  tf('q4', 'inference', 'Ett rött och varmt sår kan behöva vård.', True,
     'Om såret blir rött, varmt och ömt kan det vara infekterat, och då ska man kontakta vården.', '{赤|あか}く{熱|あつ}くなった{傷|きず}は{化膿|かのう}しているかもしれないので、{医療機関|いりょうきかん}に{連絡|れんらく}します。'),
  ch('q5', 'detail', 'Vad ska man inte göra om armen ser sned ut?', ['Försöka dra den rätt själv', 'Spjäla armen', 'Åka till sjukhuset', 'Ringa vården'],
     'Då ska man inte försöka dra den rätt själv.', '{自分|じぶん}で{骨|ほね}を{引|ひ}っ{張|ぱ}って{直|なお}そうとしてはいけません。'),
 ])
conv = ('Ni pratar om olyckor och om första hjälpen.',
 ['Har du gått en kurs i första hjälpen? Vad lärde du dig?', 'Vad gör du om någon sätter något i halsen?', 'Har du varit med om en olycka vid vatten?', 'Lär man sig första hjälpen i skolan i Japan?'])
v3(259, 'olyckor-sar-och-livraddning', 'Olyckor, sår och livräddning', '{事故|じこ}、{傷|きず}、{救命|きゅうめい}',
   'Lär dig förstå råd om första hjälpen: vad man gör när någon har något i halsen, hur man tar hand om sår och skadade armar och ben och hur man undviker olyckor vid vatten.',
   '{応急手当|おうきゅうてあて}の{助言|じょげん}、つまり{喉|のど}に{物|もの}が{詰|つ}まったときの{対処|たいしょ}、{傷|きず}や{手足|てあし}のけがの{手当|てあ}て、{水辺|みずべ}での{事故|じこ}の{防|ふせ}ぎ{方|かた}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['första hjälpen', 'olyckor', 'hälsa'])

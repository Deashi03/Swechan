import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Floder av is', [
 'En glaciär bildas där det faller mer snö på vintern än det smälter bort på sommaren. Snön som ligger kvar över en sommar blir hård och kornig. Den kallas firn. När nya lager av snö trycker ner firnen år efter år, blir den till slut till fast is.',
 'När isen har blivit tillräckligt tjock och tung, börjar den röra sig nedåt av sin egen vikt. En dalglaciär ligger i en dal mellan bergen och rör sig långsamt genom dalen, som en flod av is. Där isen går över ojämn mark, spricker den. Glaciärsprickorna kan vara flera tiotals meter djupa och dolda under snö, och därför är det farligt att gå på en glaciär utan rep och utan någon som kan vägen.',
 'När en glaciär når havet, bryts stora bitar av is av och faller ner i vattnet. Man säger att glaciären kalvar. Så bildas isberg, till exempel på Grönland och Svalbard.',
 'I Sverige finns ett par hundra små glaciärer i fjällen. Vid Tarfala nära Kebnekaise har glaciologer mätt Storglaciären sedan 1940-talet. Det är en av de längsta mätserierna i världen. Mätningarna visar att avsmältningen har ökat, och att de flesta svenska glaciärer har dragit sig tillbaka och blivit tunnare.',
 'Under den senaste nedisningen täcktes hela Skandinavien av ett istäcke som var upp till tre kilometer tjockt. Den tunga isen tryckte ner jordskorpan. När isen smälte för ungefär tiotusen år sedan, började marken långsamt stiga igen. Vid Höga kusten har landet stigit nästan 300 meter, och det stiger fortfarande med nästan en centimeter om året.'],
 [ch('q1', 'usage', 'Vad är firn?', ['Gammal, hård snö som håller på att bli is', 'En spricka i en glaciär', 'Is som faller ner i havet', 'Vatten under en glaciär'],
     'Snön som ligger kvar över en sommar blir hård och kornig. Den kallas firn.', 'ひと{夏|なつ}を{越|こ}して{残|のこ}った{雪|ゆき}は{固|かた}く、ざらざらになります。それがフィルンです。'),
  tf('q2', 'detail', 'Det är farligt att gå på en glaciär utan rep.', True,
     'Glaciärsprickorna kan vara flera tiotals meter djupa och dolda under snö, och därför är det farligt att gå på en glaciär utan rep och utan någon som kan vägen.', 'クレバスは{何十|なんじゅう}メートルも{深|ふか}く、{雪|ゆき}に{隠|かく}れていることがあるので、ロープなしで{氷河|ひょうが}を{歩|ある}くのは{危険|きけん}です。'),
  ch('q3', 'detail', 'Hur bildas isberg?', ['En glaciär kalvar i havet', 'Havsvattnet fryser', 'Snö faller på havet', 'En sjö fryser till is'],
     'När en glaciär når havet, bryts stora bitar av is av och faller ner i vattnet. Man säger att glaciären kalvar. Så bildas isberg, till exempel på Grönland och Svalbard.', '{氷河|ひょうが}が{海|うみ}に{着|つ}くと、{大|おお}きな{氷|こおり}のかたまりが{割|わ}れて{海|うみ}に{落|お}ち、{氷山|ひょうざん}になります。'),
  ch('q4', 'inference', 'Varför stiger marken vid Höga kusten?', ['Det tunga istäcket har smält bort', 'Det kommer mer snö', 'Glaciärerna växer', 'Havet blir lägre av kyla'],
     'Den tunga isen tryckte ner jordskorpan. När isen smälte för ungefär tiotusen år sedan, började marken långsamt stiga igen.', '{重|おも}い{氷|こおり}が{地殻|ちかく}を{押|お}し{下|さ}げていましたが、{氷|こおり}がとけたので、{土地|とち}がゆっくり{上|あ}がりはじめました。'),
  tf('q5', 'detail', 'De flesta svenska glaciärer har blivit större.', False,
     'Mätningarna visar att avsmältningen har ökat, och att de flesta svenska glaciärer har dragit sig tillbaka och blivit tunnare.', '{測定|そくてい}によると、スウェーデンのほとんどの{氷河|ひょうが}は{後退|こうたい}し、{薄|うす}くなっています。')])
conv = ('Ni pratar om glaciärer och om istiden.',
 ['Har du sett en glaciär? Var?', 'Finns det glaciärer i Japan?',
  'Vad tror du händer med glaciärerna om hundra år?', 'Hur kan man se spår av istiden i landskapet där du bor?'])
fd(504, 'glaciarer', 'Glaciärer', '{氷河|ひょうが}',
   'Lär dig förklara hur en glaciär bildas och rör sig, vad som händer när den smälter och hur istiden har format Sverige.',
   '{氷河|ひょうが}がどのようにでき、どう{動|うご}くか、とけるときに{何|なに}が{起|お}きるか、そして{氷河期|ひょうがき}がスウェーデンの{地形|ちけい}をどうつくったかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['geografi', 'glaciärer'])

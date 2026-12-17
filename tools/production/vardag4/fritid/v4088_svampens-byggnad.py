import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Titta noga på svampen', [
 'Hanna går en kurs om svamp. Läraren håller upp en svamp. – Det vi kallar svamp är egentligen svampens fruktkropp, säger hon. Den har en hatt och en fot. Nu ska vi titta på kännetecknen, ett i taget.',
 'Först tittar de på hatten. Hos unga svampar är hatten ofta välvd, men kantarellen är trattformad. Vissa svampar har en slemmig hatt när det har regnat.',
 'Sedan vänder de på svampen och tittar på hattens undersida. En skivling har tunna lameller där. En sopp har i stället rör, som ser ut som små hål. Och den bleka taggsvampen har små taggar.',
 'På foten kan det sitta en ring. Längst ner på foten har många flugsvampar en strumpa. – Därför ska man alltid ta upp hela svampen, säger läraren. Annars ser man inte strumpan.',
 'Till sist skär läraren en sopp mitt itu. Efter några sekunder börjar köttet blåna. Hanna bryter en riska, och vit mjölksaft kommer ut. – Nu förstår jag varför man måste titta så noga, säger hon.'],
 [ch('q1', 'detail', 'Vad är det vi i vardagen kallar svamp?', ['Svampens fruktkropp', 'Svampens rötter', 'Bara hatten', 'Ett slags växt med blad'],
     'Det vi kallar svamp är egentligen svampens fruktkropp.', 'ふだん「きのこ」と{呼|よ}んでいるのは{子実体|しじつたい}です。'),
  ch('q2', 'detail', 'Vad har en sopp under hatten?', ['Rör', 'Lameller', 'Taggar', 'En strumpa'],
     'En sopp har i stället rör, som ser ut som små hål.', 'イグチの{傘|かさ}の{裏|うら}には{管孔|かんこう}があります。'),
  ch('q3', 'inference', 'Varför ska man ta upp hela svampen?', ['För att se om den har en strumpa', 'För att den ska växa igen', 'För att den blir godare', 'För att hatten är giftig'],
     'Därför ska man alltid ta upp hela svampen, säger läraren. Annars ser man inte strumpan.', 'つぼがあるかどうかを{見|み}るためです。'),
  tf('q4', 'usage', 'Kantarellens hatt är välvd som en boll.', False,
     'Hos unga svampar är hatten ofta välvd, men kantarellen är trattformad.', 'アンズタケの{傘|かさ}はじょうご{形|がた}です。'),
  tf('q5', 'detail', 'Köttet i soppen blev blått när läraren skar i den.', True,
     'Efter några sekunder börjar köttet blåna.', '{数秒後|すうびょうご}に{肉|にく}が{青|あお}くなり{始|はじ}めました。')])
conv = ('Ni pratar om hur en svamp ser ut och hur man kan känna igen olika svampar.',
 ['Vilka delar har en svamp?', 'Vilka kännetecken skulle du titta på först?', 'Har du sett en svamp som blånar eller ger mjölksaft?', 'Tycker du att det är lätt eller svårt att skilja svampar åt?'])
v4(88, 'svampens-byggnad', 'Svampens byggnad', 'きのこの{体|からだ}のつくり',
   'Lär dig vad de olika delarna av en svamp heter och vilka kännetecken man tittar på när man vill ta reda på vilken svamp man har hittat.',
   'きのこの{各部分|かくぶぶん}の{名前|なまえ}と、{見|み}つけたきのこが{何|なん}であるかを{調|しら}べるときに{見|み}る{特徴|とくちょう}を{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'svampar'],
   factSources=[('Skivlingar har lameller under hatten, soppar har rör och taggsvampar har taggar.', 'Nationalencyklopedin, ”svampar”', 'aldrig'), ('Flugsvampar (Amanita) har ofta ring och strumpa (volva) på foten; strumpan sitter ofta dold i marken.', 'Nationalencyklopedin, ”flugsvampar”; Giftinformationscentralen, ”Svampar – giftiga och ätliga” (broschyr)', 'aldrig'), ('Flera soppar blånar när köttet skärs eller trycks; riskor (Lactarius) avger mjölksaft.', 'Nationalencyklopedin, ”soppar”, ”riskor”', 'aldrig')])

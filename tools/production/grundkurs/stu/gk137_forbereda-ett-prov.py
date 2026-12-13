import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.nöta-in.1', explanation={
 'sv': 'Att nöta in något betyder att man övar på det väldigt många gånger, ofta på ett lite tråkigt sätt, tills det sitter. Man kan till exempel nöta in nya ord, regler eller rörelser i en sport.',
 'ja': '「nöta in」は、{身|み}につくまで、たいていは{少|すこ}し{退屈|たいくつ}なやり{方|かた}で、{何度|なんど}も{何度|なんど}も{練習|れんしゅう}することです。{新|あたら}しい{単語|たんご}やルール、スポーツの{動|うご}きなどを「nöta in」します。'})
fix('s.fräscha-upp.2', defSv='Göra något fint och nytt igen, till exempel ett rum.')
reading = ('Maja förbereder sig', [
 'Om två veckor har Maja prov i engelska. Förra gången var hon dåligt förberedd. Hon hade läst för lite, och på provet kom hon inte ihåg något. Den här gången vill hon börja i tid.',
 'Först frågar hon läraren vad som ingår i provet. Läraren har en genomgång av de viktigaste delarna och delar ut ett övningsprov. Maja gör övningsprovet hemma under tidspress, med en klocka på bordet, så att det känns som ett riktigt prov.',
 'Övningsprovet visar att hon har några kunskapsluckor. Hon kan grammatiken ganska bra, men många glosor från början av kursen har hon glömt. Hon kunde dem förut, så hon behöver bara fräscha upp dem.',
 'Maja pluggar med sin vän Elin. De förhör varandra på glosorna, tio ord i taget. De ord som Maja inte kan skriver hon på en lapp. Hon nöter in dem varje dag, tills hon kan dem utan att tänka.',
 'Kvällen före provet stänger hon boken klockan nio och lägger sig. På morgonen känner hon sig lugn. Hon vet vad som ingår, hon har övat under tidspress och hon kan sina glosor. Nu är hon förberedd.'],
 [ch('q1', 'detail', 'Vad gör läraren före provet?', ['Har en genomgång och delar ut ett övningsprov', 'Ger Maja ett högt betyg', 'Visar svaren på provet', 'Säger att provet är lätt'],
     'Läraren har en genomgång av de viktigaste delarna och delar ut ett övningsprov.', '{先生|せんせい}は{大切|たいせつ}な{部分|ぶぶん}を{説明|せつめい}し、{模擬試験|もぎしけん}を{配|くば}ります。'),
  tf('q2', 'inference', 'Maja har en klocka på bordet för att övningsprovet ska likna ett riktigt prov.', True,
     'Maja gör övningsprovet hemma under tidspress, med en klocka på bordet, så att det känns som ett riktigt prov.', '{本番|ほんばん}の{試験|しけん}のように{感|かん}じられるよう、{時計|とけい}を{置|お}いて{時間|じかん}を{計|はか}ります。'),
  ch('q3', 'usage', 'Varför räcker det att Maja fräschar upp de gamla glosorna?', ['Hon har kunnat dem förut', 'Hon har aldrig sett dem', 'De ingår inte i provet', 'Elin kan dem åt henne'],
     'Hon kunde dem förut, så hon behöver bara fräscha upp dem.', '{前|まえ}は{覚|おぼ}えていた{単語|たんご}なので、おさらいするだけでいいのです。'),
  tf('q4', 'detail', 'Maja och Elin förhör varandra på alla glosor på en gång.', False,
     'De förhör varandra på glosorna, tio ord i taget.', '{二人|ふたり}は{単語|たんご}を10{個|こ}ずつ{問題|もんだい}にして{出|だ}し{合|あ}います。'),
  ch('q5', 'usage', 'Vad gör Maja med de ord som hon inte kan?', ['Hon nöter in dem varje dag', 'Hon hoppar över dem', 'Hon ger dem till Elin', 'Hon frågar läraren om dem'],
     'Hon nöter in dem varje dag, tills hon kan dem utan att tänka.', '{考|かんが}えなくても{言|い}えるようになるまで、{毎日|まいにち}くり{返|かえ}して{覚|おぼ}えます。')])
conv = ('Ni pratar om hur ni förbereder er inför ett prov.',
 ['Hur tar du reda på vad som ingår i ett prov?', 'Brukar du göra övningsprov? Hjälper det?',
  'Vem förhör dig på glosor, och hur gör ni?', 'Hur känns det att skriva ett prov under tidspress?'])
gk(137, 'forbereda-ett-prov', 'Förbereda ett prov', '{試験|しけん}の{準備|じゅんび}をする',
   'Lär dig ord för att förbereda dig inför ett prov: hur du tar reda på vad som kommer, hittar det du inte kan och övar tills du kan det.',
   '{試験|しけん}の{準備|じゅんび}に{使|つか}う{言葉|ことば}を{学|まな}びます。{何|なに}が{出|で}るかを{調|しら}べ、わからないところを{見|み}つけ、できるようになるまで{練習|れんしゅう}する{方法|ほうほう}がわかります。',
   'B1', reading, conv, tags=['utbildning', 'studieteknik', 'prov'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('En dag med en influencer', [
 'Ida är tjugofem år och arbetar som influencer. Hon kallar sig hellre innehållsskapare. På sin kanal lägger hon ut en vlogg tre gånger i veckan, där hon lagar mat och tränar.',
 'Kanalen har över hundra tusen prenumeranter. Hennes publik är mest unga kvinnor. Vissa filmer får en miljon visningar. När en känd sångare delade en av hennes filmer fick den en enorm räckvidd.',
 'Varje dag skriver Ida också ett inlägg, ofta med en selfie från köket. På söndagar direktsänder hon och svarar på frågor från sina följare. Hon har blivit en kändis, och många unga ser henne som en förebild.',
 '– Jag vill inspirera andra att laga nyttig mat, säger hon. Men Ida vet också att sociala medier kan visa ett liv som ingen kan leva i verkligheten. Därför visar hon ibland en stökig lägenhet eller en dag när hon är trött.',
 'Hon läser alltid användarvillkoren innan hon börjar använda en ny app, för hon vill veta vad företaget får göra med hennes bilder. – Om man vill vara trovärdig måste man vara ärlig, säger Ida. Det gäller både mot publiken och mot sig själv.'],
 [ch('q1', 'detail', 'Hur ofta lägger Ida ut en vlogg?', ['Tre gånger i veckan', 'Varje dag', 'En gång i månaden', 'Bara på söndagar'],
     'På sin kanal lägger hon ut en vlogg tre gånger i veckan, där hon lagar mat och tränar.', '{週|しゅう}に3{回|かい}、ブイログを{投稿|とうこう}しています。'),
  ch('q2', 'inference', 'Varför fick en av filmerna en enorm räckvidd?', ['En känd sångare delade den.', 'Den var mycket lång.', 'Ida betalade för den.', 'Den handlade om en kändis.'],
     'När en känd sångare delade en av hennes filmer fick den en enorm räckvidd.', '{有名|ゆうめい}な{歌手|かしゅ}がシェアしたので、{多|おお}くの{人|ひと}に{届|とど}きました。'),
  tf('q3', 'detail', 'Ida svarar på frågor från följarna när hon direktsänder.', True,
     'På söndagar direktsänder hon och svarar på frågor från sina följare.', '{日曜日|にちようび}に{生配信|なまはいしん}をして、フォロワーの{質問|しつもん}に{答|こた}えます。'),
  ch('q4', 'inference', 'Varför visar Ida ibland en stökig lägenhet?', ['Hon vill inte visa ett liv som ingen kan leva.', 'Hon har inte tid att städa.', 'Hennes följare vill se smuts.', 'Hon ska flytta snart.'],
     'Men Ida vet också att sociala medier kan visa ett liv som ingen kan leva i verkligheten.', 'SNSが{現実|げんじつ}にはありえない{生活|せいかつ}を{見|み}せてしまうことを、イーダは{知|し}っているからです。'),
  ch('q5', 'usage', 'Varför läser Ida användarvillkoren?', ['Hon vill veta vad företaget får göra med hennes bilder.', 'Hon tycker att de är roliga.', 'Hon måste läsa dem i skolan.', 'Hon vill skriva egna villkor.'],
     'Hon läser alltid användarvillkoren innan hon börjar använda en ny app, för hon vill veta vad företaget får göra med hennes bilder.', '{会社|かいしゃ}が{自分|じぶん}の{写真|しゃしん}をどう{使|つか}ってよいのかを{知|し}りたいからです。')])
conv = ('Ni pratar om influencer, kändisar och förebilder på nätet.',
 ['Följer du någon influencer eller kanal? Vad handlar den om?', 'Kan en influencer vara en bra förebild? Varför eller varför inte?',
  'Vad gör en innehållsskapare trovärdig?', 'Läser du användarvillkoren innan du börjar använda en app?'])
v3(13, 'influencers-och-publik', 'Influencers och publik', 'インフルエンサーと{視聴者|しちょうしゃ}',
   'Lär dig prata om dem som gör filmer och inlägg på nätet, om hur många som ser dem och om vad de betyder för unga.',
   'ネットで{動画|どうが}や{投稿|とうこう}を{作|つく}る{人|ひと}たち、それを{見|み}る{人|ひと}の{数|かず}、そして{若者|わかもの}にとってのその{人|ひと}たちの{意味|いみ}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'sociala medier', 'internet'])

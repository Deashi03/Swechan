import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.innehållsförteckning.1',
 defSv='En lista på en vara med allt som finns i den.',
 defJa='{商品|しょうひん}に{書|か}いてある、{中|なか}に{入|はい}っているもの{全部|ぜんぶ}のリスト。')
fix('s.bläddra.1', examples=[{'sv': 'Hon bläddrar i boken.', 'ja': '{彼女|かのじょ}は{本|ほん}のページをめくっています。'}])
reading = ('Tre sätt att läsa', [
 'Läsförståelse handlar om hur bra man förstår det man läser. Den blir bättre om man har förförståelse, alltså vet något om ämnet innan man börjar. Därför är det klokt att först tänka på vad man redan vet.',
 'Innan man läser en bok kan man titta i innehållsförteckningen och bläddra lite. Då ser man vad boken handlar om och var de viktiga delarna finns. I en artikel läser man först rubriken och ingressen, det korta stycket under rubriken. Bildtexten under en bild säger ofta också något viktigt.',
 'Sedan kan man välja hur man läser. Om man vill få en snabb bild av hela texten kan man skumläsa. Man läser då snabbt och tittar bara efter det viktigaste, till exempel den första meningen i varje stycke.',
 'Om man letar efter en viss uppgift, till exempel ett datum eller ett namn, kan man sökläsa. Man låter blicken gå snabbt över texten och läser inte resten.',
 'Den viktigaste delen av en text måste man ofta närläsa. Då läser man långsamt och noga, kanske flera gånger, och stannar vid svåra ord.'],
 [ch('q1', 'detail', 'Var står ingressen?', ['Under rubriken', 'Under en bild', 'Sist i boken', 'I innehållsförteckningen'],
     'I en artikel läser man först rubriken och ingressen, det korta stycket under rubriken.', 'リード{文|ぶん}は{見出|みだ}しの{下|した}にある{短|みじか}い{段落|だんらく}です。'),
  ch('q2', 'usage', 'Du vill hitta ett datum i en lång text. Hur läser du?', ['Du sökläser', 'Du närläser', 'Du skumläser', 'Du bläddrar i en annan bok'],
     'Om man letar efter en viss uppgift, till exempel ett datum eller ett namn, kan man sökläsa.', '{決|き}まった{情報|じょうほう}を{探|さが}すときは「sökläsa（{探|さが}し{読|よ}み）」をします。'),
  tf('q3', 'detail', 'När man skumläser läser man varje ord noga.', False,
     'Man läser då snabbt och tittar bara efter det viktigaste, till exempel den första meningen i varje stycke.', '「skumläsa」では{速|はや}く{読|よ}み、{大切|たいせつ}なところだけを{見|み}ます。'),
  tf('q4', 'inference', 'Den som redan vet mycket om ett ämne har ofta lättare att förstå en text om det.', True,
     'Den blir bättre om man har förförståelse, alltså vet något om ämnet innan man börjar.', '{予備知識|よびちしき}があると{読解力|どっかいりょく}が{上|あ}がるので、{理解|りかい}しやすくなります。'),
  ch('q5', 'usage', 'Vad heter den korta texten under en bild?', ['Bildtext', 'Rubrik', 'Ingress', 'Innehållsförteckning'],
     'Bildtexten under en bild säger ofta också något viktigt.', '{写真|しゃしん}の{下|した}の{短|みじか}い{文|ぶん}は「bildtext（キャプション）」です。')])
conv = ('Ni pratar om hur ni läser olika texter.',
 ['Hur läser du en tidning: skumläser du eller närläser du?', 'Vilka texter måste du närläsa i dina studier?',
  'Hur kan man få förförståelse innan man läser en svår text?', 'Vad gör du när du inte förstår en mening på svenska?'])
gk(118, 'att-lasa-pa-olika-satt', 'Att läsa på olika sätt', 'いろいろな{読|よ}み{方|かた}',
   'Lär dig hur man förbereder sig innan man läser och hur man väljer att läsa snabbt, leta efter något särskilt eller läsa långsamt och noga.',
   '{読|よ}む{前|まえ}の{準備|じゅんび}のしかたと、ざっと{読|よ}む、{特定|とくてい}のことを{探|さが}す、ゆっくりていねいに{読|よ}むといった{読|よ}み{方|かた}の{選|えら}び{方|かた}を{学|まな}びます。',
   'B2', reading, conv, tags=['utbildning', 'studieteknik', 'läsning'])

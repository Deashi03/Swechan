import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.spår-av.1', explanation={'sv': '”Kan innehålla spår av nötter” står på varor som har gjorts nära nötter. För den som blir sjuk av nötter är det viktigt att läsa det.',
 'ja': '「Kan innehålla spår av nötter（ナッツが{微量|びりょう}に{含|ふく}まれている{可能性|かのうせい}があります）」は、ナッツの{近|ちか}くで{作|つく}られた{商品|しょうひん}に{書|か}いてあります。ナッツで{具合|ぐあい}が{悪|わる}くなる{人|ひと}には、{読|よ}むことが{大切|たいせつ}です。'})

reading = ('Framför hyllan med yoghurt', [
 'Omar står i mataffären med en lång inköpslista. Hans fru har bett honom köpa yoghurt, flingor och kakor till barnens kalas.',
 'Framför hyllan med yoghurt blir han förvirrad. Det finns så många varianter: smaksatt med jordgubbar, smaksatt med vanilj, naturell, mager och fet. Han väljer en stor naturell yoghurt. Den kan barnen själva äta med sylt.',
 'Sedan går han till flingorna. Det dyra märket finns i en liten förpackning. Butikens eget märke finns i storpack och kostar mindre per kilo. – Det tar jag, tänker Omar.',
 'Hans dotter vill inte ha för mycket socker, så han letar efter osötade flingor. Han läser innehållsförteckningen. Där står det havre, råg och salt, men inget socker och inga tillsatser.',
 'Det svåraste är kakorna. Ett av barnen som kommer på kalaset blir sjuk av nötter. Omar vänder på paketet. ”Kan innehålla spår av nötter”, står det med små bokstäver.',
 'Han ställer tillbaka paketet och hittar andra kakor, som inte har gjorts nära nötter. Nu är han nöjd.',
 ], [
  ch('q1', 'detail', 'Vilken yoghurt väljer Omar?', ['Naturell', 'Smaksatt med jordgubbar', 'Smaksatt med vanilj', 'Ingen alls'],
     'Han väljer en stor naturell yoghurt.', 'オマルは{大|おお}きなプレーンヨーグルトを{選|えら}びます。'),
  tf('q2', 'detail', 'Butikens eget märke är dyrare per kilo.', False,
     'Butikens eget märke finns i storpack och kostar mindre per kilo.', 'プライベートブランドは{大容量|だいようりょう}パックで、キロあたりが{安|やす}いです。'),
  ch('q3', 'usage', 'Varför läser Omar innehållsförteckningen?', ['För att se vad som finns i flingorna', 'För att se priset', 'För att se vilket märke det är', 'För att se när affären stänger'],
     'Han läser innehållsförteckningen.', '{原材料|げんざいりょう}{表示|ひょうじ}を{読|よ}んで、シリアルに{何|なに}が{入|はい}っているかを{確|たし}かめます。'),
  tf('q4', 'detail', 'Flingorna har inga tillsatser.', True,
     'Där står det havre, råg och salt, men inget socker och inga tillsatser.', 'シリアルには{砂糖|さとう}も{添加物|てんかぶつ}も{入|はい}っていません。'),
  ch('q5', 'inference', 'Varför ställer Omar tillbaka kakorna?', ['De kan innehålla lite nötter.', 'De är för dyra.', 'De är för söta.', 'De är för små.'],
     '”Kan innehålla spår av nötter”, står det med små bokstäver.', 'ナッツが{微量|びりょう}に{含|ふく}まれているかもしれないので、ナッツで{具合|ぐあい}が{悪|わる}くなる{子|こ}のために{棚|たな}に{戻|もど}します。'),
 ])
conv = ('Ni pratar om att välja varor i mataffären.',
 ['Brukar du köpa butikens eget märke eller kända märken?', 'Läser du innehållsförteckningen när du handlar?', 'Tycker du om smaksatt eller naturell yoghurt?', 'Vad skiljer en mataffär i Japan från en i Sverige?'])
v2(131, 'lasa-pa-forpackningen', 'Läsa på förpackningen', 'パッケージの{表示|ひょうじ}を{読|よ}む',
   'Lär dig välja mellan olika varor i affären och förstå vad som står på förpackningen, till exempel om socker och nötter.',
   'お{店|みせ}でいろいろな{商品|しょうひん}から{選|えら}び、{砂糖|さとう}やナッツのことなど、パッケージに{書|か}いてあることを{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['handla', 'mat'])

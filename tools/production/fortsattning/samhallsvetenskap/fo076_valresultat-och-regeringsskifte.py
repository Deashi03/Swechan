import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.valresultat.1', examples=[
    {'sv': 'Valresultatet var klart först sent på natten.', 'ja': '{選挙結果|せんきょけっか}が{確定|かくてい}したのは{夜遅|よるおそ}くになってからでした。'}])
fix('s.erkänna-sig-besegrad.1', examples=[
    {'sv': 'Kandidaten erkände sig besegrad sent på natten.', 'ja': 'その{候補者|こうほしゃ}は{深夜|しんや}に{敗北|はいぼく}を{認|みと}めました。'},
    {'sv': 'Han ville länge inte erkänna sig besegrad.', 'ja': '{彼|かれ}は{長|なが}い{間|あいだ}、{敗北|はいぼく}を{認|みと}めようとしませんでした。'}])
reading = ('Att läsa ett valresultat', [
 'Ett valresultat visar hur väljarna har röstat. Det viktigaste måttet är röstandelen, alltså hur stor del av alla röster ett parti har fått. Röstandelen bestämmer sedan hur många mandat partiet får i riksdagen.',
 'Ett parti som ökar sin röstandel mycket talar gärna om en valseger, även om det inte blir störst. På samma sätt kan ett stort parti göra en valförlust om det tappar många röster. Orden valseger och valförlust handlar alltså ofta om jämförelsen med förra valet.',
 'På valnatten följer partierna rösträkningen på sina valvakor. När siffrorna kommer in jublar en del, medan andra blir tysta. Sent på natten brukar ledaren för den sida som har förlorat erkänna sig besegrad och tacka sina väljare.',
 'Om den sittande regeringen inte längre har stöd i riksdagen blir det ett regeringsskifte. Ordet maktskifte är bredare och kan gälla makt i en kommun, ett företag eller en förening. Att ett maktskifte sker lugnt efter ett val är inte självklart i alla länder.',
 'Ett resultat är inte alltid det sista ordet. År 1955 röstade Sverige i en folkomröstning om högertrafik. Över 80 procent röstade nej. Ändå beslutade riksdagen några år senare att landet skulle byta, och 1967 gick Sverige över till högertrafik. Folkomröstningen var nämligen bara rådgivande.'],
 [ch('q1', 'detail', 'Vad bestämmer hur många mandat ett parti får?', ['Röstandelen', 'Valvakan', 'Partiledaren', 'Förra valet'],
     'Röstandelen bestämmer sedan hur många mandat partiet får i riksdagen.', '{得票率|とくひょうりつ}によって、{国会|こっかい}での{議席数|ぎせきすう}が{決|き}まります。'),
  tf('q2', 'inference', 'Ett parti kan tala om valseger utan att bli störst.', True,
     'Ett parti som ökar sin röstandel mycket talar gärna om en valseger, även om det inte blir störst.', '{大|おお}きく{票|ひょう}を{伸|の}ばせば、{第一党|だいいっとう}でなくても「{勝利|しょうり}」と{言|い}います。'),
  ch('q3', 'usage', 'Vad gör ledaren för den sida som har förlorat?', ['Erkänner sig besegrad', 'Jublar högt', 'Firar en valseger', 'Räknar rösterna igen'],
     'Sent på natten brukar ledaren för den sida som har förlorat erkänna sig besegrad och tacka sina väljare.', '{負|ま}けた{側|がわ}のリーダーは{敗北|はいぼく}を{認|みと}め、{有権者|ゆうけんしゃ}に{感謝|かんしゃ}します。'),
  tf('q4', 'usage', 'Ordet maktskifte kan bara användas om regeringen.', False,
     'Ordet maktskifte är bredare och kan gälla makt i en kommun, ett företag eller en förening.', '「maktskifte」は{市町村|しちょうそん}や{会社|かいしゃ}、{協会|きょうかい}の{権力|けんりょく}にも{使|つか}えます。'),
  ch('q5', 'inference', 'Varför kunde Sverige byta till högertrafik trots att de flesta röstade nej?', ['Folkomröstningen var bara rådgivande', 'Rösterna räknades fel', 'Ingen röstade i folkomröstningen', 'Regeringen hade gjort en valförlust'],
     'Folkomröstningen var nämligen bara rådgivande.', '{国民投票|こくみんとうひょう}は{助言|じょげん}としての{意味|いみ}しかなかったので、{国会|こっかい}は{別|べつ}の{決定|けってい}ができました。')])
conv = ('Ni tittar tillsammans på valresultatet i ett val och pratar om vad det betyder.',
 ['Hur brukar valnatten se ut i ditt land?', 'Vad tycker du att en ledare ska säga när hon eller han erkänner sig besegrad?',
  'Är det rätt att riksdagen beslutar mot en folkomröstning? Varför eller varför inte?', 'Vad behövs för att ett maktskifte ska ske lugnt?'])
fo(76, 'valresultat-och-regeringsskifte', 'Valresultat och regeringsskifte', '{選挙結果|せんきょけっか}と{政権交代|せいけんこうたい}',
   'Lär dig läsa och diskutera ett valresultat och förklara vad som händer när makten byter händer.',
   '{選挙結果|せんきょけっか}を{読|よ}んで{話|はな}し{合|あ}い、{権力|けんりょく}が{交代|こうたい}するときに{何|なに}が{起|お}きるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'val'],
   factSources=[('Folkomröstningen om högertrafik 1955 gav över 80 procent nej; Sverige bytte till högertrafik 1967.', 'Nationalencyklopedin, högertrafikomläggningen', 'aldrig')])

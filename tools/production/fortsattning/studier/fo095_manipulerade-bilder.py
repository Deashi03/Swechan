import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.konspirationsteori.1', examples=[
    {'sv': 'Han tror på en konspirationsteori om resan till månen.', 'ja': '{彼|かれ}は{月|つき}への{飛行|ひこう}についての{陰謀論|いんぼうろん}を{信|しん}じています。'},
    {'sv': 'Konspirationsteorier sprids ofta snabbt på nätet.', 'ja': '{陰謀論|いんぼうろん}はネットでよく{速|はや}く{広|ひろ}まります。'}])
fix('s.beskära.2', examples=[
    {'sv': 'Vi beskär träden i trädgården i februari.', 'ja': '{私|わたし}たちは2{月|がつ}に{庭|にわ}の{木|き}を{剪定|せんてい}します。'},
    {'sv': 'Det gamla trädet beskars hårt förra året.', 'ja': 'その{古|ふる}い{木|き}は、{去年|きょねん}{強|つよ}く{剪定|せんてい}されました。'}])
fix('s.ai-genererad.1', explanation={
    'sv': 'En AI-genererad bild eller text är gjord av ett datorprogram som har lärt sig av mycket stora mängder bilder och texter. Man skriver vad man vill ha, och datorn gör bilden. AI-genererade bilder kan se mycket verkliga ut. Ibland syns det på detaljer, till exempel händer med för många fingrar.',
    'ja': '「AI-genererad」な{画像|がぞう}や{文章|ぶんしょう}は、{大量|たいりょう}の{画像|がぞう}や{文章|ぶんしょう}から{学習|がくしゅう}したコンピュータープログラム（{人工知能|じんこうちのう}）が{作|つく}ったものです。ほしいものを{書|か}くと、コンピューターが{画像|がぞう}を{作|つく}ります。とても{本物|ほんもの}らしく{見|み}えることがありますが、{指|ゆび}が{多|おお}すぎる{手|て}など、{細|こま}かいところでわかることもあります。'})
reading = ('Bilder som ljuger', [
 'Förr sa man att en bild inte kan ljuga. Det är en myt. En bild kan manipuleras på många sätt, till exempel genom att någon tar bort en person eller lägger till något som inte fanns där. Ett fotomontage sätter ihop delar från olika foton till en ny bild. Ofta syns det på detaljerna: ljuset och skuggorna passar inte ihop.',
 'Även en äkta bild kan vilseleda. Om man beskär en bild, kan något viktigt försvinna vid kanten. En bild kan också vara ryckt ur sitt sammanhang. Den är verklig, men den kommer från en annan plats eller en annan tid än texten säger.',
 'I dag är det dessutom lätt att göra AI-genererade bilder som ser helt verkliga ut. En deepfake är en film där en känd person säger eller gör något som hen aldrig har gjort. Sådana filmer kan användas för att skada en person eller för att sprida desinformation.',
 'Manipulerade bilder används ofta för att stödja en konspirationsteori, alltså tanken att en hemlig grupp i smyg styr något viktigt. Den som tror på teorin ser ofta alla fakta som talar emot den som en del av planen. Därför är det svårt att motbevisa den, även när det finns starka belägg.',
 'Ett enkelt sätt att kontrollera en bild är att göra en omvänd bildsökning. Då söker man med själva bilden i stället för med ord, och ser var den har funnits tidigare. Om samma bild fanns på nätet för tio år sedan, kan den inte vara från i går.'],
 [ch('q1', 'detail', 'Vad kan en omvänd bildsökning visa?', ['Var bilden har funnits tidigare', 'Vem som har tagit bilden', 'Hur mycket bilden kostar', 'Om bilden är beskuren'],
     'Då söker man med själva bilden i stället för med ord, och ser var den har funnits tidigare.', '{言葉|ことば}ではなく{画像|がぞう}そのもので{検索|けんさく}して、それが{以前|いぜん}どこにあったかを{調|しら}べられます。'),
  tf('q2', 'detail', 'En bild som är ryckt ur sitt sammanhang kan vara äkta.', True,
     'Den är verklig, men den kommer från en annan plats eller en annan tid än texten säger.', '{写真|しゃしん}そのものは{本物|ほんもの}でも、{説明|せつめい}とは{違|ちが}う{場所|ばしょ}や{時代|じだい}のものであることがあります。'),
  ch('q3', 'usage', 'Vilket ord passar? En bild som är gjord av delar från flera foton är ett …', ['fotomontage', 'sammanhang', 'belägg', 'ljus'],
     'Ett fotomontage sätter ihop delar från olika foton till en ny bild.', 'いくつかの{写真|しゃしん}の{一部|いちぶ}を{組|く}み{合|あ}わせた{画像|がぞう}は「fotomontage（{合成写真|ごうせいしゃしん}）」です。'),
  tf('q4', 'inference', 'Det är lätt att motbevisa en konspirationsteori för den som tror på den.', False,
     'Därför är det svårt att motbevisa den, även när det finns starka belägg.', '{陰謀論|いんぼうろん}を{信|しん}じる{人|ひと}は{反対|はんたい}の{事実|じじつ}も{計画|けいかく}の{一部|いちぶ}だと{考|かんが}えるので、{反証|はんしょう}するのは{難|むずか}しいのです。'),
  ch('q5', 'inference', 'Varför kan en beskuren bild vilseleda?', ['Något viktigt kan försvinna vid kanten', 'Den är alltid AI-genererad', 'Den är alltid ett fotomontage', 'Den är alltid från i går'],
     'Om man beskär en bild, kan något viktigt försvinna vid kanten.', '{写真|しゃしん}をトリミングすると、{端|はし}にあった{大事|だいじ}なものが{消|き}えてしまうことがあるからです。')])
conv = ('Ni pratar om bilder som kan vara manipulerade.',
 ['Har du sett en bild som visade sig vara falsk?', 'Hur kan man se om en bild är AI-genererad?',
  'Varför tror du att människor tror på konspirationsteorier?', 'Varför kan deepfakes vara farliga?'])
fo(95, 'manipulerade-bilder', 'Manipulerade bilder', '{加工|かこう}された{画像|がぞう}',
   'Lär dig hur bilder kan ändras eller användas för att lura, och hur du kan kontrollera om en bild är äkta.',
   '{写真|しゃしん}がどのように{加工|かこう}されたり、だますために{使|つか}われたりするのか、そして{写真|しゃしん}が{本物|ほんもの}かどうかを{確|たし}かめる{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['medier', 'källkritik', 'bilder'])

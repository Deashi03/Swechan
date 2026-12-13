import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.förfalskning.1', explanation={
    'sv': 'En förfalskning kan vara en tavla, falska pengar, ett dokument eller en bild som ser äkta ut men är falsk. Ordet används också om själva handlingen att förfalska något, till exempel förfalskning av dokument, och det är ett brott.',
    'ja': '「förfalskning」は、{絵|え}、{偽|にせ}のお{金|かね}、{文書|ぶんしょ}、{画像|がぞう}など、{本物|ほんもの}に{見|み}えるのに{偽物|にせもの}であるものです。「förfalskning av dokument（{文書偽造|ぶんしょぎぞう}）」のように、{偽造|ぎぞう}する{行為|こうい}そのものも{表|あらわ}し、それは{犯罪|はんざい}です。'})
fix('s.äkthet.1', examples=[
    {'sv': 'Experterna kontrollerade bildens äkthet.', 'ja': '{専門家|せんもんか}たちは、その{写真|しゃしん}が{本物|ほんもの}かどうかを{確|たし}かめました。'},
    {'sv': 'Det finns inga skäl att tvivla på brevets äkthet.', 'ja': 'その{手紙|てがみ}が{本物|ほんもの}であることを{疑|うたが}う{理由|りゆう}はありません。'}])
fix('s.framställa.2', examples=[
    {'sv': 'Glaset framställs i en fabrik nära staden.', 'ja': 'このガラスは{町|まち}の{近|ちか}くの{工場|こうじょう}で{作|つく}られています。'},
    {'sv': 'Företaget framställde papper på samma plats i hundra år.', 'ja': 'その{会社|かいしゃ}は、{同|おな}じ{場所|ばしょ}で100{年間|ねんかん}{紙|かみ}を{製造|せいぞう}しました。'}])
fix('s.vinkla.1', explanation={
    'sv': 'Att vinkla en nyhet betyder att man väljer vad som ska synas mest. Alla nyheter är vinklade på något sätt, men en starkt vinklad text kan ge en bild som inte stämmer. Om man säger att en text är vinklad, menar man oftast att den är orättvis mot någon.',
    'ja': 'ニュースを「vinkla」するとは、{何|なに}をいちばん{目立|めだ}たせるかを{選|えら}ぶことです。どのニュースにも{何|なん}らかの{切|き}り{口|くち}がありますが、{強|つよ}く{偏|かたよ}った{記事|きじ}は{間違|まちが}ったイメージを{与|あた}えることがあります。「texten är vinklad」と{言|い}うときは、たいてい{誰|だれ}かに{対|たい}して{不公平|ふこうへい}だという{意味|いみ}です。'})
fix('s.ensidig.1', examples=[
    {'sv': 'Filmen gav en ensidig bild av konflikten.', 'ja': 'その{映画|えいが}は、{紛争|ふんそう}について{一方的|いっぽうてき}なイメージを{与|あた}えました。'},
    {'sv': 'Rapporteringen om konflikten var ensidig.', 'ja': 'その{紛争|ふんそう}についての{報道|ほうどう}は{一方的|いっぽうてき}でした。'}])
reading = ('Att läsa en nyhet kritiskt', [
 'En nyhet ger aldrig hela verkligheten. Journalisten väljer en vinkel, alltså från vilket håll hon ska berätta. En text om en ny väg kan handla om tiden som man sparar, om vad vägen kostar eller om naturen som försvinner. Att välja en vinkel är normalt, men läsaren bör veta vilken vinkel texten har.',
 'Ibland vinklar en text nyheten så hårt att bilden blir ensidig. Den visar bara en sida av frågan och tar inte med andra perspektiv. Man säger då att texten har slagsida. Det kan vara svårt att se, särskilt om man själv redan håller med.',
 'I källkritik talar man om tendens. En källa med tendens vill något: sälja, övertyga eller få någon att se bra ut. Därför bör man fråga sig hur texten framställer en grupp eller en person. Är bilden rättvis, eller ser vissa ut som goda människor och andra som dåliga?',
 'Rubriker är ofta sensationella. De använder starka ord för att många ska klicka, men själva texten är ibland mycket lugnare. Läs därför alltid mer än rubriken innan du delar en nyhet.',
 'Även bilderna ska granskas. Ett annat krav i källkritik är äkthet: är bilden verkligen tagen där och då? Bilder i reklam är ofta retuscherade, och det är oftast inget problem. Men en bild kan också vara en förfalskning, gjord för att lura den som tittar.'],
 [ch('q1', 'detail', 'Vad gör en källa med tendens?', ['Den vill något, till exempel övertyga', 'Den visar alltid alla sidor', 'Den har inga bilder', 'Den är alltid en förfalskning'],
     'En källa med tendens vill något: sälja, övertyga eller få någon att se bra ut.', '{偏|かたよ}りのある{情報源|じょうほうげん}には、{売|う}る、{説得|せっとく}する、{誰|だれ}かをよく{見|み}せるなどの{目的|もくてき}があります。'),
  tf('q2', 'detail', 'Själva texten är ibland lugnare än rubriken.', True,
     'De använder starka ord för att många ska klicka, men själva texten är ibland mycket lugnare.', '{見出|みだ}しは{強|つよ}い{言葉|ことば}を{使|つか}いますが、{本文|ほんぶん}はずっと{落|お}ち{着|つ}いていることがあります。'),
  ch('q3', 'usage', 'Vilket ord passar? En text som bara visar en sida av frågan är …', ['ensidig', 'sensationell', 'äkta', 'retuscherad'],
     'Den visar bara en sida av frågan och tar inte med andra perspektiv.', '{問題|もんだい}の{一方|いっぽう}の{面|めん}しか{見|み}せない{文章|ぶんしょう}は「ensidig（{一方的|いっぽうてき}な）」です。'),
  tf('q4', 'inference', 'Det är alltid fel att välja en vinkel i en nyhet.', False,
     'Att välja en vinkel är normalt, men läsaren bör veta vilken vinkel texten har.', '{切|き}り{口|くち}を{選|えら}ぶのはふつうのことです。ただ、{読者|どくしゃ}はそれを{知|し}っておくべきです。'),
  ch('q5', 'inference', 'Varför kan det vara svårt att se att en text har slagsida?', ['Man håller kanske själv redan med', 'Rubriken är för kort', 'Bilden är retuscherad', 'Texten är äkta'],
     'Det kan vara svårt att se, särskilt om man själv redan håller med.', '{自分|じぶん}がすでに{同|おな}じ{意見|いけん}だと、{偏|かたよ}りに{気|き}づきにくいのです。')])
conv = ('Ni läser en nyhet tillsammans och diskuterar hur den är skriven.',
 ['Vilken vinkel har en nyhet som du har läst i dag?', 'Klickar du ofta på sensationella rubriker? Varför?',
  'Hur kan man se om en tidning har slagsida?', 'Är det okej att retuschera bilder i reklam?'])
fo(97, 'kritiskt-lasa-en-nyhet', 'Kritiskt läsa en nyhet', 'ニュースを{批判的|ひはんてき}に{読|よ}む',
   'Lär dig se vilken vinkel en nyhet har, upptäcka när en text eller en bild är vinklad eller falsk och läsa rubriker med kritiska ögon.',
   'ニュースの{切|き}り{口|くち}を{見抜|みぬ}き、{文章|ぶんしょう}や{写真|しゃしん}が{偏|かたよ}っていたり{偽物|にせもの}だったりするときに{気|き}づき、{見出|みだ}しを{批判的|ひはんてき}に{読|よ}めるようになります。',
   'B2', reading, conv, tags=['medier', 'källkritik'])

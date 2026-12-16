import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.okular.1', defSv='Den lins i ett mikroskop som man tittar in i med ögat.',
 defJa='{顕微鏡|けんびきょう}などで、{目|め}を{当|あ}ててのぞくレンズ。',
 examples=[
 {'sv': 'Hon satte ögat mot okularet och såg genom mikroskopet.', 'ja': '{彼女|かのじょ}は{接眼|せつがん}レンズに{目|め}を{当|あ}てて、{顕微鏡|けんびきょう}をのぞきました。'},
 {'sv': 'Genom okularet såg vi cellerna tydligt.', 'ja': '{接眼|せつがん}レンズを{通|とお}して、{細胞|さいぼう}がはっきり{見|み}えました。'}],
 explanation={'sv': 'Okularet är linsen närmast ögat, till exempel i ett mikroskop. Objektivet gör en bild av det man tittar på, och okularet förstorar den bilden ännu mer. Ordet kommer från latinets ord för öga.',
  'ja': '{接眼|せつがん}レンズは、{顕微鏡|けんびきょう}などでいちばん{目|め}に{近|ちか}いレンズです。{対物|たいぶつ}レンズが{見|み}ているものの{像|ぞう}をつくり、{接眼|せつがん}レンズがその{像|ぞう}をさらに{大|おお}きくします。{言葉|ことば}はラテン{語|ご}の「{目|め}」から{来|き}ています。'})
fix('s.förstoring.1', explanation={'sv': 'Förstoring säger hur mycket större något ser ut genom en lins eller ett mikroskop. 10 gångers förstoring betyder att något ser tio gånger större ut än med bara ögat. I ett mikroskop räknar man ut förstoringen genom att gånga objektivets och okularets förstoring. Förstoring kan också betyda ett foto som har gjorts större.',
  'ja': '{倍率|ばいりつ}は、レンズや{顕微鏡|けんびきょう}を{通|とお}すと、ものがどれだけ{大|おお}きく{見|み}えるかを{表|あらわ}します。10{倍|ばい}とは、{肉眼|にくがん}で{見|み}るより10{倍|ばい}{大|おお}きく{見|み}えるということです。{顕微鏡|けんびきょう}の{倍率|ばいりつ}は、{対物|たいぶつ}レンズと{接眼|せつがん}レンズの{倍率|ばいりつ}をかけて{求|もと}めます。förstoringは、{大|おお}きく{引|ひ}き{伸|の}ばした{写真|しゃしん}という{意味|いみ}にもなります。'})
fix('s.kikare.1', examples=[
 {'sv': 'Vi tittade på fåglarna genom kikaren.', 'ja': '{私|わたし}たちは{双眼鏡|そうがんきょう}で{鳥|とり}を{見|み}ました。'}])
fix('s.periskop.1', defSv='Ett långt rör med speglar. Med det kan man se över vattnet fast man själv är under ytan.',
 defJa='{鏡|かがみ}のついた{長|なが}い{管|くだ}。{自分|じぶん}は{水中|すいちゅう}にいても、{水面|すいめん}の{上|うえ}を{見|み}ることができる。',
 examples=[
 {'sv': 'Kaptenen tittade i periskopet.', 'ja': '{艦長|かんちょう}は{潜望鏡|せんぼうきょう}をのぞきました。'},
 {'sv': 'Kaptenen sköt upp periskopet ur vattnet.', 'ja': '{艦長|かんちょう}は{潜望鏡|せんぼうきょう}を{水面|すいめん}から{出|だ}しました。'}],
 explanation={'sv': 'Ett periskop är ett rör som man skjuter upp över vattnet från ett fartyg som är under ytan. Inne i röret sitter speglar, så att man kan se fartyg på ytan utan att själv synas. Ordet kommer från grekiska och betyder ungefär ”titta runt”.',
  'ja': '{潜望鏡|せんぼうきょう}は、{水中|すいちゅう}にいる{船|ふね}から{水面|すいめん}の{上|うえ}に{出|だ}す{管|くだ}です。{中|なか}に{鏡|かがみ}があるので、{自分|じぶん}は{見|み}られずに{水面|すいめん}の{船|ふね}を{見|み}ることができます。{言葉|ことば}はギリシャ{語|ご}で「まわりを{見|み}る」という{意味|いみ}です。'})
reading = ('Linser, speglar och skarpa bilder', [
 'Många instrument för att se bygger på samma idé: linser eller speglar samlar ljus och gör en bild. I ett mikroskop gör objektivet en bild av det man tittar på, och okularet förstorar den bilden ännu mer. Har objektivet 40 gångers förstoring och okularet 10 gångers, blir förstoringen totalt 400 gånger.',
 'En kikare är som två små teleskop bredvid varandra, ett för varje öga. En vanlig kikare har kanske 8 eller 10 gångers förstoring. Det räcker för att se fåglar eller båtar långt bort. Ett teleskop för stjärnor samlar mycket mer ljus och kan visa planeter och avlägsna galaxer.',
 'De största teleskopen står i ett observatorium. Ett observatorium ligger ofta högt uppe på ett berg, där luften är torr och där det inte finns ljus från städer. Då blir himlen mörkare och bilden klarare.',
 'Ett periskop använder speglar i stället för linser. Det är ett långt rör med en spegel i varje ände. Ljuset går in i den ände som är högst upp, studsar mot båda speglarna och kommer ut där man tittar. Så kan man se över vattnet fast man själv är under ytan.',
 'Den som vill fotografera stjärnor eller djur långt bort behöver ofta ställa kameran på ett stativ. Om man håller kameran i handen rör den sig lite, och då blir bilden suddig. Det är också viktigt att fokusera noga, så att bilden blir skarp.',
 'På mobilen kan man zooma in med fingrarna. Men om mobilen bara gör bilden större på skärmen, blir det inte fler detaljer. En lins som verkligen förstorar ger en skarpare bild än en bild som bara har gjorts större.'],
 [ch('q1', 'detail', 'Hur stor blir förstoringen om objektivet förstorar 40 gånger och okularet 10 gånger?', ['400 gånger', '50 gånger', '30 gånger', '4 gånger'],
     'Har objektivet 40 gångers förstoring och okularet 10 gångers, blir förstoringen totalt 400 gånger.', '{対物|たいぶつ}レンズが40{倍|ばい}、{接眼|せつがん}レンズが10{倍|ばい}なら、{全体|ぜんたい}の{倍率|ばいりつ}は400{倍|ばい}になります。'),
  ch('q2', 'inference', 'Varför byggs observatorier ofta högt uppe på berg?', ['Där är himlen mörkare och bilden klarare', 'Där är det varmare', 'Där finns det fler fåglar', 'Där behöver man inget stativ'],
     'Då blir himlen mörkare och bilden klarare.', '{山|やま}の{上|うえ}は{空気|くうき}が{乾|かわ}いていて{町|まち}の{光|ひかり}がないので、{空|そら}が{暗|くら}く、{像|ぞう}がはっきりします。'),
  tf('q3', 'detail', 'Ett periskop har två speglar.', True,
     'Det är ett långt rör med en spegel i varje ände.', '{潜望鏡|せんぼうきょう}は、{両端|りょうたん}に{鏡|かがみ}が{一枚|いちまい}ずつある{長|なが}い{管|くだ}です。'),
  ch('q4', 'usage', 'Vad gör man för att bilden ska bli skarp?', ['Man fokuserar', 'Man fotograferar', 'Man zoomar in', 'Man tar bort stativet'],
     'Det är också viktigt att fokusera noga, så att bilden blir skarp.', '{像|ぞう}がはっきりするように、きちんとピントを{合|あ}わせることが{大切|たいせつ}です。'),
  tf('q5', 'inference', 'När man zoomar in på mobilen blir det alltid fler detaljer i bilden.', False,
     'Men om mobilen bara gör bilden större på skärmen, blir det inte fler detaljer.', 'スマートフォンが{画面|がめん}の{画像|がぞう}を{大|おお}きくするだけなら、{細|こま}かいところは{増|ふ}えません。')])
conv = ('Ni pratar om kameror, kikare och andra optiska instrument.',
 ['Har du tittat genom ett mikroskop eller ett teleskop? Vad såg du?', 'Vad tycker du om att fotografera? Använder du mobil eller kamera?',
  'När skulle du vilja använda en kikare?', 'Skulle du vilja besöka ett observatorium? Vad skulle du vilja se?'])
fd(137, 'optiska-instrument', 'Optiska instrument', '{光学機器|こうがくきき}',
   'Lär dig förklara hur mikroskop, kikare, teleskop och periskop fungerar och hur man får skarpa bilder när man fotograferar.',
   '{顕微鏡|けんびきょう}、{双眼鏡|そうがんきょう}、{望遠鏡|ぼうえんきょう}、{潜望鏡|せんぼうきょう}のしくみと、{写真|しゃしん}を{撮|と}るときにはっきりした{画像|がぞう}を{得|え}る{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'optik'])

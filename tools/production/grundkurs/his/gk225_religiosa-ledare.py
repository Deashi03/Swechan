import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "helgon", "helig", "pilgrim", "munk", "gud", "reformation", "stånd", "borgare" och "mässa" lärs ut först senare
# på vägen. Predikan, lärjunge, visdom och vördnad kommer i tiomodul 231.
fix('s.relik.1', defSv='En del av kroppen eller en sak som har tillhört en känd religiös person, och som de troende visar stor respekt.',
    defJa='{有名|ゆうめい}な{宗教的|しゅうきょうてき}な{人物|じんぶつ}の{体|からだ}の{一部|いちぶ}や{持|も}ち{物|もの}で、{信者|しんじゃ}が{深|ふか}く{敬|うやま}うもの。',
    examples=[{'sv': 'Templet har en relik av Buddha.', 'ja': 'その{寺院|じいん}には{仏舎利|ぶっしゃり}があります。'},
              {'sv': 'Reliken förvaras i en liten låda av guld.', 'ja': 'その{聖遺物|せいいぶつ}は{金|きん}の{小|ちい}さな{箱|はこ}に{納|おさ}められています。'}],
    explanation={'sv': 'Reliker är viktiga i flera religioner, både i kristendom och i religioner från Asien. Det kan vara ett ben, ett hår eller en bit tyg. Reliken förvaras ofta i en vacker liten låda, och många troende reser långt för att se den.',
                 'ja': '{聖遺物|せいいぶつ}は、キリスト{教|きょう}でもアジアの{宗教|しゅうきょう}でも{大切|たいせつ}にされています。{骨|ほね}、{髪|かみ}の{毛|け}、{布|ぬの}の{切|き}れ{端|はし}などがあります。たいてい{美|うつく}しい{小|ちい}さな{箱|はこ}に{納|おさ}められていて、{多|おお}くの{信者|しんじゃ}がそれを{見|み}るために{遠|とお}くから{訪|おとず}れます。'})
fix('s.vigd.1', defSv='Som har fått en välsignelse i en ceremoni och därför ska behandlas med stor respekt.',
    defJa='{儀式|ぎしき}で{祝福|しゅくふく}を{受|う}け、そのため{深|ふか}い{敬意|けいい}をもって{扱|あつか}われるべき。')
fix('s.vigd.1', explanation={
 'sv': 'Vigd är ett adjektiv. Man säger att en kyrka, ett tempel eller ett område är vigt när det har fått en religiös välsignelse. Ordet används också om bröllop: De blev vigda i kyrkan.',
 'ja': '「vigd」は{形容詞|けいようし}です。{教会|きょうかい}や{寺院|じいん}、{土地|とち}が{宗教的|しゅうきょうてき}な{祝福|しゅくふく}を{受|う}けたとき、「vigd」と{言|い}います。{結婚式|けっこんしき}にも{使|つか}います：De blev vigda i kyrkan.（{二人|ふたり}は{教会|きょうかい}で{結婚式|けっこんしき}を{挙|あ}げた）'})
fix('s.vallfärdsort.1', defSv='En plats som är viktig i en religion och som troende reser till för att visa sin tro.',
    defJa='{宗教|しゅうきょう}で{大切|たいせつ}な{場所|ばしょ}で、{信者|しんじゃ}が{信仰|しんこう}を{示|しめ}すために{訪|おとず}れるところ。',
    examples=[{'sv': 'Staden har varit en vallfärdsort i över tusen år.', 'ja': 'その{町|まち}は、{千年|せんねん}{以上|いじょう}も{巡礼地|じゅんれいち}であり{続|つづ}けています。'},
              {'sv': 'Varje år kommer tusentals troende till vallfärdsorten.', 'ja': '{毎年|まいとし}、{何千人|なんぜんにん}もの{信者|しんじゃ}がその{巡礼地|じゅんれいち}を{訪|おとず}れます。'}],
    explanation={'sv': 'I Sverige var Vadstena en viktig vallfärdsort under medeltiden. I Japan är till exempel Ise en känd vallfärdsort. Ordet är ganska formellt.',
                 'ja': 'スウェーデンでは、{中世|ちゅうせい}にヴァドステーナが{重要|じゅうよう}な{巡礼地|じゅんれいち}でした。{日本|にほん}では、たとえば{伊勢|いせ}が{有名|ゆうめい}な{巡礼地|じゅんれいち}です。かなりかたい{言葉|ことば}です。'})
fix('s.prästerskap.1', examples=[
    {'sv': 'Under medeltiden hade prästerskapet stor makt.', 'ja': '{中世|ちゅうせい}には、{聖職者|せいしょくしゃ}が{大|おお}きな{権力|けんりょく}を{持|も}っていました。'},
    {'sv': 'Prästerskapet hade en egen grupp i riksdagen.', 'ja': '{聖職者|せいしょくしゃ}は{議会|ぎかい}で{独自|どくじ}のグループを{作|つく}っていました。'}],
    explanation={'sv': 'Fram till 1866 var den svenska riksdagen delad i fyra grupper: adeln, prästerskapet, de som bodde i städerna och bönderna. Ordet är formellt och används mest i texter om historia.',
                 'ja': '1866{年|ねん}まで、スウェーデンの{議会|ぎかい}は{貴族|きぞく}、{聖職者|せいしょくしゃ}、{町|まち}に{住|す}む{市民|しみん}、{農民|のうみん}の{四|よっ}つのグループに{分|わ}かれていました。かたい{言葉|ことば}で、{主|おも}に{歴史|れきし}についての{文章|ぶんしょう}で{使|つか}われます。'})
fix('s.andlig-ledare.1', explanation={'sv': 'En andlig ledare behöver inte vara präst. Det kan vara en lärare eller en annan person som många har förtroende för. Vissa religioner har en högsta andlig ledare för hela världen.',
    'ja': '{精神的|せいしんてき}な{指導者|しどうしゃ}は{聖職者|せいしょくしゃ}である{必要|ひつよう}はありません。{教師|きょうし}や、{多|おお}くの{人|ひと}に{信頼|しんらい}されている{人|ひと}のこともあります。{世界|せかい}{全体|ぜんたい}に{対|たい}して{最高|さいこう}の{精神的指導者|せいしんてきしどうしゃ}がいる{宗教|しゅうきょう}もあります。'})
fix('s.predika.1', defSv='Tala om tro och religion inför människor, till exempel i en kyrka.',
    defJa='{教会|きょうかい}などで、{人々|ひとびと}の{前|まえ}で{信仰|しんこう}や{宗教|しゅうきょう}について{話|はな}すこと。',
    examples=[{'sv': 'Prästen predikade i kyrkan varje söndag.', 'ja': 'その{牧師|ぼくし}は{毎週|まいしゅう}{日曜日|にちようび}に{教会|きょうかい}で{説教|せっきょう}しました。'},
              {'sv': 'Prästen predikade om att man ska hjälpa andra.', 'ja': '{牧師|ぼくし}は、{人|ひと}を{助|たす}けるべきだと{説教|せっきょう}しました。'}],
    explanation={'sv': 'Att predika är en viktig del av det som händer i kyrkan på söndagar. Prästen talar om en text ur Bibeln och förklarar vad den betyder för livet i dag.',
                 'ja': '{説教|せっきょう}は、{日曜日|にちようび}に{教会|きょうかい}で{行|おこな}われることの{大切|たいせつ}な{一部|いちぶ}です。{牧師|ぼくし}は{聖書|せいしょ}の{一節|いっせつ}について{話|はな}し、それが{今日|こんにち}の{生活|せいかつ}にとって{何|なに}を{意味|いみ}するかを{説明|せつめい}します。'})

reading = ('Ledare och platser i religionen', [
 'Nästan alla religioner har människor med ett särskilt ansvar. I många religioner kallas de präster. En präst håller i ceremonier, ber för andra och hjälper människor i svåra tider. Under medeltiden hade prästerskapet stor makt i Europa.',
 'I det antika Grekland fanns det både präster och prästinnor. I dag kan kvinnor bli präster i många religioner, men inte i alla. I Svenska kyrkan har kvinnor kunnat bli präster sedan 1960.',
 'En präst predikar ofta för de troende och förklarar hur man kan leva. En andlig ledare behöver inte vara präst, men hen har ändå auktoritet. Den kommer från traditionen och från att människor har förtroende för hen.',
 'Många platser är viktiga för de troende. En kyrka eller ett tempel är ofta vigd, alltså har den fått en välsignelse i en ceremoni. I en del kyrkor och tempel finns en relik, till exempel ett ben eller en bit tyg som har tillhört en känd religiös person. Platser med kända reliker blir ofta vallfärdsorter, dit troende reser från hela världen.',
 'Men man behöver inte vara i ett tempel för att be. I dag finns det bönerum på många flygplatser och sjukhus, så att alla kan be var de än är.'],
 [ch('q1', 'detail', 'Vad gör en präst, enligt texten?', ['Håller i ceremonier och hjälper människor', 'Bygger tempel', 'Säljer reliker', 'Styr landet'],
     'En präst håller i ceremonier, ber för andra och hjälper människor i svåra tider.', '{聖職者|せいしょくしゃ}は{儀式|ぎしき}を{執|と}り{行|おこな}い、{人|ひと}のために{祈|いの}り、{困|こま}っている{人々|ひとびと}を{助|たす}けます。'),
  tf('q2', 'detail', 'I Svenska kyrkan har kvinnor kunnat bli präster sedan 1960.', True,
     'I Svenska kyrkan har kvinnor kunnat bli präster sedan 1960.', 'スウェーデン{教会|きょうかい}では、1960{年|ねん}から{女性|じょせい}も{牧師|ぼくし}になれるようになりました。'),
  ch('q3', 'inference', 'Varför blir en plats ofta en vallfärdsort?', ['Där finns en känd relik', 'Där finns ett bönerum', 'Där bor en prästinna', 'Där finns en flygplats'],
     'Platser med kända reliker blir ofta vallfärdsorter, dit troende reser från hela världen.', '{有名|ゆうめい}な{聖遺物|せいいぶつ}のある{場所|ばしょ}は、{世界|せかい}じゅうから{信者|しんじゃ}が{訪|おとず}れる{巡礼地|じゅんれいち}になることがよくあります。'),
  ch('q4', 'usage', 'Vilket ord passar? ”På flygplatsen finns ett … för alla religioner.”', ['bönerum', 'prästerskap', 'auktoritet', 'relik'],
     'I dag finns det bönerum på många flygplatser och sjukhus, så att alla kan be var de än är.', '{空港|くうこう}や{病院|びょういん}にある{祈|いの}るための{部屋|へや}は「bönerum（{祈祷室|きとうしつ}）」です。'),
  tf('q5', 'inference', 'En andlig ledare måste vara präst.', False,
     'En andlig ledare behöver inte vara präst, men hen har ändå auktoritet.', '{精神的|せいしんてき}な{指導者|しどうしゃ}は{聖職者|せいしょくしゃ}でなくてもかまいませんが、それでも{権威|けんい}を{持|も}っています。')])
conv = ('Ni pratar om religiösa ledare och platser som är viktiga för troende.',
 ['Vilka religiösa ledare finns det i Japan, till exempel vid tempel och helgedomar?', 'Vad ger en person auktoritet, tycker du?',
  'Finns det en vallfärdsort i ditt land? Varför reser människor dit?', 'Tycker du att det är bra med bönerum på flygplatser och sjukhus? Varför?'])
gk(225, 'religiosa-ledare', 'Religiösa ledare', '{宗教|しゅうきょう}の{指導者|しどうしゃ}',
   'Lär dig tala om människor som leder och undervisar i religioner, var deras auktoritet kommer ifrån och vilka platser som är särskilt viktiga för de troende.',
   '{宗教|しゅうきょう}を{導|みちび}き{教|おし}える{人々|ひとびと}について、その{権威|けんい}がどこから{来|く}るのか、そして{信者|しんじゃ}にとって{特|とく}に{大切|たいせつ}な{場所|ばしょ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['religion', 'ledare'],
   factSources=[('Svenska kyrkan prästvigde de första kvinnorna år 1960.', 'Svenska kyrkan, ”Kvinnliga präster i Svenska kyrkan”', 'aldrig'),
                ('Den svenska ståndsriksdagen med fyra stånd (adel, präster, borgare, bönder) avskaffades 1866.', 'Riksdagen, ”Riksdagens historia”', 'aldrig')])

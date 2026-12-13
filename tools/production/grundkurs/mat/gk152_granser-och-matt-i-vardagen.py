import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Orden och deras andra betydelser: utan halten, formel, skicklig, apotek, paket, säkring, styck, förpackning, symbol, geometrin, alternativen
fix('s.gränsvärde.1', examples=[
    {'sv': 'Luften var så dålig i går att den var över gränsvärdet.', 'ja': '{昨日|きのう}は{空気|くうき}がとても{悪|わる}く、{基準値|きじゅんち}を{超|こ}えていました。'},
    {'sv': 'Smutsen i luften på den stora gatan var över gränsvärdet flera dagar i mars.', 'ja': 'その{大通|おおどお}りでは、3{月|がつ}に{何日|なんにち}も{空気|くうき}の{汚|よご}れが{基準値|きじゅんち}を{超|こ}えました。'}],
    explanation={'sv': 'Ett gränsvärde är en gräns som myndigheter har bestämt. Om det finns mer av ett ämne än gränsvärdet, kan det vara farligt, och då måste man göra något. Man säger att något ligger under eller över gränsvärdet.',
                 'ja': '「gränsvärde」は、{役所|やくしょ}などが{決|き}めた{限度|げんど}です。ある{物質|ぶっしつ}がこれより{多|おお}いと{危険|きけん}かもしれないので、{対策|たいさく}が{必要|ひつよう}になります。「under／över gränsvärdet（{基準値|きじゅんち}{以下|いか}／{以上|いじょう}）」のように{使|つか}います。'})
fix('s.storhet.1', explanation={
    'sv': 'En storhet är något som man kan mäta, till exempel tid, sträcka, vikt eller temperatur. En storhet anges med ett tal och en enhet: 3 timmar, 470 kilometer. När man räknar, får ofta varje storhet en egen bokstav, till exempel t för tid. Ordet används mest i matematik, fysik och teknik.',
    'ja': '「storhet」は、{時間|じかん}、{距離|きょり}、{重|おも}さ、{温度|おんど}など、{測|はか}ることのできる{量|りょう}です。「3{時間|じかん}」「470キロメートル」のように、{数|かず}と{単位|たんい}で{表|あらわ}します。{計算|けいさん}では、{時間|じかん}をtとするように、それぞれの{量|りょう}に{文字|もじ}をあてることがよくあります。おもに{数学|すうがく}、{物理|ぶつり}、{技術|ぎじゅつ}で{使|つか}う{言葉|ことば}です。'})
fix('s.storhet.2', defSv='En person som är mycket känd och mycket bra inom något.')
fix('s.lösa-ut.1', defSv='Skriva om en ekvation med flera bokstäver så att en viss bokstav står ensam på ena sidan.',
    defJa='{文字|もじ}がいくつかある{式|しき}を、ある{文字|もじ}が{片側|かたがわ}に{一|ひと}つだけになるように{書|か}き{直|なお}す。',
    explanation={'sv': 'Att lösa ut en bokstav betyder att man skriver om en ekvation så att just den bokstaven står ensam. Ur s = v · t kan man lösa ut t och få t = s / v. Då kan man räkna ut tiden direkt, om man vet sträckan och hastigheten. Man säger att man löser ut en bokstav ur formeln.',
                 'ja': '「lösa ut」は、ある{文字|もじ}が{一|ひと}つだけになるように{式|しき}を{書|か}き{直|なお}すことです。s = v · tをtについて{解|と}くと、t = s / vになります。そうすれば、{距離|きょり}と{速|はや}さがわかれば{時間|じかん}をすぐに{計算|けいさん}できます。「lösa ut t ur formeln（{公式|こうしき}をtについて{解|と}く）」のように{言|い}います。'})
fix('s.lösa-ut.2', defSv='Om skyddet för elen i ett hus löser ut, slår det av strömmen automatiskt för att något är fel.',
    defJa='{異常|いじょう}があったときに、{家|いえ}の{電気|でんき}を{守|まも}る{装置|そうち}が{自動的|じどうてき}に{電気|でんき}を{切|き}る。',
    examples=[{'sv': 'Skyddet för elen löste ut mitt i natten.', 'ja': '{夜中|よなか}にブレーカーが{落|お}ちました。'},
              {'sv': 'Om skyddet har löst ut, kan du slå på det igen.', 'ja': 'ブレーカーが{落|お}ちたら、また{入|い}れることができます。'}])
fix('s.lösa-ut.3', defSv='Betala för och hämta något som väntar på en, till exempel medicin.',
    defJa='{薬|くすり}など、{自分|じぶん}を{待|ま}っているものをお{金|かね}を{払|はら}って{受|う}け{取|と}る。',
    examples=[{'sv': 'Du kan lösa ut din medicin på flera ställen i staden.', 'ja': '{薬|くすり}は{町|まち}のいくつもの{場所|ばしょ}で{受|う}け{取|と}ることができます。'}])
fix('s.jämförpris.1', defSv='Priset per kilo eller liter, så att man kan jämföra varor.',
    defJa='{商品|しょうひん}を{比|くら}べられるように、キロあたりやリットルあたりにした{値段|ねだん}。',
    examples=[{'sv': 'Titta på jämförpriset, inte bara på priset.', 'ja': '{値段|ねだん}だけでなく{単位|たんい}{価格|かかく}を{見|み}て。'},
              {'sv': 'Jämförpriset är ofta lägre för en stor vara än för en liten.', 'ja': '{大|おお}きい{商品|しょうひん}のほうが、{小|ちい}さい{商品|しょうひん}より{単位価格|たんいかかく}が{安|やす}いことがよくあります。'}],
    explanation={'sv': 'Jämförpris är priset för en viss mängd, till exempel per kilo eller per liter. Det gör det lätt att se vilken vara som är billigast, även om varorna är olika stora. I Sverige måste butiker visa jämförpris.',
                 'ja': '「jämförpris」は、キロあたり・リットルあたりなど、{決|き}まった{量|りょう}あたりの{値段|ねだん}です。{商品|しょうひん}の{大|おお}きさが{違|ちが}っても、どれがいちばん{安|やす}いかすぐわかります。スウェーデンでは{店|みせ}は{単位|たんい}{価格|かかく}を{表示|ひょうじ}しなければなりません。'})
fix('s.punkt.1', defSv='En liten rund prick, till exempel i ett tecken.')
fix('s.linje.1', usageNote={'sv': 'I matematik är en linje rak och oändligt lång åt båda hållen. I vardagen kan linje också betyda en buss- eller tåglinje.',
    'ja': '{数学|すうがく}では、linjeはまっすぐで{両方向|りょうほうこう}に{限|かぎ}りなく{続|つづ}く{線|せん}です。{日常|にちじょう}では、バスや{電車|でんしゃ}の{路線|ろせん}という{意味|いみ}でも{使|つか}います。'})
fix('s.jämnt-fördelad.1', examples=[
    {'sv': 'Svaren var ganska jämnt fördelade: ungefär lika många svarade ja som nej.', 'ja': '{回答|かいとう}はかなり{均等|きんとう}に{分|わ}かれていました。「はい」と「いいえ」がほぼ{同|おな}じ{数|かず}でした。'},
    {'sv': 'Arbetet var inte jämnt fördelat: en person gjorde nästan allt.', 'ja': '{仕事|しごと}は{均等|きんとう}に{分|わ}けられていませんでした。{一人|ひとり}がほとんど{全部|ぜんぶ}やったのです。'}])
reading = ('Gränser, storheter och priser', [
 'Matematik finns överallt i vardagen, till exempel i regler med gränser. En hiss kan ta högst åtta personer, och många filmer har en åldersgräns. För luft och vatten finns det gränsvärden. De visar hur mycket av ett farligt ämne som får finnas. Om luften i en stad är över gränsvärdet, måste staden göra något.',
 'En storhet är något som man kan mäta, till exempel tid, sträcka eller vikt. Man anger den med ett tal och en enhet, som 3 timmar eller 240 kilometer. Ofta får varje storhet en bokstav: s för sträcka, v för hastighet och t för tid. Då gäller s = v · t.',
 'Sara ska köra 240 kilometer, och hon kör 80 kilometer i timmen. För att få veta tiden kan hon lösa ut t: t = s / v. Det ger t = 240 / 80 = 3. Resan tar alltså tre timmar.',
 'Jämförpriset i affären visar vad en vara kostar per kilo eller liter. Om 0,5 kilo kaffe kostar 60 kronor, blir jämförpriset 60 / 0,5 = 120 kronor per kilo. Ett annat kaffe kanske kostar 110 kronor för ett kilo. Då är det billigare, fast priset är högre.',
 'BMI är ett tal som visar om ens vikt passar ens längd. Man delar vikten i kilo med längden i meter gånger längden. Om man väger 64 kilo och är 1,6 meter lång, blir BMI 64 / (1,6 · 1,6) = 25. Om man ritar längd och vikt för många personer som punkter, ligger punkterna ofta nära en linje som går uppåt. De är ganska jämnt fördelade på båda sidor om linjen.'],
 [ch('q1', 'detail', 'Vad visar ett gränsvärde för luft och vatten?', ['Hur mycket av ett farligt ämne som får finnas', 'Hur gammal man måste vara', 'Vad en vara kostar per kilo', 'Hur lång tid en resa tar'],
     'De visar hur mycket av ett farligt ämne som får finnas.', '{危険|きけん}な{物質|ぶっしつ}がどれだけあってよいかを{示|しめ}します。'),
  ch('q2', 'inference', 'Hur lång tid tar det att köra 150 kilometer i 50 kilometer i timmen?', ['3 timmar', '2 timmar', '100 timmar', '200 timmar'],
     'För att få veta tiden kan hon lösa ut t: t = s / v.', 't = s / vなので、150 ÷ 50 = 3{時間|じかん}です。'),
  tf('q3', 'inference', 'Den vara som har högst pris är alltid dyrast per kilo.', False,
     'Då är det billigare, fast priset är högre.', '{値段|ねだん}が{高|たか}くても、キロあたりでは{安|やす}いことがあります。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Tid, sträcka och vikt är olika …”', ['storheter', 'gränsvärden', 'jämförpriser', 'åldersgränser'],
     'En storhet är något som man kan mäta, till exempel tid, sträcka eller vikt.', '{時間|じかん}、{距離|きょり}、{重|おも}さは{測|はか}れる{量|りょう}なので「storheter」です。'),
  ch('q5', 'detail', 'Hur räknar man ut BMI enligt texten?', ['Man delar vikten med längden gånger längden', 'Man delar längden med vikten', 'Man tar vikten gånger längden', 'Man tar vikten minus längden'],
     'Man delar vikten i kilo med längden i meter gånger längden.', '{体重|たいじゅう}（キロ）を、{身長|しんちょう}（メートル）×{身長|しんちょう}で{割|わ}ります。')])
conv = ('Ni pratar om siffror och gränser som ni möter i vardagen.',
 ['Vilka åldersgränser finns det i Japan som inte finns i Sverige, eller tvärtom?', 'Brukar du titta på jämförpriset när du handlar? Varför?',
  'Hur räknar du ut hur lång tid en resa tar?', 'Vad tycker du om att mäta hälsa med ett tal som BMI?'])
gk(152, 'granser-och-matt-i-vardagen', 'Gränser och mått i vardagen', '{日常|にちじょう}の{限度|げんど}と{量|りょう}',
   'Lär dig tala om gränser i regler, räkna med storheter som tid, sträcka och pris, och förstå tal som jämförpris och BMI.',
   'きまりの{中|なか}の{限度|げんど}について{話|はな}し、{時間|じかん}・{距離|きょり}・{値段|ねだん}などの{量|りょう}で{計算|けいさん}し、{単位価格|たんいかかく}やBMIのような{数|かず}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['matematik', 'vardag'])

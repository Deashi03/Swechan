import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.jämna-ut.1', explanation={
    'sv': 'Att jämna ut betyder att göra skillnader mindre. Man kan jämna ut marken så att den blir plan, eller jämna ut arbetet så att alla gör lika mycket. När man sparar pengar på många olika sätt kan de jämna ut varandra: när ett går ner kan ett annat gå upp.',
    'ja': '「jämna ut」は、{違|ちが}いを{小|ちい}さくすることです。{地面|じめん}を{平|たい}らにすることにも、{全員|ぜんいん}が{同|おな}じくらい{働|はたら}くように{仕事|しごと}を{分|わ}けることにも{使|つか}います。いろいろな{方法|ほうほう}でお{金|かね}を{貯|た}めると、{一|ひと}つが{下|さ}がっても{別|べつ}のものが{上|あ}がり、{互|たが}いに{均|なら}し{合|あ}います。'})
fix('s.spänningstopp.1', defSv='En mycket kort och plötslig ökning av spänningen i husets el, till exempel när blixten slår ner.',
    defJa='{雷|かみなり}が{落|お}ちたときなどに、{家|いえ}の{電気|でんき}の{電圧|でんあつ}が{急|きゅう}に、ほんの{短|みじか}い{間|あいだ}だけ{高|たか}くなること。',
    explanation={
    'sv': 'En spänningstopp varar bara en bråkdel av en sekund, men den kan skada elektriska saker. Den kan komma när blixten slår ner i närheten eller när strömmen kommer tillbaka efter ett strömavbrott. Kondensatorer inne i maskinerna jämnar ut små spänningstoppar, och man kan köpa ett grenuttag med skydd mot överspänning. Vid ett strömavbrott är det tvärtom: då försvinner spänningen helt.',
    'ja': '{電圧|でんあつ}サージはほんの{一瞬|いっしゅん}ですが、{電気製品|でんきせいひん}を{傷|いた}めることがあります。{近|ちか}くに{雷|かみなり}が{落|お}ちたときや、{停電|ていでん}の{後|あと}に{電気|でんき}が{戻|もど}ったときに{起|お}こります。{機械|きかい}の{中|なか}のコンデンサーが{小|ちい}さなサージをならし、{過電圧|かでんあつ}{保護|ほご}{付|つ}きの{電源|でんげん}タップを{買|か}うこともできます。{停電|ていでん}（strömavbrott）はその{逆|ぎゃく}で、{電圧|でんあつ}がまったくなくなります。'})
fix('s.spole.1', explanation={
    'sv': 'En spole är oftast gjord av tunn koppartråd. När det går ström genom en spole blir den en magnet, och när en magnet rör sig i den uppstår en ström. Spolar finns i motorer, högtalare och många andra elektriska saker. Ordet spole kan också betyda en rulle som man har tråd eller film på.',
    'ja': 'コイルはたいてい{細|ほそ}い{銅線|どうせん}でできています。コイルに{電流|でんりゅう}を{流|なが}すと{磁石|じしゃく}になり、コイルの{中|なか}で{磁石|じしゃく}を{動|うご}かすと{電流|でんりゅう}が{生|しょう}じます。コイルはモーターやスピーカーなど、たくさんの{電気製品|でんきせいひん}に{入|はい}っています。「spole」は、{糸|いと}やフィルムを{巻|ま}く「リール、ボビン」という{意味|いみ}でも{使|つか}います。'})
fix('s.spole.2', examples=[{'sv': 'Hon satte en ny spole med tråd i maskinen och började sy.', 'ja': '{彼女|かのじょ}はミシンに{新|あたら}しいボビンを{入|い}れて、{縫|ぬ}い{始|はじ}めました。'}])
fix('s.lindning.1', defSv='Den tråd som går i många varv runt en kärna i en spole eller en motor.',
    defJa='コイルやモーターの{芯|しん}のまわりに{何回|なんかい}も{巻|ま}かれた{線|せん}。')
fix('s.järnkärna.1', examples=[
    {'sv': 'Spolen har en järnkärna i mitten.', 'ja': 'このコイルは{真|ま}ん{中|なか}に{鉄心|てっしん}があります。'},
    {'sv': 'Utan järnkärnan är magneten mycket svagare.', 'ja': '{鉄心|てっしん}がないと、その{磁石|じしゃく}はずっと{弱|よわ}くなります。'}],
    explanation={
    'sv': 'En järnkärna fungerar som en väg för magnetfältet. När ström går i spolen blir järnet magnetiskt, och fältet blir många gånger starkare. Därför har många spolar en järnkärna, till exempel magneter som går på ström. Ordet kärna kan betyda mycket, men här är det järnbiten i mitten.',
    'ja': '{鉄心|てっしん}は{磁場|じば}の{通|とお}り{道|みち}のような{役目|やくめ}をします。コイルに{電流|でんりゅう}が{流|なが}れると{鉄|てつ}が{磁石|じしゃく}になり、{磁場|じば}が{何倍|なんばい}にも{強|つよ}くなります。そのため、{電気|でんき}で{動|うご}く{磁石|じしゃく}など、{多|おお}くのコイルには{鉄心|てっしん}があります。「kärna」にはいろいろな{意味|いみ}がありますが、ここでは{真|ま}ん{中|なか}の{鉄|てつ}の{部分|ぶぶん}のことです。'})

reading = ('Tråd som går runt, runt', [
 'En spole är en lång tråd av metall, oftast koppar, som man lindar i många varv. Tråden som går runt kallas lindning. När det går ström genom lindningen blir spolen en magnet. Ju fler varv, desto starkare blir magnetfältet. Om man sätter en bit järn i mitten blir fältet ännu starkare. Den biten kallas järnkärna.',
 'En spole tycker inte om snabba förändringar. När strömmen plötsligt ökar eller minskar, bromsar spolen förändringen. Därför används spolar, ofta tillsammans med kondensatorer, för att jämna ut strömmen. På det sättet kan de också skydda en dator mot en liten spänningstopp, till exempel när blixten slår ner i närheten.',
 'I Sverige byter strömmen i uttaget riktning hundra gånger i sekunden. Järnet i en spole rör sig då lite i samma takt, och därför kan stora spolar brumma. Ett lågt ljud är normalt. Men om en maskin brummar mer än vanligt, eller om en lampa börjar flimra, kan det vara ett fel.',
 'I en gammal tv och i en mikrovågsugn finns det delar med mycket hög spänning. Det är livsfarligt att öppna dem. Om något luktar bränt ska man dra ur kontakten och låta en elektriker titta.'],
 [ch('q1', 'detail', 'Vad kallas tråden som går runt i en spole?', ['Lindning', 'Järnkärna', 'Spänningstopp', 'Kontakt'],
     'Tråden som går runt kallas lindning.', 'コイルに{巻|ま}かれている{線|せん}は「lindning（{巻線|まきせん}）」と{呼|よ}ばれます。'),
  tf('q2', 'detail', 'En järnkärna gör magnetfältet svagare.', False,
     'Om man sätter en bit järn i mitten blir fältet ännu starkare.', '{真|ま}ん{中|なか}に{鉄|てつ}を{入|い}れると、{磁場|じば}はさらに{強|つよ}くなります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Lampan … hela tiden. Det är kanske glappkontakt.”', ['flimrar', 'brummar', 'lindar', 'jämnar ut'],
     'Men om en maskin brummar mer än vanligt, eller om en lampa börjar flimra, kan det vara ett fel.', 'ランプがちらつくのは「flimra」です。{故障|こしょう}のしるしかもしれません。'),
  tf('q4', 'inference', 'Om en stor spole brummar lite, behöver det inte betyda att något är fel.', True,
     'Ett lågt ljud är normalt.', '{低|ひく}いブーンという{音|おと}は{普通|ふつう}のことです。'),
  ch('q5', 'inference', 'Varför kan spolar skydda en dator?', ['De bromsar snabba förändringar av strömmen', 'De gör spänningen högre', 'De stänger av datorn', 'De har ingen lindning'],
     'När strömmen plötsligt ökar eller minskar, bromsar spolen förändringen.', 'コイルは{電流|でんりゅう}の{急|きゅう}な{変化|へんか}を{抑|おさ}えるので、{小|ちい}さなサージからパソコンを{守|まも}れます。')])
conv = ('Ni pratar om ljud och ljus från elektriska saker hemma.',
 ['Vilka saker hemma brummar? Stör det dig?', 'Har du sett en lampa flimra? Vad gjorde du?',
  'Drar du ur kontakten när det åskar? Varför eller varför inte?', 'Vilka saker hemma tror du har en spole inuti?'])
gk(197, 'spolar', 'Spolar', 'コイル',
   'Lär dig förklara hur en spole är byggd, vad den gör med strömmen och vilka tecken som visar att något är fel med el.',
   'コイルがどのようにできていて、{電流|でんりゅう}に{何|なに}をするのか、そして{電気|でんき}の{故障|こしょう}を{示|しめ}すしるしは{何|なに}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['el', 'fysik', 'elektronik'])

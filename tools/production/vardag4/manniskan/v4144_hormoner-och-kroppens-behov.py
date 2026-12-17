import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.östrogen.1', explanation={
    'sv': 'Östrogen är ett hormon som framför allt görs i äggstockarna. Det styr menscykeln och gör att kroppen förändras när en flicka blir kvinna. Män har också lite östrogen. När kvinnor blir äldre minskar östrogenet, och då kan de till exempel plötsligt bli varma och svettiga eller sova sämre. Man kallar det ofta ett kvinnligt hormon.',
    'ja': '「östrogen」は、おもに{卵巣|らんそう}でつくられるホルモンです。{月経周期|げっけいしゅうき}を{調節|ちょうせつ}し、{女|おんな}の{子|こ}が{大人|おとな}の{女性|じょせい}になるときの{体|からだ}の{変化|へんか}をもたらします。{男性|だんせい}にも{少|すこ}しあります。{女性|じょせい}が{年|とし}をとるとエストロゲンが{減|へ}り、{急|きゅう}に{体|からだ}が{熱|あつ}くなって{汗|あせ}をかいたり、よく{眠|ねむ}れなくなったりすることがあります。よく「{女性|じょせい}{性|せい}ホルモン」と{呼|よ}ばれます。'})
fix('s.vätskebrist.1', synonyms=[{'senseId': 's.uttorkad.1', 'relation': 'related'}], usageNote={
    'sv': 'Vätskebrist är ett substantiv: man har vätskebrist. Törstig är det man känner, men man kan ha vätskebrist redan innan man blir törstig.',
    'ja': '「vätskebrist」は{名詞|めいし}で、「man har vätskebrist（{水分不足|すいぶんぶそく}だ）」と{言|い}います。「törstig（のどが{渇|かわ}いた）」は{感|かん}じることですが、のどが{渇|かわ}く{前|まえ}から{水分不足|すいぶんぶそく}になっていることがあります。'})
fix('s.luftbrist.1', explanation={
    'sv': 'Luftbrist betyder att det känns som om man inte får tillräckligt med luft, fast man andas. Det kan komma av sjukdomar i luftvägarna, allergi, stark rädsla eller sjukdomar i hjärtat och lungorna. Lätt luftbrist kan komma när man tränar hårt, men plötslig och svår luftbrist är farligt, och då ska man söka vård direkt.',
    'ja': '「luftbrist」は、{呼吸|こきゅう}しているのに{十分|じゅうぶん}な{空気|くうき}が{吸|す}えないように{感|かん}じることです。{気道|きどう}の{病気|びょうき}・アレルギー・パニック・{心臓|しんぞう}や{肺|はい}の{病気|びょうき}が{原因|げんいん}になることがあります。{激|はげ}しい{運動|うんどう}で{軽|かる}い{息苦|いきぐる}しさを{感|かん}じることもありますが、{突然|とつぜん}のひどい{呼吸困難|こきゅうこんなん}は{危険|きけん}なので、すぐに{受診|じゅしん}します。'})
reading = ('Doktorn svarar', [
 'Varje lördag svarar läkaren Anders Berg på frågor från läsarna i tidningen. Den här veckan handlar många frågor om hormoner.',
 'Lisa, 52 år, skriver att hon sover dåligt och vill ha sömnmedel. Anders svarar att östrogenet minskar hos kvinnor i hennes ålder och att hormonbalansen då förändras. – Prata med din läkare. Sömnmedel är bara bra en kort tid.',
 'En pappa undrar varför hans son på fjorton år har blivit så lång och fått mörkare röst. – Det är testosteronet, svarar Anders. Det ökar mycket hos pojkar i tonåren.',
 'Maria har stress på jobbet och blir lätt arg. Anders förklarar att kroppen gör stresshormoner som adrenalin och kortisol när vi är stressade. Promenader och sömn kan sänka dem. Han säger också att godis ger en sockerkick, men att man snart blir trött igen.',
 'Sist skriver Per, som har ont i huvudet efter träningen. – Det kan vara vätskebrist, svarar Anders. Drick mer vatten. Plötslig luftbrist är något annat: då ska man ringa 112. Och nej, man kan leva bra utan gallblåsa, om du undrade det också.'],
 [ch('q1', 'detail', 'Var kan man läsa läkarens svar?', ['I tidningen', 'På vårdcentralen', 'I en bok', 'På radio'],
     'Varje lördag svarar läkaren Anders Berg på frågor från läsarna i tidningen.', '{毎週|まいしゅう}{土曜日|どようび}、{医師|いし}のアンデシュ・ベリが{新聞|しんぶん}で{読者|どくしゃ}の{質問|しつもん}に{答|こた}えます。'),
  tf('q2', 'detail', 'Anders tycker att Lisa ska ta sömnmedel länge.', False,
     'Sömnmedel är bara bra en kort tid.', '{睡眠薬|すいみんやく}がよいのは{短|みじか}い{期間|きかん}だけだ、と{言|い}っています。'),
  ch('q3', 'inference', 'Varför har sonens röst blivit mörkare?', ['Han har mer testosteron.', 'Han har vätskebrist.', 'Han har mycket kortisol.', 'Han äter för mycket godis.'],
     'Det ökar mycket hos pojkar i tonåren.', '{十代|じゅうだい}の{男|おとこ}の{子|こ}はテストステロンが{増|ふ}えるので、{声|こえ}が{低|ひく}くなります。'),
  ch('q4', 'usage', 'Vad händer efter en sockerkick?', ['Man blir snart trött igen.', 'Man sover bättre.', 'Man blir mindre stressad.', 'Man får luftbrist.'],
     'Han säger också att godis ger en sockerkick, men att man snart blir trött igen.', '{甘|あま}いもので{一時的|いちじてき}に{元気|げんき}になっても、すぐにまた{疲|つか}れてしまいます。'),
  tf('q5', 'detail', 'Vid plötslig luftbrist ska man ringa 112.', True,
     'Plötslig luftbrist är något annat: då ska man ringa 112.', '{突然|とつぜん}{息苦|いきぐる}しくなったら、112に{電話|でんわ}しなければなりません。')])
conv = ('Ni pratar om stress, sömn och hur kroppen mår.',
 ['Vad gör du när du är stressad?', 'Hur mycket vatten dricker du på en dag?',
  'Brukar du läsa frågor till läkare i tidningen eller på nätet?', 'Vad gör du om du inte kan sova?'])
v4(144, 'hormoner-och-kroppens-behov', 'Hormoner och kroppens behov', 'ホルモンと{体|からだ}に{必要|ひつよう}なもの',
   'Lär dig förstå enkla förklaringar om hormoner, stress, sömn och vätska och om när man behöver söka vård.',
   'ホルモン、ストレス、{睡眠|すいみん}、{水分|すいぶん}についてのやさしい{説明|せつめい}と、いつ{受診|じゅしん}すべきかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'kroppen'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.det-hade-du-inte-behövt.1', explanation={
    'sv': 'Man säger det när man får en present, blommor eller hjälp. Det betyder inte att man inte vill ha den, utan att man blir glad och inte hade väntat sig den.',
    'ja': 'プレゼントや{花|はな}をもらったとき、{手伝|てつだ}ってもらったときに{言|い}います。いらないという{意味|いみ}ではなく、うれしくて、{思|おも}いがけなかったという{気持|きも}ちです。'})
reading = ('Karins sista dag', [
 'Efter trettio år på vårdcentralen ska läkaren Karin gå i pension. Hennes titel är doktor, men alla kollegor säger bara Karin till henne. På fredag ska de tacka av henne med tårta och blommor.',
 'Kollegan Nils skickar ett mejl till alla: ”Vi samlar pengar till en present. Skicka gärna lite före onsdag. Tack på förhand!” Nästan alla svarar samma dag.',
 'På fredag håller Nils ett kort tacktal: – Tack ska du ha, Karin, för alla år! Du har alltid haft tid för oss, och du har alltid sagt tack när någon har hjälpt dig. Ingen har någonsin tyckt att du är otacksam. Sedan får Karin en stor bok om fåglar.',
 'Karin tittar på Nils, som har ordnat allt. – Men det hade du inte behövt! säger hon. Vad snällt av dig! Och tusen tack, alla! Hon har alltid tyckt om fåglar, och nu får hon äntligen tid att titta på dem.',
 'Till sist säger Karin några ord själv. – Tack så mycket för alla år. Jag kommer att sakna er. Men jag kommer gärna hit och fikar ibland!'],
 [ch('q1', 'detail', 'Vilken titel har Karin?', ['Doktor', 'Chef', 'Lärare', 'Professor'],
     'Hennes titel är doktor, men alla kollegor säger bara Karin till henne.', 'カリンの{肩書|かたが}きは「doktor（{医師|いし}）」ですが、{同僚|どうりょう}はみんなただ「カリン」と{呼|よ}びます。'),
  ch('q2', 'usage', 'Varför skriver Nils ”Tack på förhand!”?', ['Han tackar innan kollegorna har skickat pengar', 'Han tackar för presenten', 'Han slutar själv på jobbet', 'Han har redan fått alla pengar'],
     'Skicka gärna lite före onsdag.', 'ニルスはお{金|かね}が{集|あつ}まる{前|まえ}に、{先|さき}にお{礼|れい}を{言|い}っています。'),
  tf('q3', 'detail', 'Kollegorna tackar av Karin med tårta och blommor.', True,
     'På fredag ska de tacka av henne med tårta och blommor.', '{金曜日|きんようび}に、ケーキと{花|はな}でカリンを{送|おく}り{出|だ}します。'),
  ch('q4', 'usage', 'Vad menar Karin med ”Det hade du inte behövt”?', ['Hon blir glad och hade inte väntat sig presenten', 'Hon vill inte ha presenten', 'Hon tycker inte om boken', 'Hon vill hellre ha pengar'],
     'Vad snällt av dig!', 'すぐあとに「なんて{優|やさ}しいの！」と{言|い}っているので、カリンは{喜|よろこ}んでいます。'),
  tf('q5', 'inference', 'Karin vill träffa sina kollegor igen.', True,
     'Men jag kommer gärna hit och fikar ibland!', 'カリンは「ときどきここにお{茶|ちゃ}をしに{来|き}ますね」と{言|い}っています。')])
conv = ('En kollega slutar på jobbet, och ni ska tacka av hen.',
 ['Hur tackar man av en kollega i ditt land?', 'Vad säger du när du får en present som du inte väntade dig?',
  'Skriver du tack på förhand i mejl? Varför eller varför inte?', 'Har du någon gång hållit ett tacktal?'])
vd(89, 'tacka-for-presenter-och-hjalp', 'Tacka för presenter och hjälp', 'プレゼントや{手助|てだす}けへのお{礼|れい}',
   'Lär dig tacka på olika sätt, för en present, för hjälp eller på en avskedsfest, och veta vad olika sätt att tacka visar.',
   'プレゼントや{手助|てだす}け、{送別会|そうべつかい}などでいろいろなお{礼|れい}の{言|い}い{方|かた}ができ、それぞれの{言|い}い{方|かた}が{何|なに}を{表|あらわ}すかがわかるようになります。',
   'B1', reading, conv, tags=['samtal', 'artighet'])

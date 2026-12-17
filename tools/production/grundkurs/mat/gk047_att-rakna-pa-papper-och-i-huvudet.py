import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.växla.1 hör till m.vaxel-och-aterbetalning (Vardag) men visas på ordkortet för s.växla.2.
fix('s.växla.1', defSv='Byta pengar mot andra pengar med samma värde, till exempel en hundralapp mot mindre pengar, eller mot pengar från ett annat land.',
    defJa='お{金|かね}を{同|おな}じ{額|がく}のほかのお{金|かね}に{換|か}える。たとえば100クローナ{札|さつ}を{細|こま}かいお{金|かね}に、または{外国|がいこく}のお{金|かね}に{換|か}える。')
# s.minnessiffra.1: utan summan
fix('s.minnessiffra.1', defSv='En liten siffra som man skriver ovanför nästa kolumn när talen i en kolumn tillsammans blir tio eller mer.',
    explanation={'sv': 'När man lägger ihop tal under varandra kan svaret i en kolumn bli tio eller mer. I 38 + 45 blir 8 + 5 = 13. Då skriver man 3 under strecket och en liten etta, minnessiffran, ovanför tiotalen. Etta betyder här ett tiotal.',
                 'ja': '{数|かず}を{縦|たて}に{並|なら}べて{足|た}すとき、ある{列|れつ}の{答|こた}えが10{以上|いじょう}になることがあります。38 + 45では8 + 5 = 13になるので、{線|せん}の{下|した}に3を{書|か}き、{十|じゅう}の{位|くらい}の{上|うえ}に{小|ちい}さな1（{繰|く}り{上|あ}がりの{数字|すうじ}）を{書|か}きます。この1は{十|じゅう}が1つという{意味|いみ}です。'})
# s.produkt.3 (annan betydelse): utan koldioxid
fix('s.produkt.3', examples=[{'sv': 'Vatten är en av produkterna när gasen i spisen brinner.', 'ja': '{水|みず}は、コンロのガスが{燃|も}えるときにできる{物質|ぶっしつ}の1つです。'}])
reading = ('Att räkna på papper och i huvudet', [
 'Stora tal är svåra att räkna med i huvudet. Då kan man ställa upp talen på papper. Man skriver talen under varandra, så att entalen står i samma kolumn och tiotalen i en annan kolumn. Sedan räknar man en kolumn i taget, från höger till vänster.',
 'Titta på 38 + 45. I kolumnen för ental blir 8 + 5 = 13. Man skriver 3 under strecket och en liten etta ovanför tiotalen. Den ettan är en minnessiffra, och den betyder ett tiotal. Sedan lägger man ihop tiotalen: 1 + 3 + 4 = 8. Svaret är 83.',
 'När man räknar minus på papper, räcker ibland inte entalen. I 52 − 7 finns det bara 2 ental, och man kan inte dra ifrån 7. Då växlar man ett tiotal till tio ental. Nu har man 4 tiotal och 12 ental. 12 − 7 = 5, och svaret blir 45.',
 'Multiplikation är räknesättet gånger. I 6 × 7 = 42 är 6 och 7 faktorer, och 42 är produkten. Många lär sig små multiplikationer utantill, så att de kan räkna dem med huvudräkning.',
 'En textuppgift är skriven med ord. Till exempel: ”Karin köper 4 böcker. Varje bok kostar 35 kronor. Hur mycket betalar hon?” Man måste själv se att det är en multiplikation: 4 × 35 = 140. Efteråt kan man titta i facit och se om svaret är rätt.'],
 [ch('q1', 'detail', 'Vad betyder minnessiffran i 38 + 45?', ['Ett tiotal', 'Ett ental', 'Ett hundratal', 'Tretton'],
     'Den ettan är en minnessiffra, och den betyder ett tiotal.', 'この{小|ちい}さな1は{繰|く}り{上|あ}がりの{数字|すうじ}で、{十|じゅう}が1つという{意味|いみ}です。'),
  tf('q2', 'detail', 'När man ställer upp tal, räknar man från vänster till höger.', False,
     'Sedan räknar man en kolumn i taget, från höger till vänster.', '{右|みぎ}から{左|ひだり}へ、1{列|れつ}ずつ{計算|けいさん}します。'),
  ch('q3', 'usage', 'Vilket ord passar? ”I 6 × 7 = 42 är 42 …”', ['produkten', 'faktorn', 'kolumnen', 'minnessiffran'],
     'I 6 × 7 = 42 är 6 och 7 faktorer, och 42 är produkten.', '{掛|か}け{算|ざん}の{答|こた}えは「produkt（{積|せき}）」です。'),
  ch('q4', 'inference', 'Man räknar 63 − 8 på papper och växlar som i texten. Vad blir svaret?', ['55', '65', '45', '61'],
     'Då växlar man ett tiotal till tio ental.', '{十|じゅう}を1つ{繰|く}り{下|さ}げると、{十|じゅう}が5つと{一|いち}が13{個|こ}になります。13 − 8 = 5なので、{答|こた}えは55です。'),
  tf('q5', 'inference', 'I en textuppgift måste man själv förstå hur man ska räkna.', True,
     'Man måste själv se att det är en multiplikation: 4 × 35 = 140.', '{文章題|ぶんしょうだい}では、{掛|か}け{算|ざん}だということを{自分|じぶん}で{見|み}つけなければなりません。')])
conv = ('Ni pratar om hur ni lärde er att räkna i skolan och hur ni räknar i dag.',
 ['Ställer du upp tal på papper, eller räknar du hellre i huvudet?', 'Hur lärde du dig multiplikation i skolan i Japan?',
  'Är textuppgifter svårare än vanliga uppgifter? Varför?', 'Tittar du i facit innan eller efter du har räknat klart?'])
gk(47, 'att-rakna-pa-papper-och-i-huvudet', 'Att räkna på papper och i huvudet', '{紙|かみ}の{上|うえ}と{頭|あたま}の{中|なか}で{計算|けいさん}する',
   'Lär dig förklara hur man räknar plus, minus och gånger på papper, vad de små siffrorna betyder och hur man arbetar med en uppgift som är skriven med ord.',
   '{足|た}し{算|ざん}、{引|ひ}き{算|ざん}、{掛|か}け{算|ざん}を{紙|かみ}の{上|うえ}でどう{計算|けいさん}するか、{小|ちい}さな{数字|すうじ}が{何|なに}を{表|あらわ}すか、そして{言葉|ことば}で{書|か}かれた{問題|もんだい}にどう{取|と}り{組|く}むかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['matematik', 'räkning'])

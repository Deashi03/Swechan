import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.underliv.1', explanation={
    'sv': 'Underliv är ett försiktigt ord för den nedre delen av bålen, särskilt könsorganen. Man använder det när man vill vara tydlig men inte för direkt, till exempel hos läkaren eller på vårdcentralen. Ordet säger mer om var på kroppen något är än exakt vilken del det handlar om.',
    'ja': '「underliv」は、{胴体|どうたい}の{下|した}の{部分|ぶぶん}、{特|とく}に{生殖器|せいしょくき}を{指|さ}す{控|ひか}えめな{言葉|ことば}です。{病院|びょういん}や{診療所|しんりょうじょ}などで、はっきり{伝|つた}えたいけれど{直接的|ちょくせつてき}すぎないようにしたいときに{使|つか}います。どの{部分|ぶぶん}かを{正確|せいかく}に{言|い}うよりも、{体|からだ}のどのあたりかを{示|しめ}す{言葉|ことば}です。'})
reading = ('En lektion om kroppen', [
 'I nian har Oskars klass en lektion i biologi om kroppen och om hur man får barn. Läraren Lena börjar med att visa en bild på kroppen. – I dag pratar vi om könsorganen, säger hon. Det är inget konstigt, alla har dem.',
 'Först går hon igenom kvinnans kropp. Hon visar livmodern, de två äggstockarna och slidan. Hon förklarar att en menscykel ofta är runt fyra veckor och att ägglossningen kommer ungefär mitt i den.',
 'Sedan visar hon mannens kropp. Penis och testiklarna sitter på utsidan av kroppen. I testiklarna bildas spermier, och där görs också hormoner som förändrar kroppen i tonåren.',
 'Några elever skrattar lite, men Lena fortsätter lugnt. – Det är viktigt att kunna de riktiga orden, säger hon. Om man har ont i underlivet måste man kunna förklara det för en läkare.',
 'Till sist pratar de om preventivmedel. Lena berättar att unga kan få råd och hjälp på en ungdomsmottagning, och att man kan gå dit även om man bara har en fråga.'],
 [ch('q1', 'detail', 'I vilket ämne har klassen lektionen?', ['Biologi', 'Svenska', 'Historia', 'Idrott'],
     'I nian har Oskars klass en lektion i biologi om kroppen och om hur man får barn.', 'オスカルのクラスは{生物|せいぶつ}の{授業|じゅぎょう}で{体|からだ}について{学|まな}びます。'),
  tf('q2', 'detail', 'Ägglossningen kommer ungefär mitt i menscykeln.', True,
     'Hon förklarar att en menscykel ofta är runt fyra veckor och att ägglossningen kommer ungefär mitt i den.', '{排卵|はいらん}は{月経周期|げっけいしゅうき}のほぼ{真|ま}ん{中|なか}に{起|お}こります。'),
  ch('q3', 'detail', 'Var bildas spermier?', ['I testiklarna', 'I livmodern', 'I äggstockarna', 'I slidan'],
     'I testiklarna bildas spermier, och där görs också hormoner som förändrar kroppen i tonåren.', '{精子|せいし}は{精巣|せいそう}でつくられます。'),
  ch('q4', 'inference', 'Varför vill Lena att eleverna kan de riktiga orden?', ['Så att de kan förklara för en läkare var det gör ont.', 'Så att de får bra betyg.', 'Så att de kan skratta mindre.', 'Så att de kan bli läkare.'],
     'Om man har ont i underlivet måste man kunna förklara det för en läkare.', '{陰部|いんぶ}が{痛|いた}いときに、{医者|いしゃ}にきちんと{説明|せつめい}できるようにするためです。'),
  tf('q5', 'usage', 'Man måste vara sjuk för att gå till en ungdomsmottagning.', False,
     'Lena berättar att unga kan få råd och hjälp på en ungdomsmottagning, och att man kan gå dit även om man bara har en fråga.', '{質問|しつもん}が{一|ひと}つあるだけでも、ユースクリニックに{行|い}けます。')])
conv = ('Ni pratar om hur man lär sig om kroppen i skolan.',
 ['Hur lärde du dig om kroppen när du gick i skolan?', 'Varför är det viktigt att kunna de riktiga orden för kroppen?',
  'Vart kan unga gå med frågor om kroppen i Japan?', 'Vad tycker du är svårt att prata om med en läkare?'])
v4(136, 'fortplantningsorgan', 'Fortplantningsorgan', '{生殖器|せいしょくき}',
   'Lär dig de vanliga orden för kroppens könsorgan så att du kan förstå en lektion om kroppen och förklara besvär för en läkare.',
   '{体|からだ}の{生殖器|せいしょくき}を{表|あらわ}すふつうの{言葉|ことば}を{覚|おぼ}え、{体|からだ}についての{授業|じゅぎょう}を{理解|りかい}したり、{医者|いしゃ}に{不調|ふちょう}を{説明|せつめい}したりできるようになります。',
   'B2', reading, conv, tags=['vardag', 'kroppen', 'hälsa'])

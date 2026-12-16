import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.var-åttonde-timme.1', defSv='Med åtta timmar emellan, alltså tre gånger på 24 timmar.',
    examples=[{'sv': 'Medicinen ska tas var åttonde timme.', 'ja': 'この{薬|くすり}は8{時間|じかん}ごとに{飲|の}んでください。'}],
    explanation={'sv': 'Var åttonde timme betyder att det går åtta timmar mellan varje gång, till exempel klockan sju, tre och elva. Det blir tre gånger på 24 timmar.',
                 'ja': 'var åttonde timme は、たとえば7{時|じ}、15{時|じ}、23{時|じ}のように、8{時間|じかん}ごとにという{意味|いみ}です。24{時間|じかん}で3{回|かい}になります。'})
fix('s.dygnsdos.1', defSv='Hur mycket av ett läkemedel man tar under 24 timmar.',
    explanation={'sv': 'Dygnsdos betyder hela mängden läkemedel som man tar under 24 timmar, alltså en hel dag och natt. Om man ska ta två tabletter tre gånger om dagen är dygnsdosen sex tabletter. På förpackningen står det ofta en högsta dygnsdos, som man inte får gå över.',
                 'ja': '「dygnsdos」は、24{時間|じかん}、つまり{昼|ひる}と{夜|よる}を{合|あ}わせた1{日|にち}に{飲|の}む{薬|くすり}の{合計量|ごうけいりょう}です。1{日|にち}3{回|かい}2{錠|じょう}ずつ{飲|の}むなら、1{日量|にちりょう}は6{錠|じょう}です。{箱|はこ}には、{超|こ}えてはいけない1{日|にち}の{最大量|さいだいりょう}がよく{書|か}いてあります。'},
    usageNote={'sv': 'Dosen är det man tar en gång. Dygnsdosen är allt man tar under 24 timmar. Om man tar medicinen en gång om dagen är dosen och dygnsdosen samma.',
               'ja': 'dos は1{回|かい}に{飲|の}む{量|りょう}です。dygnsdos は24{時間|じかん}に{飲|の}む{量|りょう}の{合計|ごうけい}です。en gång om dagen（1{日|にち}1{回|かい}）{飲|の}む{薬|くすり}なら、dos と dygnsdos は{同|おな}じです。'})
fix('s.maxdos.1', explanation={'sv': 'Maxdos är den högsta dos som är säker att ta, per gång eller på 24 timmar. Om man tar mer kan läkemedlet bli farligt, även vanliga värktabletter. Därför ska man inte ta två olika mediciner med samma verksamma substans samtidigt, eftersom man då lätt går över maxdosen utan att märka det.',
    'ja': '「maxdos」は、1{回|かい}または24{時間|じかん}に{安全|あんぜん}に{飲|の}める{最大|さいだい}の{量|りょう}です。それより{多|おお}く{飲|の}むと、ふつうの{痛|いた}み{止|ど}めでも{危険|きけん}になることがあります。そのため、{同|おな}じ{有効成分|ゆうこうせいぶん}を{含|ふく}む{別|べつ}の{薬|くすり}を{同時|どうじ}に{飲|の}んではいけません。{気|き}づかないうちに{最大量|さいだいりょう}を{超|こ}えてしまいやすいからです。'})
fix('s.egenvård.1', explanation={'sv': 'Egenvård betyder att man tar hand om sig själv när man är lite sjuk, till exempel vilar, dricker mycket och köper medicin utan recept. Vården ger ofta råd om egenvård vid lättare besvär. På Vårdguiden finns många sådana råd.',
    'ja': '「egenvård」は、{少|すこ}し{具合|ぐあい}が{悪|わる}いときに、{休|やす}む・{水分|すいぶん}をたくさんとる・{処方箋|しょほうせん}なしで{薬|くすり}を{買|か}うなど、{自分|じぶん}で{自分|じぶん}の{世話|せわ}をすることです。{軽|かる}い{症状|しょうじょう}のときは、{医療機関|いりょうきかん}がよくセルフケアの{助言|じょげん}をします。Vårdguidenにはそういうアドバイスがたくさんあります。'})

reading = ('Medicin i tio dagar', [
 'Leo har haft ont i halsen och feber i flera dagar. Läkaren ger honom en medicin som han ska ta i tio dagar. – Det är viktigt att du tar alla tabletter, även om du mår bättre, säger hon.',
 'På förpackningen står det: en tablett var åttonde timme. Varje tablett innehåller 500 milligram. Dygnsdosen blir alltså tre tabletter. Aiko skriver upp tiderna på en lapp på kylskåpet: sju, tre och elva.',
 'Läkaren säger också att intervallet mellan doserna ska vara ungefär lika långt. Leo ska inte ta två tabletter nära varandra, och han får aldrig gå över maxdosen.',
 'En dag råkar Leo glömma en dos. – Ska jag ta dubbel dos nästa gång? frågar han. – Nej, säger Erik. Det står på lappen från läkaren. Ta nästa tablett som vanligt. För mycket medicin kan bli en överdos.',
 'Under tiden gör Leo också egenvård. Han vilar, dricker mycket te med honung och äter glass för halsen. Efter en vecka är han nästan frisk, men han tar ändå alla tabletter.',
 ], [
  ch('q1', 'detail', 'Hur många tabletter tar Leo på en dag?', ['Tre', 'En', 'Två', 'Sex'],
     'Dygnsdosen blir alltså tre tabletter.', '1{日量|にちりょう}は3{錠|じょう}です。'),
  ch('q2', 'detail', 'Varför skriver Aiko en lapp på kylskåpet?', ['För att komma ihåg tiderna för medicinen', 'För att handla mat', 'För att skriva till läkaren', 'För att Leo ska göra läxor'],
     'Aiko skriver upp tiderna på en lapp på kylskåpet: sju, tre och elva.', 'アイコは{薬|くすり}を{飲|の}む{時間|じかん}を{冷蔵庫|れいぞうこ}のメモに{書|か}きます。'),
  tf('q3', 'usage', 'Leo ska ta dubbel dos om han har glömt en tablett.', False,
     'Ta nästa tablett som vanligt.', '{飲|の}み{忘|わす}れても、{次|つぎ}はいつもどおり1{錠|じょう}だけ{飲|の}みます。'),
  ch('q4', 'inference', 'Vad är Leos egenvård?', ['Han vilar och dricker mycket.', 'Han går till läkaren varje dag.', 'Han tar fler tabletter.', 'Han går till skolan.'],
     'Han vilar, dricker mycket te med honung och äter glass för halsen.', 'レオは{休|やす}んで、はちみつ{入|い}りのお{茶|ちゃ}をたくさん{飲|の}み、のどのためにアイスを{食|た}べます。'),
  tf('q5', 'detail', 'Leo slutar ta medicinen när han mår bättre.', False,
     'Efter en vecka är han nästan frisk, men han tar ändå alla tabletter.', 'レオは1{週間後|しゅうかんご}にはほとんど{治|なお}っていましたが、それでも{全部|ぜんぶ}の{錠剤|じょうざい}を{飲|の}みます。'),
 ])
conv = ('Ni pratar om att ta medicin och om att ta hand om sig själv när man är sjuk.',
 ['Hur kommer du ihåg att ta medicin?', 'Läser du alltid vad som står på förpackningen?', 'Vad gör du för egenvård när du är förkyld?', 'Är det lätt eller svårt att köpa medicin i Japan och i Sverige?'])
v2(57, 'hur-mycket-medicin-och-hur-ofta', 'Hur mycket medicin och hur ofta', '{薬|くすり}の{量|りょう}と{回数|かいすう}',
   'Lär dig förstå hur mycket medicin du ska ta och hur ofta, och vad du gör om du har glömt en gång.',
   '{薬|くすり}をどれだけ、どのくらいの{間隔|かんかく}で{飲|の}むか、{飲|の}み{忘|わす}れたらどうするかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'medicin'])

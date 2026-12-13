import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.delbar.2 (från m.tabletter-och-kapslar): utan division
fix('s.delbar.2',
    explanation={'sv': 'Ett tal är delbart med ett annat tal om det går jämnt upp när man delar, utan att något blir över. 15 är delbart med 3 och med 5, men inte med 2. Alla jämna tal är delbara med 2. Man säger ”delbart med”. Delbar används mest i matematik, men gå jämnt upp säger man också i vardagen.',
                 'ja': 'ある{数|かず}を{別|べつ}の{数|かず}で{割|わ}って{余|あま}りが{出|で}ないとき、「delbar med（〜で{割|わ}り{切|き}れる）」と{言|い}います。15は3でも5でも{割|わ}り{切|き}れますが、2では{割|わ}り{切|き}れません。{偶数|ぐうすう}はすべて2で{割|わ}り{切|き}れます。「delbart med」の{形|かたち}でよく{使|つか}います。「delbar」は{主|おも}に{数学|すうがく}で{使|つか}いますが、「gå jämnt upp」は{日常|にちじょう}でも{使|つか}います。'},
    usageNote={'sv': 'Man säger delbart med: 12 är delbart med 3. I vardagen säger man oftare att det går jämnt upp: 12 delat med 3 går jämnt upp.',
               'ja': '「delbart med」の{形|かたち}で{使|つか}います：12 är delbart med 3（12は3で{割|わ}り{切|き}れる）。ふだんは「gå jämnt upp（{割|わ}り{切|き}れる）」という{言|い}い{方|かた}のほうがよく{使|つか}われます：12 delat med 3 går jämnt upp。'})
# s.undantag.1 (från m.morgon-och-kvallsvanor): utan godis; Sara i stället för Erik som främling. s.undantag.2: utan filen
fix('s.undantag.1',
    examples=[{'sv': 'Jag dricker aldrig kaffe på kvällen, men i dag gör jag ett undantag.', 'ja': '{私|わたし}は{夜|よる}にコーヒーを{飲|の}みませんが、{今日|きょう}は{例外|れいがい}です。'},
              {'sv': 'Alla kom, med undantag av Sara.', 'ja': 'サラ{以外|いがい}はみんな{来|き}ました。'}],
    explanation={'sv': 'Ett undantag är något som inte följer den vanliga regeln. Om man aldrig dricker kaffe på kvällen men gör det på en fest, är festen ett undantag. Man säger ofta att det finns ett undantag från en regel.',
                 'ja': '「undantag」は、ふつうの{決|き}まりに{当|あ}てはまらないことです。{夜|よる}にコーヒーを{飲|の}まない{人|ひと}がパーティーでだけ{飲|の}むなら、そのパーティーは{例外|れいがい}です。「ett undantag från en regel（{規則|きそく}の{例外|れいがい}）」のようによく{言|い}います。'})
fix('s.undantag.2', examples=[
    {'sv': 'Koden tar hand om undantaget, så att appen inte stängs.', 'ja': 'コードが{例外|れいがい}を{処理|しょり}するので、アプリは{閉|と}じません。'},
    {'sv': 'Ett undantag uppstod när appen inte hittade det som den letade efter.', 'ja': 'アプリが{探|さが}していたものを{見|み}つけられなかったため、{例外|れいがい}が{発生|はっせい}しました。'}])
reading = ('Delare, multipler och primtal', [
 'Ett tal är delbart med ett annat tal om det går jämnt upp när man delar. Talet 12 är delbart med 3, eftersom 12 delat med 3 är 4 och ingenting blir över. Men 12 är inte delbart med 5. Då blir det 2 över.',
 'Om 12 är delbart med 3, säger man att 3 är en delare till 12. Delarna till 12 är 1, 2, 3, 4, 6 och 12. Samtidigt är 12 en multipel av 3. Multiplerna av 3 får man om man tar 3 en gång, två gånger, tre gånger och så vidare: 3, 6, 9, 12, 15. Talet 24 är dubbelt så stort som 12, och det är också en multipel av 3. Varannan multipel av 3 är jämn: 6, 12, 18 och så vidare.',
 'Ett primtal är ett heltal större än 1 som bara har två delare: 1 och talet självt. Talen 2, 3, 5, 7 och 11 är primtal. Talet 9 är inte ett primtal, eftersom det är delbart med 3. Talet 1 är inte heller ett primtal.',
 'Varannat heltal är jämnt, och alla jämna tal är delbara med 2. Därför är nästan alla primtal udda. Det finns bara ett undantag: talet 2. Det är det enda jämna primtalet.',
 'På många gator i Sverige har husen udda husnummer på ena sidan och jämna på den andra. Om man går längs gatan och jämför husnumren, ser man att de kommer i ordning. Huset med nummer 15 kommer efter huset med nummer 13, eftersom 15 är större än 13.'],
 [ch('q1', 'detail', 'Vilka tal är delare till 12, enligt texten?', ['1, 2, 3, 4, 6 och 12', '3, 6, 9 och 12', '2, 3, 5 och 7', '12, 24 och 36'],
     'Delarna till 12 är 1, 2, 3, 4, 6 och 12.', '12の{約数|やくすう}は1、2、3、4、6、12です。'),
  tf('q2', 'inference', 'Talet 15 är ett primtal.', False,
     'Ett primtal är ett heltal större än 1 som bara har två delare: 1 och talet självt.', '15は1と15のほかに、3と5でも{割|わ}り{切|き}れるので、{素数|そすう}ではありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Talet 2 är ett …: det är det enda jämna primtalet.”', ['undantag', 'husnummer', 'delare', 'multipel'],
     'Det finns bara ett undantag: talet 2.', '{素数|そすう}はほとんど{奇数|きすう}ですが、2だけは{例外|れいがい}です。'),
  tf('q4', 'detail', 'Talet 12 är delbart med 5.', False,
     'Men 12 är inte delbart med 5.', '12は5で{割|わ}り{切|き}れません。2{余|あま}ります。'),
  ch('q5', 'inference', 'Vilket tal är en multipel av 3?', ['18', '16', '20', '25'],
     'Multiplerna av 3 får man om man tar 3 en gång, två gånger, tre gånger och så vidare: 3, 6, 9, 12, 15.', '18は3の6{倍|ばい}なので、3の{倍数|ばいすう}です。ほかの{数|かず}は3で{割|わ}り{切|き}れません。')])
conv = ('Ni pratar om tal som går att dela och om tal som finns runt omkring er.',
 ['Hur fungerar husnummer i Japan, och hur fungerar de i Sverige?', 'Vilka delare har ditt födelseår eller din ålder?',
  'Varför kan det vara bra att veta om ett tal går att dela jämnt, till exempel när man delar mat?', 'Känner du till några regler som har ett undantag?'])
gk(28, 'delare-multipler-och-primtal', 'Delare, multipler och primtal', '{約数|やくすう}、{倍数|ばいすう}、{素数|そすう}',
   'Lär dig avgöra när ett tal går att dela med ett annat, förklara hur delare och multipler hör ihop och känna igen primtal.',
   'ある{数|かず}が{別|べつ}の{数|かず}で{割|わ}り{切|き}れるかを{判断|はんだん}し、{約数|やくすう}と{倍数|ばいすう}の{関係|かんけい}を{説明|せつめい}して、{素数|そすう}を{見分|みわ}けられるようになります。',
   'B2', reading, conv, tags=['matematik', 'tal'])

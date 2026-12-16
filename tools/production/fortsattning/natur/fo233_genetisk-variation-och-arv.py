import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.siameskatt.1', defSv='En sorts katt som är ljus på kroppen men har mörka öron, nos, tassar och svans.',
 defJa='{体|からだ}は{明|あか}るい{色|いろ}で、{耳|みみ}、{鼻先|はなさき}、{足先|あしさき}、しっぽが{黒|くろ}っぽい{猫|ねこ}の{品種|ひんしゅ}。')
fix('s.ärftlighet.1', explanation={'sv': 'Ärftlighet betyder att man kan få egenskaper eller risker från sina föräldrar genom generna. Om ens förälder har haft till exempel en sjukdom i hjärtat eller diabetes kan det betyda att man själv har större risk. Därför frågar läkaren ofta om sjukdomar i familjen. Man kan inte ändra sin ärftlighet, men man kan ändra sina vanor.',
 'ja': '「ärftlighet」は、{遺伝子|いでんし}を{通|とお}して{親|おや}から{性質|せいしつ}やリスクを{受|う}け{継|つ}ぐことです。{親|おや}が{心臓|しんぞう}の{病気|びょうき}や{糖尿病|とうにょうびょう}になったことがあれば、{自分|じぶん}もリスクが{高|たか}いかもしれません。そのため、{医師|いし}はよく{家族|かぞく}の{病気|びょうき}について{質問|しつもん}します。{遺伝|いでん}は{変|か}えられませんが、{習慣|しゅうかん}は{変|か}えられます。'})
fix('s.enäggstvilling.1', defSv='En av två tvillingar som kommer från samma äggcell och därför har samma gener.',
 explanation={'sv': 'Enäggstvillingar blir till när en äggcell, efter att den har mött en spermie, delar sig i två delar som växer till två barn. De har därför samma gener och ser ofta nästan likadana ut. Forskare studerar enäggstvillingar för att förstå vad som beror på arv och vad som beror på miljö.',
  'ja': '{一卵性双生児|いちらんせいそうせいじ}は、1つの{受精卵|じゅせいらん}が2つに{分|わ}かれ、それぞれが{子|こ}どもに{育|そだ}つことで{生|う}まれます。そのため{同|おな}じ{遺伝子|いでんし}を{持|も}ち、ほとんど{同|おな}じに{見|み}えることがよくあります。{研究者|けんきゅうしゃ}は、{何|なに}が{遺伝|いでん}によるもので{何|なに}が{環境|かんきょう}によるものかを{知|し}るために、{一卵性双生児|いちらんせいそうせいじ}を{研究|けんきゅう}します。'})
fix('s.tvåäggstvilling.1', explanation={'sv': 'Tvåäggstvillingar blir till när två äggceller möter två olika spermier ungefär samtidigt. De delar ungefär hälften av sina gener, precis som andra syskon. De kan alltså se ganska olika ut och ha olika kön.',
 'ja': '{二卵性双生児|にらんせいそうせいじ}は、2つの{卵子|らんし}が{同|おな}じころに2つの{別|べつ}の{精子|せいし}と{受精|じゅせい}して{生|う}まれます。ほかのきょうだいと{同|おな}じように、{遺伝子|いでんし}の{約半分|やくはんぶん}が{共通|きょうつう}です。そのため、かなり{違|ちが}って{見|み}えたり、{性別|せいべつ}が{違|ちが}ったりすることもあります。'})
reading = ('Gener, miljö och tvillingar', [
 'Alla människor är olika, och det beror på både arv och miljö. Arvet är generna som vi har fått från våra föräldrar. Miljön är allt som påverkar oss där vi växer upp: maten, familjen, skolan och vår livsstil. Att barn kan få egenskaper från sina föräldrar kallas ärftlighet. Därför säger man att ett barn brås på sin mamma eller sin farfar.',
 'Inom en art finns det genetisk variation. Människor, djur och växter av samma art har lite olika gener. Det är bra för arten, eftersom en del då klarar en ny sjukdom eller ett kallare klimat bättre än andra.',
 'Forskare studerar ofta tvillingar för att förstå vad som beror på arv och vad som beror på miljö. Enäggstvillingar kommer från samma äggcell och har samma gener. Tvåäggstvillingar kommer från två olika äggceller och är inte mer lika än andra syskon. Om enäggstvillingar är mer lika varandra i en egenskap än tvåäggstvillingar, har egenskapen hög ärftlighet. Men inte ens enäggstvillingar har samma fingeravtryck.',
 'Ibland styr miljön hur generna fungerar. En siameskatt har mörka öron, nos, tassar och svans. Där är kroppen lite kallare, och genen för mörk färg fungerar bara när det är kallt.',
 'Ett annat exempel är laktos, sockret i mjölk. Hos de flesta däggdjur slutar kroppen att bryta ner laktos när ungen har slutat dricka sin mammas mjölk. Många vuxna människor, till exempel i Östasien, är därför laktosintoleranta. I Nordeuropa kan de flesta vuxna ändå dricka mjölk utan problem.'],
 [ch('q1', 'detail', 'Vad menas med miljö i uttrycket arv och miljö?', ['Allt som påverkar oss där vi växer upp', 'Generna från föräldrarna', 'Bara naturen runt oss', 'Våra fingeravtryck'],
     'Miljön är allt som påverkar oss där vi växer upp: maten, familjen, skolan och vår livsstil.', '{環境|かんきょう}とは、{食|た}べ{物|もの}、{家族|かぞく}、{学校|がっこう}、ライフスタイルなど、{育|そだ}つ{場所|ばしょ}で{影響|えいきょう}を{与|あた}えるすべてのものです。'),
  ch('q2', 'usage', 'Vad betyder det att ett barn brås på sin mamma?', ['Barnet liknar sin mamma', 'Barnet bor hos sin mamma', 'Barnet är arg på sin mamma', 'Barnet har samma namn som mamman'],
     'Därför säger man att ett barn brås på sin mamma eller sin farfar.', '「brås på」は、{家族|かぞく}の{誰|だれ}かに{似|に}ているという{意味|いみ}です。'),
  tf('q3', 'detail', 'Tvåäggstvillingar har samma gener.', False,
     'Tvåäggstvillingar kommer från två olika äggceller och är inte mer lika än andra syskon.', '{二卵性双生児|にらんせいそうせいじ}は{別々|べつべつ}の{卵子|らんし}から{生|う}まれ、ふつうのきょうだいと{同|おな}じくらいしか{似|に}ていません。'),
  tf('q4', 'inference', 'Om en siameskatt bodde i ett mycket kallt rum, skulle större delar av katten kunna bli mörka.', True,
     'Där är kroppen lite kallare, och genen för mörk färg fungerar bara när det är kallt.', '{黒|くろ}い{色|いろ}の{遺伝子|いでんし}は{寒|さむ}いときだけはたらくので、{寒|さむ}い{場所|ばしょ}では{黒|くろ}い{部分|ぶぶん}が{増|ふ}えることがあります。'),
  ch('q5', 'detail', 'Var kan de flesta vuxna dricka mjölk utan problem, enligt texten?', ['I Nordeuropa', 'I Östasien', 'Överallt i världen', 'Ingenstans'],
     'I Nordeuropa kan de flesta vuxna ändå dricka mjölk utan problem.', '{北|きた}ヨーロッパでは、ほとんどの{大人|おとな}が{問題|もんだい}なく{牛乳|ぎゅうにゅう}を{飲|の}めます。')])
conv = ('Ni pratar om familj, gener och vad som formar oss.',
 ['Brås du på någon i din familj? På vilket sätt?', 'Tror du att arv eller miljö betyder mest för vem man blir?',
  'Känner du några tvillingar? Är de lika eller olika?', 'Dricker många vuxna mjölk i Japan? Vad tror du att det beror på?'])
fo(233, 'genetisk-variation-och-arv', 'Genetisk variation och arv', '{遺伝的多様性|いでんてきたようせい}と{遺伝|いでん}',
   'Lär dig förklara hur arv och miljö tillsammans formar människor och djur och vad forskare lär sig av tvillingar.',
   '{遺伝|いでん}と{環境|かんきょう}がどのように{一緒|いっしょ}に{人|ひと}や{動物|どうぶつ}をつくるのか、そして{研究者|けんきゅうしゃ}が{双子|ふたご}から{何|なに}を{学|まな}ぶのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'biologi', 'genetik'])

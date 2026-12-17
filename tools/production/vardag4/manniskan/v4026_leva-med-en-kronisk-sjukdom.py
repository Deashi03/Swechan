import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.bota.1', examples=[{'sv': 'Man kan inte bota diabetes, men man kan behandla den.', 'ja': '{糖尿病|とうにょうびょう}は{完治|かんち}できませんが、{治療|ちりょう}はできます。'}])
fix('s.kronisk.1', examples=[{'sv': 'Diabetes är en kronisk sjukdom.', 'ja': '{糖尿病|とうにょうびょう}は{慢性|まんせい}の{病気|びょうき}です。'},
                             {'sv': 'Hon har haft kronisk smärta i ryggen i flera år.', 'ja': '{彼女|かのじょ}は{何年|なんねん}も{背中|せなか}の{慢性的|まんせいてき}な{痛|いた}みがあります。'}],
    explanation={'sv': 'En kronisk sjukdom är en sjukdom som inte går över, utan som man har länge, ofta resten av livet. Exempel är diabetes och högt blodtryck. Motsatsen är en akut sjukdom, som kommer plötsligt och går över. Många kroniska sjukdomar går inte att bota, men man kan leva ett bra liv med rätt behandling.',
                 'ja': '「kronisk（{慢性|まんせい}の）」{病気|びょうき}は、{治|なお}らずに{長|なが}く、しばしば{一生|いっしょう}つきあう{病気|びょうき}です。{糖尿病|とうにょうびょう}や{高血圧|こうけつあつ}などがあります。{反対|はんたい}は「akut（{急性|きゅうせい}の）」{病気|びょうき}で、{急|きゅう}に{起|お}こって{治|なお}ります。{多|おお}くの{慢性疾患|まんせいしっかん}は{完治|かんち}しませんが、{適切|てきせつ}な{治療|ちりょう}があればよい{生活|せいかつ}を{送|おく}れます。'})
fix('s.skov.1', synonyms=[{'senseId': 's.epileptiskt-anfall.1', 'relation': 'related'}],
    explanation={'sv': 'Ett skov är en period när en sjukdom som annars är lugn blir värre en tid, för att sedan bli bättre igen. Ordet används till exempel om vissa sjukdomar i lederna, i huden och i tarmen. Mellan skoven kan man må ganska bra.',
                 'ja': '「skov」は、ふだんは{落|お}ち{着|つ}いている{病気|びょうき}がしばらく{悪|わる}くなり、またよくなる{時期|じき}のことです。ある{種|しゅ}の{関節|かんせつ}・{皮膚|ひふ}・{腸|ちょう}の{病気|びょうき}などについて{使|つか}います。{再燃|さいねん}の{合間|あいま}は{比較的|ひかくてき}{元気|げんき}に{過|す}ごせることもあります。'},
    usageNote={'sv': 'Ett skov kan vara i flera dagar eller veckor, till exempel vid MS. Ett anfall är mycket kortare, oftast bara några minuter.',
               'ja': 'skov は、たとえば MS（{多発性硬化症|たはつせいこうかしょう}）のとき、{数日|すうじつ}から{数週間|すうしゅうかん}{続|つづ}くことがあります。anfall（{発作|ほっさ}）はずっと{短|みじか}く、ふつうは{数分|すうふん}です。'})
fix('s.MS.1', defSv='En kronisk sjukdom som skadar delar av hjärnan och kan göra att man blir trött och får svårt att gå.',
    defJa='{脳|のう}の{一部|いちぶ}が{傷|きず}つき、{疲|つか}れやすくなったり{歩|ある}きにくくなったりする{慢性|まんせい}の{病気|びょうき}。',
    explanation={'sv': 'MS är en kort form av ett långt namn. Det är en sjukdom där kroppens immunförsvar skadar delar av hjärnan. Den börjar ofta när man är ung vuxen och är vanligare hos kvinnor. Symtomen kommer ofta i skov. Det finns i dag bra mediciner som gör att många med MS kan leva ett nästan vanligt liv.',
                 'ja': '「MS」は「multipel skleros（{多発性硬化症|たはつせいこうかしょう}）」の{略|りゃく}です。{体|からだ}の{免疫|めんえき}が{脳|のう}の{一部|いちぶ}を{傷|きず}つける{病気|びょうき}で、{若|わか}い{大人|おとな}のころに{始|はじ}まることが{多|おお}く、{女性|じょせい}に{多|おお}いです。{症状|しょうじょう}はよく「skov（{再燃|さいねん}）」の{形|かたち}で{現|あらわ}れます。{今|いま}ではよい{薬|くすり}があり、{多|おお}くの{患者|かんじゃ}がほとんどふつうの{生活|せいかつ}を{送|おく}れます。'})
fix('s.KOL.1', usageNote={'sv': 'En astmatiker har en sjukdom i luftrören som ofta börjar tidigt i livet och kan behandlas så att man mår bra. KOL kommer oftast efter många års rökning och blir långsamt värre.',
    'ja': 'astmatiker は{喘息|ぜんそく}のある{人|ひと}です。{喘息|ぜんそく}は{気管|きかん}の{病気|びょうき}で、{若|わか}いうちに{始|はじ}まることが{多|おお}く、{治療|ちりょう}すれば{元気|げんき}に{過|す}ごせます。KOL はたいてい{長年|ながねん}の{喫煙|きつえん}の{後|あと}に{起|お}こり、ゆっくり{悪|わる}くなります。'})
reading = ('Två samtal i fikarummet', [
 'I fikarummet på jobbet berättar Elin att hennes mamma har MS. – Hon fick sjukdomen när hon var trettio, säger Elin. Den är kronisk, så den går inte över. Men hon har lärt sig att leva med den.',
 'Mamman mår ganska bra för det mesta. Ibland får hon ett skov, och då blir hon mycket trött och har svårt att gå i några veckor. – Medicinerna kan inte bota MS, säger Elin, men de gör att skoven kommer mer sällan.',
 'Nils lyssnar. Hans farfar har KOL efter många år som rökare. – Det är också en obotlig sjukdom, säger han. Farfar blir andfådd av att gå i trappor. Men han har slutat röka nu, och han tränar med en grupp på vårdcentralen. Det lindrar en hel del.',
 '– Tänk om det fanns ett botemedel, säger Elin. – Forskarna arbetar på det, säger Nils. Men fram till dess är det viktigt med bra vård och att man inte är ensam.',
 'Elin håller med. För hennes mamma är sjukdomen livslång. Men hon reser, träffar sina vänner och arbetar lite. – Hon säger alltid att hon har MS, men att MS inte har henne, säger Elin och ler.'],
 [ch('q1', 'detail', 'Vilken sjukdom har Elins mamma?', ['MS', 'KOL', 'Diabetes', 'Högt blodtryck'],
     'I fikarummet på jobbet berättar Elin att hennes mamma har MS.', 'エリンのお{母|かあ}さんは{多発性硬化症|たはつせいこうかしょう}（MS）です。'),
  ch('q2', 'usage', 'Vad är ett skov för Elins mamma?', ['En tid när sjukdomen blir värre', 'En ny medicin', 'En resa med vänner', 'En dag när hon tränar'],
     'Ibland får hon ett skov, och då blir hon mycket trött och har svårt att gå i några veckor.', '「skov」は、{病気|びょうき}がしばらく{悪|わる}くなる{時期|じき}のことです。'),
  tf('q3', 'detail', 'Nils farfar röker fortfarande.', False,
     'Men han har slutat röka nu, och han tränar med en grupp på vårdcentralen.', 'おじいさんはもうたばこをやめました。'),
  tf('q4', 'inference', 'Träningen gör att farfar mår bättre.', True,
     'Det lindrar en hel del.', 'トレーニングで{症状|しょうじょう}がかなり{和|やわ}らぎます。'),
  ch('q5', 'inference', 'Vad menar mamman med att MS inte har henne?', ['Sjukdomen bestämmer inte över hela hennes liv.', 'Hon är frisk nu.', 'Hon vill inte prata om sjukdomen.', 'Läkarna har hittat ett botemedel.'],
     '– Hon säger alltid att hon har MS, men att MS inte har henne, säger Elin och ler.', '{病気|びょうき}はあっても、{病気|びょうき}に{人生|じんせい}を{支配|しはい}されてはいない、という{意味|いみ}です。')],
)
conv = ('Ni pratar om att leva med en sjukdom som inte går över.',
 ['Känner du någon som lever med en kronisk sjukdom? Hur klarar den personen vardagen?', 'Vad kan arbetsplatsen göra för den som är sjuk länge?',
  'Vad kan man göra själv för att lindra besvär?', 'Hur pratar man om sjukdomar i Sverige och i Japan?'])
v4(26, 'leva-med-en-kronisk-sjukdom', 'Leva med en kronisk sjukdom', '{慢性|まんせい}の{病気|びょうき}とともに{生|い}きる',
   'Lär dig prata om sjukdomar som inte går över, förstå skillnaden mellan att bota och att lindra och berätta hur man lever med en sjukdom.',
   '{治|なお}らない{病気|びょうき}について{話|はな}し、「{治|なお}す」と「{和|やわ}らげる」の{違|ちが}いを{理解|りかい}し、{病気|びょうき}とともにどう{暮|く}らすかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'sjukdomar'],
   factSources=[('MS är en kronisk sjukdom som inte kan botas, men mediciner kan göra att skoven kommer mer sällan.', '1177: MS', 'årligen'),
                ('KOL orsakas oftast av rökning och kan inte botas, men det blir bättre om man slutar röka och tränar.', '1177: KOL', 'årligen')])

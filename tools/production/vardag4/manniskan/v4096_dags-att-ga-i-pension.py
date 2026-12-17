import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.allmän-pension.1', synonyms=[{'senseId': 's.tjänstepension.1', 'relation': 'related'}],
    usageNote={'sv': 'Den allmänna pensionen kommer från staten. Garantipension är en del av den, för den som har haft liten inkomst. Pension från arbetsgivaren är inte en del av den allmänna pensionen.',
               'ja': '{公的年金|こうてきねんきん}は{国|くに}から{支払|しはら}われます。「garantipension」はその{一部|いちぶ}で、{収入|しゅうにゅう}の{少|すく}なかった{人|ひと}のためのものです。{雇用主|こようぬし}からの{年金|ねんきん}（tjänstepension）は、{公的年金|こうてきねんきん}には{含|ふく}まれません。'})
fix('s.garantipension.1', synonyms=[{'senseId': 's.tjänstepension.1', 'relation': 'related'}],
    usageNote={'sv': 'Garantipension är den del av allmän pension som är till för den som har haft låg eller ingen inkomst. Pension från arbetsgivaren får man bara om man har jobbat.',
               'ja': '「garantipension」は{公的年金|こうてきねんきん}のうち、{収入|しゅうにゅう}が{少|すく}なかったか、なかった{人|ひと}のための{部分|ぶぶん}です。{雇用主|こようぬし}からの{年金|ねんきん}（tjänstepension）は、{働|はたら}いた{人|ひと}だけがもらえます。'})
fix('s.trappa-ner.1', examples=[{'sv': 'Du måste trappa ner medicinen långsamt.', 'ja': '{薬|くすり}はゆっくり{減|へ}らしていかなければなりません。'},
    {'sv': 'Medicinen trappades ner under två veckor.', 'ja': '{薬|くすり}は2{週間|しゅうかん}かけて{少|すこ}しずつ{減|へ}らされました。'}],
    explanation={'sv': 'Att trappa ner betyder att minska steg för steg. Vissa mediciner, till exempel en del mediciner mot smärta eller oro, ska man inte sluta med på en gång, eftersom kroppen har vant sig. Då kan man må sämre. I stället minskar man dosen långsamt under några veckor, efter läkarens råd.',
                 'ja': '「trappa ner」は、{一段|いちだん}ずつ{減|へ}らすことです。{痛|いた}みや{不安|ふあん}に{使|つか}う{一部|いちぶ}の{薬|くすり}などは、{体|からだ}が{慣|な}れているので、{急|きゅう}にやめてはいけません。{具合|ぐあい}が{悪|わる}くなることがあるからです。{代|か}わりに、{医者|いしゃ}の{助言|じょげん}にしたがって{数週間|すうしゅうかん}かけてゆっくり{量|りょう}を{減|へ}らします。'})
reading = ('Olle slutar jobba', [
 'Olle har arbetat som busschaufför i Örebro i nästan fyrtio år. Nu är han 65, och i våras kom hans pensionsbesked med posten. Han satt länge vid köksbordet och räknade. Skulle pengarna räcka?',
 'Han och hans fru Eva bestämde att han skulle jobba kvar ett år till, men bara halva dagar. – Det är bra att trappa ner lite i taget, sa hans chef. Då blir det inte en så stor förändring. Efter det året skulle han ta ut pension.',
 'Eva har redan gått i pension. Hon var hemma med barnen i många år och arbetade sedan deltid. Därför får hon ganska låg allmän pension och dessutom garantipension. – Vi klarar oss, säger hon, men vi kan inte resa till Thailand varje vinter.',
 'Till slut kom den efterlängtade dagen. Kollegorna bjöd på tårta, och Olle körde sin sista tur. – Nu är jag fri som en fågel, sa han när han kom hem. Inga fler tidiga morgnar!',
 'Nu har Olle mer tid för sin mamma, som är 91 och bor på ett boende. Hennes närminne har blivit sämre, och hon upprepar sig ofta. Men hon minns allt från när hon var ung. Olle sitter gärna och lyssnar på hennes gamla historier.'],
 [ch('q1', 'detail', 'Vad gjorde Olle när pensionsbeskedet kom?', ['Han räknade på om pengarna skulle räcka.', 'Han ringde sin chef.', 'Han slängde det.', 'Han reste till Thailand.'],
     'Han satt länge vid köksbordet och räknade.', '{台所|だいどころ}のテーブルに{長|なが}い{間|あいだ}{座|すわ}って、お{金|かね}が{足|た}りるか{計算|けいさん}しました。'),
  ch('q2', 'usage', 'Vad menar chefen med att trappa ner?', ['Att minska arbetet lite i taget', 'Att gå ner för trappan', 'Att sluta direkt', 'Att jobba mer'],
     '– Det är bra att trappa ner lite i taget, sa hans chef.', '「trappa ner」は、{少|すこ}しずつ{減|へ}らすこと、ここでは{仕事|しごと}を{段階的|だんかいてき}に{減|へ}らすことです。'),
  tf('q3', 'detail', 'Eva får hög allmän pension.', False,
     'Därför får hon ganska låg allmän pension och dessutom garantipension.', '{公的年金|こうてきねんきん}は{低|ひく}く、{最低保証年金|さいていほしょうねんきん}ももらっています。'),
  tf('q4', 'inference', 'Olle tycker om att inte behöva gå upp tidigt längre.', True,
     'Inga fler tidiga morgnar!', '「もう{早起|はやお}きしなくていい」と{喜|よろこ}んでいます。'),
  ch('q5', 'detail', 'Vad minns Olles mamma bäst?', ['Det som hände när hon var ung', 'Det som hände i går', 'Vad hon åt till lunch', 'Olles nya telefonnummer'],
     'Men hon minns allt från när hon var ung.', '{若|わか}いころのことは{全部|ぜんぶ}{覚|おぼ}えています。')],
)
conv = ('Ni pratar om pension och om att bli äldre.',
 ['När skulle du vilja gå i pension? Varför?', 'Vad skulle du göra om du var fri som en fågel?',
  'Vad tycker du är bäst: att sluta direkt eller att trappa ner?', 'Hur fungerar pensionen i Japan jämfört med i Sverige?'])
v4(96, 'dags-att-ga-i-pension', 'Dags att gå i pension', '{定年退職|ていねんたいしょく}のとき',
   'Lär dig prata om att gå i pension, förstå vanliga ord om den svenska pensionen och berätta om livet efter arbetet.',
   '{定年退職|ていねんたいしょく}について{話|はな}し、スウェーデンの{年金|ねんきん}のよく{使|つか}う{言葉|ことば}を{理解|りかい}し、{仕事|しごと}をやめたあとの{生活|せいかつ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'pension', 'livet'],
   factSources=[('Garantipension är en del av den allmänna pensionen för den som har haft låg eller ingen inkomst.', 'Pensionsmyndigheten: Garantipension', 'årligen')])

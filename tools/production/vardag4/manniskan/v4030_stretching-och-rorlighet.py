import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.spänd.1', defSv='Om en muskel: hård och inte mjuk.', defJa='{筋肉|きんにく}について：{硬|かた}くて{柔|やわ}らかくない。')
fix('s.ömma.1', usageNote={'sv': 'Det som ömmar gör ont när man tar på det eller rör det. Spänd betyder i stället att en muskel är hård och inte mjuk; en spänd muskel kan ömma, men det är inte samma sak.',
    'ja': '「ömma」は、{触|さわ}ったり{動|うご}かしたりすると{痛|いた}むことです。「spänd」は{筋肉|きんにく}が{硬|かた}くて{柔|やわ}らかくないことです。こわばった{筋肉|きんにく}が{痛|いた}むこともありますが、{同|おな}じ{意味|いみ}ではありません。'})
fix('s.töja.1', synonyms=[{'senseId': 's.stretcha.1', 'relation': 'near'}],
    usageNote={'sv': 'När man pratar om träning betyder töja nästan samma sak som ett vardagligt ord från engelskan. Töja är det svenska ordet, och det används också om tyg och andra material.',
               'ja': 'トレーニングの{話|はなし}では、「töja」は{英語|えいご}から{来|き}たくだけた{言葉|ことば}（stretcha）とほぼ{同|おな}じ{意味|いみ}です。「töja」はスウェーデン{語|ご}の{言葉|ことば}で、{布|ぬの}などの{材料|ざいりょう}にも{使|つか}います。'})
reading = ('Ingrid tränar', [
 'Ingrid är sjuttiotvå år och tränar i en grupp för äldre två gånger i veckan. Hon är spänstig och går fortfarande upp för trapporna snabbare än sitt barnbarn.',
 'I dag börjar ledaren Jonas med stretching. – Töj försiktigt, säger han. Gå inte till ytterläget, bara så långt det känns bra. Ingrid är vig och kommer nästan ner till golvet med händerna.',
 'Hennes vän Eva har det svårare. Hon har ont i axeln och kan inte lyfta armen så högt. – Mitt rörelseomfång har blivit sämre, säger hon. Och nacken är spänd efter allt sittande vid datorn.',
 'Jonas visar en lugn vridning för ryggen. – Sitt rak och vrid överkroppen åt sidan, säger han. Det är bra för den som sitter mycket. Om det ömmar efteråt är det vanligt, men gör det riktigt ont ska man sluta.',
 'Efter träningen dricker de kaffe tillsammans. – Det viktiga är att vi fortsätter röra på oss, säger Ingrid. Rörelseförmågan blir sämre om man bara sitter still. Eva nickar och bestämmer sig för att komma nästa vecka också.'],
 [ch('q1', 'detail', 'Hur ofta tränar Ingrid i gruppen?', ['Två gånger i veckan', 'Varje dag', 'En gång i månaden', 'Bara på helgerna'],
     'Ingrid är sjuttiotvå år och tränar i en grupp för äldre två gånger i veckan.', 'イングリッドは{週|しゅう}に2{回|かい}、{高齢者向|こうれいしゃむ}けのグループでトレーニングしています。'),
  ch('q2', 'usage', 'Vad menar Jonas med att man inte ska gå till ytterläget?', ['Man ska inte töja så långt som det går.', 'Man ska inte gå ut ur rummet.', 'Man ska inte stå längst bak.', 'Man ska inte springa.'],
     'Gå inte till ytterläget, bara så långt det känns bra.', '{関節|かんせつ}が{動|うご}く{限界|げんかい}まで{伸|の}ばさず、{気持|きも}ちいいところまでにするという{意味|いみ}です。'),
  tf('q3', 'detail', 'Eva kan lyfta armen lika högt som förut.', False,
     '– Mitt rörelseomfång har blivit sämre, säger hon.', 'エヴァは{肩|かた}が{痛|いた}く、{可動域|かどういき}が{狭|せま}くなりました。'),
  tf('q4', 'detail', 'Om det gör riktigt ont ska man sluta med övningen.', True,
     'Om det ömmar efteråt är det vanligt, men gör det riktigt ont ska man sluta.', '{少|すこ}し{痛|いた}むのはふつうですが、ひどく{痛|いた}いときはやめるべきです。'),
  ch('q5', 'inference', 'Varför kommer Eva tillbaka nästa vecka?', ['Hon vill inte att rörelseförmågan ska bli sämre.', 'Hon vill dricka kaffe med Jonas.', 'Hon har ont i ryggen.', 'Ingrid vill att hon ska börja springa.'],
     'Rörelseförmågan blir sämre om man bara sitter still.', 'じっと{座|すわ}っているだけだと{運動能力|うんどうのうりょく}が{落|お}ちるという{話|はなし}を{聞|き}いて、また{来|く}ることにしました。')])
conv = ('Ni pratar om rörlighet, stretching och att röra på sig när man blir äldre.',
 ['Brukar du stretcha eller töja efter träningen?', 'Hur gör du om nacken eller axlarna blir spända?',
  'Känner du någon äldre som är spänstig? Vad gör den personen?', 'Hur tränar äldre människor i Japan och i Sverige?'])
v4(30, 'stretching-och-rorlighet', 'Stretching och rörlighet', 'ストレッチと{体|からだ}の{柔|やわ}らかさ',
   'Lär dig prata om hur rörlig kroppen är, förstå instruktioner vid stretching och berätta om muskler som är spända eller ömmar.',
   '{体|からだ}がどのくらい{動|うご}くかについて{話|はな}し、ストレッチの{指示|しじ}を{理解|りかい}し、こわばった{筋肉|きんにく}や{痛|いた}む{場所|ばしょ}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'kroppen', 'träning'])

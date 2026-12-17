import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Saras nya lägenhet', [
 'Sara har just flyttat till en mellanstor lägenhet i Uppsala. Hon hyr den i andra hand av en man som arbetar utomlands i ett år. Hyran är ganska hög, och i brevlådan ligger redan ett brev om en hyreshöjning i januari.',
 'På köksbordet finns en lista från mannen. Där står vilken dag sophämtningen kommer och var soprummet ligger. ”Slarva inte med soporna”, står det också. Sara läser listan två gånger.',
 'På lördag ska Sara på fest hos en kollega. Hon vill ha sina finskor, men var är de? De måste ligga någonstans i en av lådorna från flytten. Till slut hittar hon dem under sängen.',
 'Skorna är högklackade, och den ena klacken sitter löst. Sara går till en skomakare på torget. – Det tar bara tio minuter, säger han och sätter fast klacken.',
 'På festen dansar Sara hela kvällen. När hon kommer hem lagar hon en enkel middag och tänker: ”Nästa gång tar jag skor som är lättare att gå i.”'],
 [ch('q1', 'detail', 'Varför hyr Sara lägenheten i andra hand?', ['Mannen som hyr den arbetar utomlands.', 'Hon har köpt den av en kollega.', 'Hon bor där bara på lördagar.', 'Hyran är mycket låg.'],
     'Hon hyr den i andra hand av en man som arbetar utomlands i ett år.', '{一年間|いちねんかん}{外国|がいこく}で{働|はたら}く{男性|だんせい}から、また{貸|が}しで{借|か}りています。'),
  tf('q2', 'detail', 'Hyran blir lägre i januari.', False,
     'Hyran är ganska hög, och i brevlådan ligger redan ett brev om en hyreshöjning i januari.', '1{月|がつ}に{家賃|やちん}が{上|あ}がるという{手紙|てがみ}が{来|き}ています。{安|やす}くなるのではありません。'),
  ch('q3', 'usage', 'Vad vill mannen säga med ”Slarva inte med soporna”?', ['Var noga med soporna.', 'Ta ut soporna snabbt.', 'Ta inte ut några sopor.', 'Ta ut soporna på lördag.'],
     '”Slarva inte med soporna”, står det också.', '「slarva」は{雑|ざつ}にすることなので、「ごみをいいかげんにしないで」、つまり「ちゃんと{分|わ}けて{出|だ}して」という{意味|いみ}です。'),
  tf('q4', 'inference', 'Först vet Sara inte var finskorna är.', True,
     'De måste ligga någonstans i en av lådorna från flytten.', '「どこかにあるはず」と{思|おも}っているので、{最初|さいしょ}は{靴|くつ}がどこにあるか{分|わ}かりません。'),
  ch('q5', 'inference', 'Vad tycker Sara om sina finskor efter festen?', ['Det var inte lätt att gå i dem.', 'De var för stora.', 'De var för billiga.', 'De passade inte till festen.'],
     'När hon kommer hem lagar hon en enkel middag och tänker: ”Nästa gång tar jag skor som är lättare att gå i.”', '{次|つぎ}は{歩|ある}きやすい{靴|くつ}にしようと{思|おも}っているので、ハイヒールは{歩|ある}きにくかったのです。')])
conv = ('Ni pratar om att hyra bostad och om skor till fest.',
 ['Har du någon gång bott i andra hand? Hur var det?', 'Vad gör du om hyran blir högre?',
  'Vilka skor har du på en fest?', 'Hur fungerar sophämtningen där du bor?'])
v4(2, 'hyra-i-andra-hand-och-fina-skor', 'Hyra i andra hand och fina skor', 'また{貸|が}しの{部屋|へや}とおしゃれな{靴|くつ}',
   'Lär dig berätta om att hyra en bostad i andra hand, om regler för sopor och om skor till fest.',
   'また{貸|が}しで{部屋|へや}を{借|か}りること、ごみのルール、パーティー{用|よう}の{靴|くつ}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'boende', 'kläder'])

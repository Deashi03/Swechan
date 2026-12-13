import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.headset.1', defSv='Något som man har på öronen för att lyssna, med en liten mikrofon. Man använder det när man pratar i telefon eller på datorn.',
    defJa='{耳|みみ}につけて{音|おと}を{聞|き}く、{小|ちい}さなマイクがついたもの。{電話|でんわ}やパソコンで{話|はな}すときに{使|つか}う。')
fix('s.eka.1', defSv='Om ljud: komma tillbaka och höras en gång till, som i ett stort tomt rum.',
    defJa='{音|おと}が{戻|もど}ってきて、{大|おお}きな{空|から}っぽの{部屋|へや}のようにもう{一度|いちど}{聞|き}こえる。')
fix('s.pixlig.1', defSv='Om en bild: så otydlig att man ser små fyrkanter i stället för skarpa linjer.',
    explanation={'sv': 'En pixlig bild är så otydlig att man ser små fyrkanter. Det händer ofta när uppkopplingen är dålig. Ordet är vardagligt.',
    'ja': 'pixlig な{画像|がぞう}はぼやけていて、{小|ちい}さな{四角|しかく}が{見|み}えます。{接続|せつぞく}が{悪|わる}いときによく{起|お}こります。くだけた{言葉|ことば}です。'})
fix('s.skärm.1', defSv='Den hårda delen framtill på vissa mössor, som skyddar ögonen mot solen.',
    defJa='{一部|いちぶ}の{帽子|ぼうし}の{前|まえ}にある、{目|め}を{日差|ひざ}しから{守|まも}る{硬|かた}い{部分|ぶぶん}。',
    examples=[{'sv': 'Mössan har en lång skärm.', 'ja': 'その{帽子|ぼうし}はつばが{長|なが}いです。'}])
reading = ('Ett möte hemifrån', [
 'På fredagar jobbar Yuki hemma. Klockan nio har hon ett videomöte med sin grupp. Hon sätter sig vid köksbordet, startar datorn och ser sina kollegor på skärmen. Men de kan inte se henne.',
 '– Yuki, kan du sätta på kameran? säger Daniel. Yuki trycker på en knapp, och nu syns hon. – Hör du mig, Daniel? frågar hon. – Ja, men det ekar när du pratar, svarar han. Yuki hämtar sitt headset. Datorns egen mikrofon är inte så bra.',
 'Nu är ljudet bättre. Daniel börjar visa en plan för nästa månad. Men hans bild blir pixlig, och det är svårt att höra vad han säger. – Din uppkoppling är dålig, säger Yuki. Kan du stänga av kameran? Då blir ljudet bättre.',
 'Mitt i mötet börjar grannen borra i väggen. Det blir mycket bakgrundsljud i Yukis kök. Hon stänger av mikrofonen och skriver i chatten: ”Förlåt, min granne borrar. Jag lyssnar, men jag säger inget just nu.”',
 'Efter mötet dricker Yuki en kopp te. Hon tänker att det är skönt att jobba hemma, men på måndag ser hon fram emot att träffa alla på kontoret igen.'],
 [ch('q1', 'detail', 'Var sitter Yuki under mötet?', ['Vid köksbordet', 'På kontoret', 'I soffan', 'På ett kafé'],
     'Hon sätter sig vid köksbordet, startar datorn och ser sina kollegor på skärmen.', 'ユキは{台所|だいどころ}のテーブルに{座|すわ}っています。'),
  ch('q2', 'detail', 'Varför hämtar Yuki sitt headset?', ['Det ekar när hon pratar', 'Hennes kamera fungerar inte', 'Daniel ber henne om det', 'Hon vill lyssna på musik'],
     '– Ja, men det ekar när du pratar, svarar han.', 'ユキが{話|はな}すとエコーがかかるからです。'),
  tf('q3', 'usage', 'När Daniels bild är pixlig kan man se honom mycket bra.', False,
     'Men hans bild blir pixlig, och det är svårt att höra vad han säger.', '「pixlig」は{画像|がぞう}が{粗|あら}くて、はっきり{見|み}えないことです。'),
  ch('q4', 'inference', 'Varför stänger Yuki av mikrofonen?', ['De andra ska inte höra ljudet från grannen', 'Hon vill inte prata med Daniel', 'Mötet är slut', 'Hennes headset är trasigt'],
     'Det blir mycket bakgrundsljud i Yukis kök.', '{隣|となり}の{人|ひと}がドリルを{使|つか}っていて{周|まわ}りの{音|おと}がうるさいので、ほかの{人|ひと}に{聞|き}こえないようにしました。'),
  tf('q5', 'inference', 'Yuki vill jobba hemma varje dag.', False,
     'Hon tänker att det är skönt att jobba hemma, men på måndag ser hon fram emot att träffa alla på kontoret igen.', 'ユキは{在宅|ざいたく}{勤務|きんむ}もいいと{思|おも}っていますが、{月曜日|げつようび}にみんなに{会|あ}うのを{楽|たの}しみにしています。')])
conv = ('Du har ett videomöte eller ett videosamtal med vänner, och tekniken krånglar.',
 ['Vad säger du när de andra inte hör dig?', 'Vad gör du när det är mycket bakgrundsljud där du sitter?',
  'Tycker du om att ha kameran på i ett möte? Varför eller varför inte?', 'Vad är bättre: att jobba hemma eller på ett kontor?'])
vd(143, 'problem-i-videomotet', 'Problem i videomötet', 'ビデオ{会議|かいぎ}のトラブル',
   'Lär dig säga till när ljud eller bild inte fungerar i ett videomöte, och be andra göra något åt det.',
   'ビデオ{会議|かいぎ}で{音|おと}や{画像|がぞう}がうまくいかないときにそれを{伝|つた}え、{相手|あいて}に{対処|たいしょ}を{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['samtal', 'teknik', 'arbete'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.generad.1', defSv='Lite blyg och röd i ansiktet, ofta för att man har gjort något pinsamt.', defJa='{恥|は}ずかしいことをして、{少|すこ}しもじもじし、{顔|かお}が{赤|あか}くなっている。',
    explanation={'sv': 'Generad är man när man inte riktigt vet var man ska titta och kanske blir röd i ansiktet. Känslan är lättare än skam och går ofta över snabbt.', 'ja': '「generad」は、どこを{見|み}ればいいかわからず、{顔|かお}が{赤|あか}くなるかもしれないときの{気持|きも}ちです。「skam」より{軽|かる}く、たいていすぐに{消|き}えます。'})
reading = ('Dagen i tornet', [
 'Johan och hans kollegor är i skogen en dag tillsammans, och alla ska klättra upp i ett högt torn i skogen. Johan är höjdrädd, men han säger ingenting. Han vill inte vara den enda som står kvar på marken.',
 'Kollegan Anna håller i repet. – Du klarar det, säger hon. Johan vågar ta det första steget. Men när han är halvvägs upp tittar han ner. Det är skrämmande högt, och plötsligt känner han ren skräck.',
 '– Släpp inte! skriker han till Anna, mycket högt och argt. Alla på marken tittar upp. Långsamt tar han sig upp till toppen och sedan ner igen. När han står på marken är han snurrig och måste sitta ner en stund.',
 'Sedan kommer chefen fram och frågar: – Ska du klättra en gång till efter lunch? Johan blir helt ställd. Han vet inte vad han ska svara, och alla skrattar. Han blir generad och röd i ansiktet.',
 'På kvällen ligger Johan i sängen och skäms ögonen ur sig, för att han skrek åt Anna. Han skickar ett meddelande och ber om förlåtelse. Anna svarar snabbt: – Ingen fara. Jag begriper precis hur rädd du var.'],
 [ch('q1', 'detail', 'Varför säger Johan ingenting om att han är höjdrädd?', ['Han vill inte vara den enda som står kvar på marken', 'Han är inte alls rädd', 'Han har glömt det', 'Anna vet det redan'],
     'Han vill inte vara den enda som står kvar på marken.', 'ヨハンは、{一人|ひとり}だけ{地面|じめん}に{残|のこ}る{人|ひと}になりたくないのです。'),
  tf('q2', 'detail', 'Johan måste sitta ner när han har kommit ner från tornet.', True,
     'När han står på marken är han snurrig och måste sitta ner en stund.', '{地面|じめん}に{戻|もど}ると{頭|あたま}がくらくらして、しばらく{座|すわ}らなければなりません。'),
  ch('q3', 'usage', 'Vad betyder det att Johan blir ”ställd” när chefen frågar?', ['Han vet inte vad han ska säga', 'Han blir arg', 'Han ställer sig upp', 'Han blir glad'],
     'Han vet inte vad han ska svara, och alla skrattar.', '「ställd」は、{思|おも}いがけないことに{何|なん}と{言|い}えばいいかわからない{状態|じょうたい}です。ヨハンは{何|なん}と{答|こた}えればいいかわかりません。'),
  tf('q4', 'inference', 'Anna är arg på Johan efter dagen i skogen.', False,
     'Jag begriper precis hur rädd du var.', 'アンナは「どんなに{怖|こわ}かったか、よくわかる」と{答|こた}えていて、{怒|おこ}っていません。'),
  ch('q5', 'inference', 'Varför ber Johan om förlåtelse?', ['Han skrek högt och argt åt Anna', 'Han kom för sent', 'Han klättrade inte upp', 'Han släppte repet'],
     'På kvällen ligger Johan i sängen och skäms ögonen ur sig, för att han skrek åt Anna.', 'ヨハンはアンナに{向|む}かって{大声|おおごえ}で{怒|おこ}ったように{叫|さけ}んだことを、ひどく{恥|は}じています。')])
conv = ('Ni pratar om rädsla och pinsamma stunder.',
 ['Är du höjdrädd, eller är du rädd för något annat?', 'Vad har du vågat göra fast du var rädd?', 'Berätta om en gång när du blev generad.',
  'Är det lätt för dig att be om förlåtelse?'])
v3(16, 'radd-generad-och-stalld', 'Rädd, generad och ställd', '{怖|こわ}い、{恥|は}ずかしい、{言葉|ことば}に{詰|つ}まる',
   'Lär dig berätta om rädsla, pinsamma stunder och när du inte vet vad du ska säga, och be om förlåtelse efteråt.',
   '{怖|こわ}かったこと、{恥|は}ずかしかった{場面|ばめん}、{何|なん}と{言|い}えばいいかわからなかったときのことを{話|はな}し、あとで{謝|あやま}れるようになります。',
   'B1', reading, conv, tags=['känslor', 'rädsla', 'skam'])

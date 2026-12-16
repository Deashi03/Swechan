import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.biobränsle.1', defSv='Bränsle som man gör av växter, till exempel trä eller rester från skogen.')
fix('s.fuktskada.1', explanation={'sv': 'En fuktskada uppstår när vatten eller fukt kommer in i väggar, golv eller tak och inte kan torka ut. Det kan ge mögel och dålig luft, och trä i huset kan gå sönder. I gamla hus kommer fuktskador ofta av att man har använt moderna material, till exempel plastfärg eller hårda material för murar, som stänger in fukten i stället för att släppa ut den.',
 'ja': '「fuktskada」は、{水|みず}や{湿気|しっけ}が{壁|かべ}や{床|ゆか}、{屋根|やね}に{入|はい}り{込|こ}み、{乾|かわ}かないときに{起|お}こる{損傷|そんしょう}です。カビや{空気|くうき}の{悪化|あっか}の{原因|げんいん}になり、{家|いえ}の{木材|もくざい}が{傷|いた}むこともあります。{古|ふる}い{家|いえ}では、プラスチック{系|けい}の{塗料|とりょう}やセメントのような{現代|げんだい}の{材料|ざいりょう}を{使|つか}ったために、{湿気|しっけ}が{外|そと}に{出|で}られず{閉|と}じ{込|こ}められて{起|お}こることがよくあります。'})
reading = ('Värmen som kommer och värmen som försvinner', [
 'Fjärrvärme är det vanligaste sättet att värma bostäder i svenska städer. I ett stort värmeverk värms vatten, ofta med biobränsle som grenar och toppar från skogen. Det varma vattnet går sedan i en rörledning under gatorna till husen och tillbaka igen.',
 'Fjärrvärmevattnet kommer aldrig in i husets egna rör. I källaren sitter en värmeväxlare, där rören ligger tätt intill varandra. Värmen går genom metallen från det heta vattnet till husets kallare vatten, utan att vattnet blandas. Samma idé kan också användas åt andra hållet. Med fjärrkyla leds kallt vatten, till exempel från en sjö, till kontor och sjukhus som behöver kylas på sommaren.',
 'För kunderna är priset viktigt. Fjärrvärmen kommer bara från ett företag på varje ort, så det är inte lätt att byta om det kommer en stor prishöjning. Därför lönar det sig att inte släppa ut mer värme än nödvändigt.',
 'Mycket värme går förlorad genom fönster och dörrar. En liten glipa under en dörr kan släppa in mycket kall luft. Det är enkelt och billigt att täta fönster och dörrar inför vintern. Men ett hus måste också få ny luft. Om varm och fuktig luft inte kommer ut, bildas kondens på kalla ytor. Kommer fukten in i väggar och tak kan det till slut bli en fuktskada, som kan vara mycket dyr att laga.',
 'Den som säljer ett hus måste ha en energideklaration. Den görs av en expert och visar hur mycket energi huset använder och vad ägaren kan göra för att använda mindre. Den gäller i tio år.'],
 [ch('q1', 'detail', 'Vad händer i en värmeväxlare?', ['Värmen går genom metallen utan att vattnet blandas', 'Fjärrvärmevattnet går ut i husets kranar', 'Vattnet blir till kondens', 'Biobränslet eldas i källaren'],
     'Värmen går genom metallen från det heta vattnet till husets kallare vatten, utan att vattnet blandas.', '{熱|ねつ}は{水|みず}を{混|ま}ぜることなく、{金属|きんぞく}を{通|とお}って{熱|あつ}い{水|みず}から{家|いえ}の{冷|つめ}たい{水|みず}に{移|うつ}ります。'),
  tf('q2', 'detail', 'Fjärrkyla används mest i vanliga bostäder på vintern.', False,
     'Med fjärrkyla leds kallt vatten, till exempel från en sjö, till kontor och sjukhus som behöver kylas på sommaren.', '{地域冷房|ちいきれいぼう}では、{湖|みずうみ}などの{冷|つめ}たい{水|みず}を、{夏|なつ}に{冷|ひ}やす{必要|ひつよう}のある{事務所|じむしょ}や{病院|びょういん}に{送|おく}ります。'),
  ch('q3', 'usage', 'Vad kan man göra med en glipa under en dörr?', ['Täta den', 'Lufta den', 'Värmeväxla den', 'Deklarera den'],
     'Det är enkelt och billigt att täta fönster och dörrar inför vintern.', '{冬|ふゆ}の{前|まえ}に{窓|まど}やドアのすきまをふさぐのは、{簡単|かんたん}で{安|やす}くできます。'),
  ch('q4', 'inference', 'Varför är det svårt för en kund att undvika en prishöjning på fjärrvärme?', ['Det finns bara ett företag på varje ort', 'Rörledningen ligger under gatan', 'Energideklarationen gäller i tio år', 'Värmeverket eldar med biobränsle'],
     'Fjärrvärmen kommer bara från ett företag på varje ort, så det är inte lätt att byta om det kommer en stor prishöjning.', '{地域暖房|ちいきだんぼう}はそれぞれの{町|まち}で{一|ひと}つの{会社|かいしゃ}からしか{来|こ}ないので、{大|おお}きな{値上|ねあ}げがあっても{簡単|かんたん}には{会社|かいしゃ}を{変|か}えられません。'),
  tf('q5', 'inference', 'Ett hus som är helt tätt utan ny luft kan få problem med fukt.', True,
     'Om varm och fuktig luft inte kommer ut, bildas kondens på kalla ytor.', '{暖|あたた}かく{湿|しめ}った{空気|くうき}が{外|そと}に{出|で}ないと、{冷|つめ}たい{面|めん}に{結露|けつろ}ができます。')])
conv = ('Ni pratar om hur man håller värmen inne i ett hus utan att få problem med fukt.',
 ['Har du fjärrvärme där du bor? Hur vet du det?', 'Har du sett kondens på fönster hemma? När?',
  'Vad gör du för att det inte ska bli kallt inne på vintern?', 'Skulle du titta på energideklarationen om du köpte ett hus? Varför?'])
fd(194, 'fjarrvarme-fukt-och-varmeforlust', 'Fjärrvärme, fukt och värmeförlust', '{地域暖房|ちいきだんぼう}、{湿気|しっけ}と{熱損失|ねつそんしつ}',
   'Lär dig förklara hur fjärrvärme kommer till huset och hur man minskar värmeförlusten utan att få problem med fukt.',
   '{地域暖房|ちいきだんぼう}が{家|いえ}にどう{届|とど}くか、そして{湿気|しっけ}の{問題|もんだい}を{起|お}こさずに{熱|ねつ}の{損失|そんしつ}を{減|へ}らす{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'uppvärmning'],
   factSources=[('En energideklaration behövs vid försäljning och gäller i tio år', 'Boverket, lagen (2006:985) om energideklaration för byggnader', 'årligen')])

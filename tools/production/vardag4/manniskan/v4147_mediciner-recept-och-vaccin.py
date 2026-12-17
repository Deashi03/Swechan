import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.generika.1',
    examples=[{'sv': 'Man får ofta generika i stället för den dyra medicinen.', 'ja': '{高|たか}い{薬|くすり}の{代|か}わりに、ジェネリック{医薬品|いやくひん}を{渡|わた}されることがよくあります。'},
              {'sv': 'Vill du byta till generika?', 'ja': 'ジェネリック{医薬品|いやくひん}に{変|か}えますか。'}],
    explanation={'sv': 'Generika är läkemedel som har samma verksamma substans och samma effekt som ett original, men som är billigare. Det blir möjligt när ensamrätten för originalet har tagit slut. När man hämtar ut medicin i Sverige får man ofta automatiskt den billigaste likvärdiga medicinen. Man kan säga nej, men då kan man få betala mer.',
                 'ja': '「generika」は、{先発品|せんぱつひん}と{同|おな}じ{有効成分|ゆうこうせいぶん}・{同|おな}じ{効果|こうか}を{持|も}ちながら、より{安|やす}い{薬|くすり}です。{先発品|せんぱつひん}の{独占権|どくせんけん}が{切|き}れると{作|つく}れるようになります。スウェーデンで{薬|くすり}を{受|う}け{取|と}るときは、{同等|どうとう}でいちばん{安|やす}い{薬|くすり}に{自動的|じどうてき}に{替|か}えられることがよくあります。{断|ことわ}ることもできますが、その{場合|ばあい}は{多|おお}く{払|はら}うことがあります。'})
reading = ('Medicin till mormor och vaccin till Simon', [
 'Simons mormor tar sju olika mediciner. Förra månaden fick hon en läkemedelsgenomgång på vårdcentralen. Läkaren tog bort två tabletter som hon inte längre behövde.',
 'Nu hjälper Simon henne att läsa på förpackningarna. En tablett ska hon ta på fastande mage, en halvtimme före frukost. En annan ska tas i samband med måltid, annars kan hon få ont i magen. Den flytande medicinen mäter hon upp med en mätsked.',
 'Mormor undrar varför hennes tabletter har ett nytt namn. – Det är generika, förklarar Simon. Det är samma medicin, men billigare. Den ingår också i läkemedelsförmånen, så du betalar bara en del av priset.',
 'Sedan går de igenom skåpet. Simon kastar en gammal medicin vars utgångsdatum har gått ut. Resten lägger han högt upp, oåtkomligt för barnbarnen som ofta hälsar på.',
 'Själv ska Simon resa till Thailand i vår. På vaccinationsmottagningen får han veta vilka resevaccin han behöver. Han får också ett vaccinationskort som han ska ta med på resan.'],
 [ch('q1', 'detail', 'Vad hände vid mormors läkemedelsgenomgång?', ['Läkaren tog bort två tabletter.', 'Hon fick tre nya mediciner.', 'Hon fick ett resevaccin.', 'Hon fick ett vaccinationskort.'],
     'Läkaren tog bort två tabletter som hon inte längre behövde.', '{医師|いし}は、もう{必要|ひつよう}のない{錠剤|じょうざい}を2{種類|しゅるい}やめさせました。'),
  ch('q2', 'usage', 'När ska mormor ta tabletten som ska tas på fastande mage?', ['Före frukost', 'Efter middagen', 'Mitt i lunchen', 'När hon har ont i magen'],
     'En tablett ska hon ta på fastande mage, en halvtimme före frukost.', '{空腹時|くうふくじ}とは、{何|なに}も{食|た}べていないとき、ここでは{朝食|ちょうしょく}の30{分|ぷん}{前|まえ}です。'),
  tf('q3', 'detail', 'Generika är en annan sorts medicin med annan effekt.', False,
     'Det är samma medicin, men billigare.', 'ジェネリック{医薬品|いやくひん}は{同|おな}じ{薬|くすり}で、{値段|ねだん}が{安|やす}いだけです。'),
  tf('q4', 'inference', 'Simon vill att barnbarnen inte ska kunna ta medicinen.', True,
     'Resten lägger han högt upp, oåtkomligt för barnbarnen som ofta hälsar på.', '{孫|まご}たちの{手|て}が{届|とど}かないように、{薬|くすり}を{高|たか}い{所|ところ}に{置|お}きました。'),
  ch('q5', 'detail', 'Vad ska Simon ta med på resan?', ['Sitt vaccinationskort', 'Mormors mediciner', 'En mätsked', 'En läkemedelslista'],
     'Han får också ett vaccinationskort som han ska ta med på resan.', 'シモンは{旅行|りょこう}に{予防接種|よぼうせっしゅ}の{記録|きろく}カードを{持|も}っていきます。')])
conv = ('Ni pratar om att ta medicin och om vaccin före en resa.',
 ['Hur kommer du ihåg att ta din medicin?', 'Var förvarar du mediciner hemma?',
  'Vilka vaccin behöver man om man reser till Japan eller till Sverige?', 'Väljer du gärna en billigare medicin med samma effekt?'])
v4(147, 'mediciner-recept-och-vaccin', 'Mediciner, recept och vaccin', '{薬|くすり}、{処方|しょほう}、ワクチン',
   'Lär dig förstå vad som står på en medicinförpackning, hur man tar medicin rätt och vad man behöver inför en resa.',
   '{薬|くすり}の{箱|はこ}に{書|か}いてあることを{理解|りかい}し、{薬|くすり}の{正|ただ}しい{飲|の}み{方|かた}や、{旅行|りょこう}の{前|まえ}に{必要|ひつよう}なことが{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'läkemedel'])

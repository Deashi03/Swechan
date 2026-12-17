import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.omtöcknad.1', examples=[{'sv': 'Efter medicinen var han omtöcknad.', 'ja': '{薬|くすり}を{飲|の}んだあと、{彼|かれ}はぼうっとしていました。'},
    {'sv': 'Jag kände mig omtöcknad hela morgonen efter den korta natten.', 'ja': '{短|みじか}い{夜|よる}のあと、{朝|あさ}の{間|あいだ}ずっと{頭|あたま}がぼうっとしていました。'}])
fix('s.fjälla.1', usageNote={'sv': 'Torr hud är ett tillstånd där huden känns hård och torr, men att fjälla är det som händer när den torra huden lossnar i små bitar.',
    'ja': '「torr hud（{乾燥肌|かんそうはだ}）」は{肌|はだ}が{硬|かた}くかさかさした{状態|じょうたい}のことですが、「fjälla」は{乾|かわ}いた{皮膚|ひふ}が{小|ちい}さくはがれることです。'})
fix('s.halvsidig.1', examples=[{'sv': 'Halvsidig förlamning är vanligt efter en blodpropp i hjärnan.', 'ja': '{脳|のう}の{血栓|けっせん}のあとは、{片側|かたがわ}のまひがよくあります。'},
    {'sv': 'Hon kände en halvsidig domning i ansiktet.', 'ja': '{彼女|かのじょ}は{顔|かお}の{片側|かたがわ}にしびれを{感|かん}じました。'}],
    explanation={'sv': 'Halvsidig betyder att något bara gäller den ena sidan, höger eller vänster. Ordet används mest om förlamning och domningar vid en blodpropp i hjärnan. Eftersom höger del av hjärnan styr vänster sida av kroppen, och tvärtom, får en person med en skada i vänster del av hjärnan ofta förlamning på höger sida.',
                 'ja': '「halvsidig」は、{右|みぎ}か{左|ひだり}の{片側|かたがわ}だけにあるという{意味|いみ}です。おもに{脳|のう}の{血栓|けっせん}のときのまひやしびれについて{使|つか}います。{脳|のう}の{右側|みぎがわ}は{体|からだ}の{左側|ひだりがわ}を、{左側|ひだりがわ}は{右側|みぎがわ}を{動|うご}かしているので、{脳|のう}の{左側|ひだりがわ}に{損傷|そんしょう}がある{人|ひと}は、よく{体|からだ}の{右側|みぎがわ}がまひします。'})
reading = ('En helg med vården', [
 'Familjen Andersson åkte till fjällen över helgen. På vägen dit fick sonen Oskar åksjuka i bilen, och de måste stanna två gånger. Ingen var glad när de kom fram.',
 'På lördagen fick dottern Ida, sexton år, ont i huvudet. Hon har akne och har börjat med en ny medicin mot finnarna. Huden i ansiktet har blivit torr och fjällar. Dessutom känner hon sig omtöcknad. – Är det medicinen? frågar hon.',
 'Pappa Per har eksem på händerna, och det har blivit värre i den kalla luften. Han ringer 1177. Sjuksköterskan säger att de kan åka till en jourcentral i närheten, eftersom den vanliga vårdcentralen är stängd på helgen. Det är inte så allvarligt att de behöver åka till akuten.',
 'På jourcentralen tittar läkaren på Ida och säger att hon ska sluta med medicinen några dagar. Hon förklarar också vad man ska göra vid farligare symtom. – Om någon får en halvsidig domning i ansiktet eller armen ska man ringa 112 direkt, säger hon.',
 'Ida undrar om hon kan få träffa en annan läkare om hon inte håller med. – Ja, säger läkaren. Enligt patientlagen kan du ibland få en förnyad bedömning av en annan läkare. Men jag tror att du blir bra snart.'],
 [ch('q1', 'detail', 'Varför fick familjen stanna på vägen?', ['Oskar hade åksjuka.', 'Bilen gick sönder.', 'Ida hade ont i huvudet.', 'Per var trött.'],
     'På vägen dit fick sonen Oskar åksjuka i bilen, och de måste stanna två gånger.', 'オスカルが{車酔|くるまよ}いをしたので、2{回|かい}{止|と}まりました。'),
  ch('q2', 'usage', 'Vad betyder det att Ida känner sig omtöcknad?', ['Hon kan inte tänka riktigt klart.', 'Hon har ont i magen.', 'Hon är mycket glad.', 'Hon är hungrig.'],
     'Dessutom känner hon sig omtöcknad.', '「omtöcknad」は、{頭|あたま}がぼうっとしてはっきり{考|かんが}えられないことです。'),
  tf('q3', 'detail', 'Familjen åker till akuten.', False,
     'Det är inte så allvarligt att de behöver åka till akuten.', '{救急|きゅうきゅう}ではなく、{夜間|やかん}・{休日診療所|きゅうじつしんりょうじょ}に{行|い}きます。'),
  ch('q4', 'detail', 'När ska man enligt läkaren ringa 112 direkt?', ['Vid halvsidig domning i ansiktet eller armen', 'Vid åksjuka', 'Vid akne', 'Vid torr hud'],
     '– Om någon får en halvsidig domning i ansiktet eller armen ska man ringa 112 direkt, säger hon.', '{顔|かお}や{腕|うで}の{片側|かたがわ}にしびれが{出|で}たら、すぐに112に{電話|でんわ}します。'),
  tf('q5', 'inference', 'Ida har rätt att ibland be om en annan läkares bedömning.', True,
     'Enligt patientlagen kan du ibland få en förnyad bedömning av en annan läkare.', '{患者法|かんじゃほう}により、セカンドオピニオンを{受|う}けられることがあります。')],
)
conv = ('Ni pratar om att söka vård när den vanliga vårdcentralen är stängd.',
 ['Vart vänder du dig om du blir sjuk en helg?', 'Har du någon gång haft åksjuka? Vad hjälper?',
  'När tycker du att man ska åka till akuten?', 'Skulle du vilja ha en förnyad bedömning om du inte höll med läkaren? Varför?'])
v4(82, 'vardbesok-och-hudbesvar', 'Vårdbesök och hudbesvär', '{受診|じゅしん}と{肌|はだ}のトラブル',
   'Lär dig berätta om vanliga besvär som åksjuka och problem med huden, och förstå vart man vänder sig när vårdcentralen är stängd.',
   '{乗|の}り{物酔|ものよ}いや{肌|はだ}のトラブルなどよくある{不調|ふちょう}について{話|はな}し、{診療所|しんりょうじょ}が{閉|し}まっているときにどこへ{行|い}けばよいかが{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'vården'],
   factSources=[('Enligt patientlagen kan man i vissa fall få en förnyad medicinsk bedömning.', 'Patientlag (2014:821) och 1177', 'årligen')])

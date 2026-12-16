import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Vilken buss ska jag ta?', [
 'Yuki har just flyttat till Göteborg. I dag ska hon till en ny vän, Lena, som bor i en annan del av stan. Lena har skickat ett sms: ”Ta buss 16 och kliv av vid Kungsparken.”',
 'Vid stationen finns en stor hållplats med många hållplatslägen: A, B, C och flera till. Yuki vet inte varifrån bussen går. Hon frågar en äldre man.',
 '– Ursäkta, åt vilket håll går buss 16 härifrån? Mannen tittar på skylten. – Den går från läge F, säger han. Men vänta, du vill till Kungsparken? Då står du fel. Därifrån går bussen åt andra hållet.',
 'Han pekar på andra sidan gatan. – Du ska stå där, mittemot banken. Bussen går via centrum.',
 'Yuki går över gatan och väntar. Snart kommer en buss med rätt linjenummer längst fram. Hon kliver på och sätter sig vid fönstret.',
 'Hon tittar på skärmen i bussen och räknar hållplatserna. Kungsparken är inte ändstationen, så hon måste själv hålla koll på när hon ska kliva av. När hon kommer fram står Lena och vinkar vid hållplatsen.',
 ], [
  ch('q1', 'detail', 'Vilken buss ska Yuki ta?', ['Buss 16', 'Buss 6', 'Buss 61', 'Buss 4'],
     'Lena har skickat ett sms: ”Ta buss 16 och kliv av vid Kungsparken.”', 'レーナは「16{番|ばん}のバスに{乗|の}って」と{連絡|れんらく}しました。'),
  tf('q2', 'detail', 'Yuki vet direkt varifrån bussen går.', False,
     'Yuki vet inte varifrån bussen går.', 'ユキはバスがどこから{出|で}るのかわかりません。'),
  ch('q3', 'usage', 'Vad betyder det att bussen går åt andra hållet från läge F?', ['Den kör i fel riktning för Yuki.', 'Den är försenad.', 'Den går inte i dag.', 'Den är full.'],
     'Därifrån går bussen åt andra hållet.', '「åt andra hållet」は{反対|はんたい}{方向|ほうこう}という{意味|いみ}です。ユキが{行|い}きたい{方向|ほうこう}とは{逆|ぎゃく}に{走|はし}ります。'),
  ch('q4', 'detail', 'Var ska Yuki stå?', ['Mittemot banken, på andra sidan gatan', 'Vid läge F', 'Vid ändstationen', 'Inne på stationen'],
     '– Du ska stå där, mittemot banken.', 'ユキは{道|みち}の{向|む}こう{側|がわ}、{銀行|ぎんこう}の{向|む}かいに{立|た}つべきです。'),
  tf('q5', 'inference', 'Yuki måste själv hålla koll på när hon ska kliva av.', True,
     'Kungsparken är inte ändstationen, så hon måste själv hålla koll på när hon ska kliva av.', 'クングスパルケンは{終点|しゅうてん}ではないので、{自分|じぶん}で{降|お}りる{場所|ばしょ}に{気|き}をつける{必要|ひつよう}があります。'),
 ])
conv = ('Ni pratar om att hitta rätt buss eller tåg i en ny stad.',
 ['Har du stått vid fel hållplats någon gång?', 'Frågar du människor om vägen, eller använder du en app?', 'Hur vet man åt vilket håll ett tåg går i Japan?', 'Vad är svårast när man åker buss i en ny stad?'])
v2(134, 'fraga-efter-ratt-buss', 'Fråga efter rätt buss', '{正|ただ}しいバスを{尋|たず}ねる',
   'Lär dig fråga var och åt vilket håll en buss går, förstå svaret och hitta rätt hållplats i en ny stad.',
   'バスがどこからどちらへ{行|い}くかを{尋|たず}ね、{答|こた}えを{理解|りかい}して、{知|し}らない{町|まち}で{正|ただ}しい{停留所|ていりゅうじょ}を{見|み}つけられるようになります。',
   'B1', reading, conv, tags=['resor', 'kollektivtrafik', 'stad'])

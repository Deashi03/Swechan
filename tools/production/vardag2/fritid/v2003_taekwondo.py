import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.skyddsväst.2', defSv='En tjock och mjuk väst som skyddar överkroppen och magen i en kampsport.',
    defJa='{格闘技|かくとうぎ}で{上半身|じょうはんしん}とおなかを{守|まも}る、{厚|あつ}くてやわらかいベスト。')
fix('s.skyddsväst.1', defSv='En tjock och hård väst som skyddar överkroppen och magen mot kulor.',
    defJa='{銃弾|じゅうだん}から{上半身|じょうはんしん}とおなかを{守|まも}る、{厚|あつ}くて{硬|かた}いベスト。')
fix('s.elektronisk.1',
    examples=[{'sv': 'Hon spelar på ett elektroniskt piano med hörlurar på kvällen.', 'ja': '{彼女|かのじょ}は{夜|よる}、ヘッドホンをつけて{電子|でんし}ピアノを{弾|ひ}きます。'}],
    explanation={'sv': 'Elektronisk betyder att något fungerar med el och små kretsar, som en dator eller en mobil. Ett elektroniskt piano gör ljudet med kretsar, inte med strängar, och ljudet kommer ut ur en högtalare eller i hörlurar.',
                 'ja': '「elektronisk」は、コンピューターや{携帯電話|けいたいでんわ}のように、{電気|でんき}と{小|ちい}さな{回路|かいろ}で{動|うご}くという{意味|いみ}です。{電子|でんし}ピアノは{弦|げん}ではなく{回路|かいろ}で{音|おと}を{作|つく}り、{音|おと}はスピーカーやヘッドホンから{出|で}ます。'})
fix('s.sidospark.1',
    examples=[{'sv': 'Med en sidospark kan man hålla den andra på avstånd.', 'ja': '{横蹴|よこげ}りで{相手|あいて}と{距離|きょり}をとることができます。'}])

reading = ('Mias första tävling', [
 'Mia har tränat taekwondo i två år. På lördag ska hon vara med i sin första tävling, och Aiko och Erik följer med för att titta.',
 'Taekwondo är en koreansk kampsport där sparkarna är viktigast. Före matchen värmer Mia upp länge, för att kunna sparka högt utan att skada sig.',
 'Sedan tar Mia på sig skyddsväst och huvudskydd. Västen är elektronisk: den känner själv när en spark träffar tillräckligt hårt. Då får man poäng direkt, utan att domaren behöver trycka på en knapp.',
 'I matchen gör Mia en framspark och flera rundsparkar. En gång snurrar hon runt och gör en sidospark som ger en träff mitt på västen. Aiko blir alldeles tyst, och Erik ropar högt.',
 'Mia förlorar matchen, men hon är glad ändå. Tränaren förklarar att en spark mot huvudet ger fler poäng än en spark mot västen.',
 'På vägen hem vill Erik prova något lugnare. – Jag tror att jag börjar spela padel i stället, skrattar han.',
 ], [
  ch('q1', 'detail', 'Varför värmer Mia upp länge före matchen?', ['För att kunna sparka högt utan att skada sig', 'För att domaren säger det', 'För att västen är tung', 'För att det är kallt ute'],
     'Före matchen värmer Mia upp länge, för att kunna sparka högt utan att skada sig.', '{高|たか}く{蹴|け}ってもけがをしないように、{長|なが}くウォーミングアップをします。'),
  ch('q2', 'usage', 'Vad gör den elektroniska västen?', ['Den känner när en spark träffar hårt nog', 'Den lyser när matchen börjar', 'Den visar hur lång tid som är kvar', 'Den gör västen lättare'],
     'Västen är elektronisk: den känner själv när en spark träffar tillräckligt hårt.', '{電子|でんし}ベストは、{蹴|け}りが{十分|じゅうぶん}{強|つよ}く{当|あ}たったことを{自分|じぶん}で{感知|かんち}します。'),
  ch('q3', 'detail', 'Vilken spark gör Mia när hon snurrar runt?', ['En sidospark', 'En framspark', 'En rundspark', 'Ingen spark'],
     'En gång snurrar hon runt och gör en sidospark som ger en träff mitt på västen.', '{回転|かいてん}して{横蹴|よこげ}りをし、ベストの{真|ま}ん{中|なか}にヒットさせます。'),
  tf('q4', 'detail', 'Mia vinner sin första match.', False,
     'Mia förlorar matchen, men hon är glad ändå.', 'ミアは{試合|しあい}に{負|ま}けましたが、それでもうれしそうです。'),
  tf('q5', 'inference', 'Erik tycker att taekwondo ser lite för hårt ut för honom.', True,
     '– Jag tror att jag börjar spela padel i stället, skrattar han.', 'エリックはもっと{穏|おだ}やかなスポーツを{試|ため}したいと{思|おも}い、パデルを{始|はじ}めると{冗談|じょうだん}を{言|い}います。'),
 ])
conv = ('Ni pratar om kampsporter och andra sporter som man kan börja med.',
 ['Har du provat någon kampsport? Hur var det?', 'Vilka kampsporter är populära i Japan och i Sverige?', 'Vad tycker du om elektroniska västar som räknar poäng?', 'Vilken sport skulle du vilja börja med nu?'])
v2(3, 'taekwondo', 'Taekwondo', 'テコンドー',
   'Lär dig berätta om en taekwondotävling: vilka sparkar man gör, vilket skydd man har och hur man får poäng.',
   'テコンドーの{試合|しあい}について、どんな{蹴|け}りをするか、どんな{防具|ぼうぐ}をつけるか、どうやって{点|てん}が{入|はい}るかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'kampsport'])

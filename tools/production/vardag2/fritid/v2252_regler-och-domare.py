import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.visa-ut.1', examples=[{'sv': 'Läraren visade ut honom ur rummet.', 'ja': '{先生|せんせい}は{彼|かれ}を{部屋|へや}から{追|お}い{出|だ}しました。'}])
fix('s.protest.2', explanation={'sv': 'I en tävling kan ett lag eller en idrottare lämna in en protest om de tycker att något har gått fel, till exempel om en motståndare har spelat utan licens. Protesten ska vara skriftlig och skickas in i tid. Det är inte samma sak som att överklaga: man överklagar ett beslut som redan har fattats, till exempel att en spelare stängs av.',
    'ja': '{大会|たいかい}では、たとえば{相手|あいて}がライセンスなしで{出場|しゅつじょう}していたなど、{何|なに}かがおかしいと{思|おも}ったチームや{選手|せんしゅ}が{抗議|こうぎ}を{申|もう}し{立|た}てることができます。{抗議|こうぎ}は{書面|しょめん}で、{期限内|きげんない}に{出|だ}さなければなりません。これは「överklaga（{不服|ふふく}を{申|もう}し{立|た}てる）」とは{違|ちが}います。「överklaga」は、{選手|せんしゅ}の{出場停止|しゅつじょうていし}など、すでに{出|で}た{決定|けってい}に{不服|ふふく}を{申|もう}し{立|た}てることです。'})

reading = ('Utan domare ingen match', [
 'Ali är sexton år och dömer innebandymatcher för barn på helgerna. Han har gått en kurs för unga domare och har en egen visselpipa. – Det viktigaste är att kunna reglerna, säger han.',
 'I innebandy är det inte tillåtet att spela bollen med huvudet, och det är förbjudet att slå på någon annans klubba. När någon bryter mot reglerna brukar Ali blåsa av, och det andra laget får ett frislag. Om det är grovt kan Ali visa ut spelaren i två minuter. En tidtagare vid bordet stoppar klockan.',
 'På kvällen tittar Ali på fotboll på tv. Där finns en domare och två linjedomare med flaggor. En spelare får gult kort som varning och senare ett gult kort till. Två gula kort i samma match blir ett rött kort, så domaren måste visa ut honom.',
 'Efter ett rött kort kan spelaren inte vara med i nästa match. Samma vecka beslutar förbundet att stänga av en annan spelare i tre matcher, efter ett slag mot en motståndare. Hans klubb vill överklaga beslutet. Ett annat lag lämnar in en protest, eftersom motståndarna spelade med en spelare utan licens.',
 'Ali tycker att det är roligt att döma, men det är jobbigt när föräldrar skriker. – Det är lätt att klaga på domaren från soffan, säger han. Utan domare blir det ingen match. Hans pappa berättar att den som dömer i ringen i sumo heter gyoji. Han har fina kläder och en platt solfjäder av trä, gunbai, i stället för en visselpipa.',
 ], [
  ch('q1', 'detail', 'Vad säger Ali är det viktigaste för en domare?', ['Att kunna reglerna', 'Att springa fort', 'Att ha en dyr visselpipa', 'Att vara snäll mot alla'],
     '– Det viktigaste är att kunna reglerna, säger han.', 'ルールを{知|し}っていることです。'),
  ch('q2', 'detail', 'Vad är inte tillåtet i innebandy?', ['Att spela bollen med huvudet', 'Att springa med bollen', 'Att passa bakåt', 'Att byta spelare'],
     'I innebandy är det inte tillåtet att spela bollen med huvudet, och det är förbjudet att slå på någon annans klubba.', 'ボールを{頭|あたま}で{扱|あつか}うことは{認|みと}められていません。'),
  ch('q3', 'usage', 'Vad betyder det att domaren måste visa ut fotbollsspelaren?', ['Han måste lämna planen.', 'Han får en varning men spelar vidare.', 'Han får skjuta en straff.', 'Han ska visa andra var utgången är.'],
     'Två gula kort i samma match blir ett rött kort, så domaren måste visa ut honom.', '{選手|せんしゅ}はフィールドから{出|で}なければならない、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Ali dömer matcher för vuxna i fotboll.', False,
     'Ali är sexton år och dömer innebandymatcher för barn på helgerna.', 'アリが{審判|しんぱん}をするのは{子|こ}どものフロアボールの{試合|しあい}です。'),
  tf('q5', 'inference', 'Ali tycker att domare ofta får mycket kritik.', True,
     'Ali tycker att det är roligt att döma, men det är jobbigt när föräldrar skriker.', '{親|おや}が{叫|さけ}ぶのはつらいと{言|い}っているので、{審判|しんぱん}は{批判|ひはん}されやすいと{感|かん}じています。'),
 ])
conv = ('Ni pratar om regler och domare i olika sporter.',
 ['Har du någon gång dömt en match eller varit funktionär? Hur var det?', 'Vilken regel i din favoritsport tycker du är svårast att förstå?', 'Varför tror du att föräldrar ibland blir arga på domare?', 'Vad vet du om domare i japanska sporter, till exempel sumo eller baseboll?'])
v2(252, 'regler-och-domare', 'Regler och domare', 'ルールと{審判|しんぱん}',
   'Hur regler fungerar i lagsporter och vad domaren gör: att blåsa av, visa kort, döma straff och visa ut spelare. Du lär dig också att tala om vad som är tillåtet och förbjudet och om vad som händer efter en match, när en spelare stängs av eller en klubb vill överklaga.',
   'チームスポーツのルールのしくみと、{審判|しんぱん}の{仕事|しごと}（{笛|ふえ}を{吹|ふ}いてプレーを{止|と}める、カードを{出|だ}す、PK（ペナルティキック）を{与|あた}える、{選手|せんしゅ}を{退場|たいじょう}させる）を{学|まな}びます。{何|なに}が{認|みと}められていて{何|なに}が{禁止|きんし}されているか、そして{試合後|しあいご}に{選手|せんしゅ}が{出場停止|しゅつじょうていし}になったり、クラブが{不服|ふふく}を{申|もう}し{立|た}てたりするときのことも{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'regler', 'tävling'],
   factSources=[('I fotboll visar domaren gult kort som varning och rött kort när en spelare visas ut; två gula kort i samma match ger rött kort. Linjedomarna heter officiellt assisterande domare.', 'IFAB:s spelregler för fotboll, regel 6 och 12 (Svenska Fotbollförbundets svenska utgåva)', 'årligen'),
     ('I innebandy får man inte spela bollen med huvudet eller slå på en motståndares klubba, och domaren kan visa ut en spelare i två minuter.', 'Spelregler för innebandy (Svenska Innebandyförbundet, IFF:s regler)', 'årligen')])

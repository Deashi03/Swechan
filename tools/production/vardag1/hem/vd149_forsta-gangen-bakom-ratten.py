import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.ratt.2', defSv='En rund knapp på en apparat som man vrider på för att ställa in något, till exempel hur högt det låter.',
    defJa='{音|おと}の{大|おお}きさなどを{調整|ちょうせい}するために{回|まわ}す、{機械|きかい}の{丸|まる}いつまみ。')
fix('s.broms.2', defSv='En stor insekt som biter människor och djur, mest på sommaren.',
    defJa='{夏|なつ}に{多|おお}い、{人|ひと}や{動物|どうぶつ}をかむ{大|おお}きな{虫|むし}。')
fix('s.bagagelucka.1', defSv='Den del längst bak på bilen som man öppnar när man ska lägga in väskor.',
    defJa='かばんなどを{入|い}れるときに{開|あ}ける、{車|くるま}のいちばん{後|うし}ろの{部分|ぶぶん}。')
reading = ('Sofia övar att köra', [
 'Sofia är 17 år och övar att köra bil. En lördag i januari ska hon köra med sin mamma Eva till mormor. Hennes lillebror Albin sitter i baksätet, och i bagageluckan ligger en stor kartong med mat.',
 'Det har snöat i natt. Först sätter Sofia på motorn och tar bort snön från vindrutan. Sedan sätter hon sig bakom ratten och tittar i båda sidospeglarna. – Bra, säger Eva. Nu kan du köra.',
 'Sofia trycker försiktigt på gaspedalen, och bilen börjar rulla. Vid kyrkan sätter hon på blinkers och svänger till vänster. Efter en stund börjar det snöa igen, så hon sätter på vindrutetorkarna.',
 'Plötsligt springer en katt ut på vägen. Sofia trycker hårt på bromsen, och bilen stannar. Katten springer vidare in i en trädgård. – Bra gjort! säger Eva. Du körde inte för fort, och därför kunde du stanna.',
 'När de kommer fram har mormor gjort varm choklad. – Hur gick det? frågar hon. – Sofia kör bättre än mamma, säger Albin från baksätet. Alla skrattar, utom Eva.'],
 [ch('q1', 'detail', 'Var sitter Albin?', ['I baksätet', 'Bredvid Sofia', 'Bakom ratten', 'Hos mormor'],
     'Hennes lillebror Albin sitter i baksätet, och i bagageluckan ligger en stor kartong med mat.', 'アルビンは{後部|こうぶ}{座席|ざせき}に{座|すわ}っています。'),
  ch('q2', 'usage', 'Vad gör Sofia innan hon svänger?', ['Hon sätter på blinkers.', 'Hon trycker på bromsen.', 'Hon sätter på vindrutetorkarna.', 'Hon öppnar bagageluckan.'],
     'Vid kyrkan sätter hon på blinkers och svänger till vänster.', '{教会|きょうかい}のところで{曲|ま}がる{前|まえ}に、ウインカーを{出|だ}します。'),
  tf('q3', 'detail', 'Sofia sätter på vindrutetorkarna för att det regnar.', False,
     'Efter en stund börjar det snöa igen, så hon sätter på vindrutetorkarna.', '{雨|あめ}ではなく、また{雪|ゆき}が{降|ふ}り{始|はじ}めたのでワイパーをつけます。'),
  tf('q4', 'inference', 'Eva tycker att Sofia gjorde rätt när katten sprang ut.', True,
     '– Bra gjort! säger Eva.', 'エヴァは「よくやった！」と{言|い}って、ソフィアをほめています。'),
  ch('q5', 'inference', 'Varför skrattar inte Eva?', ['Albin säger att Sofia kör bättre än hon.', 'Hon är trött efter resan.', 'Hon tycker inte om choklad.', 'Bilen har gått sönder.'],
     '– Sofia kör bättre än mamma, säger Albin från baksätet.', 'アルビンが「ソフィアはママより{運転|うんてん}がうまい」と{言|い}ったので、エヴァだけは{笑|わら}いません。')])
conv = ('Ni pratar om bilar och om att köra: hur man lär sig, vad som är svårt och hur det är på vintern.',
 ['Kör du bil? Hur lärde du dig att köra?', 'Vad är svårast när man kör på vintern?',
  'Vem satt bakom ratten när du var liten och åkte bil med familjen?', 'Hur är det att köra bil i Japan jämfört med Sverige?'])
vd(149, 'forsta-gangen-bakom-ratten', 'Första gången bakom ratten', '{初|はじ}めてハンドルを{握|にぎ}る',
   'Lär dig prata om bilens delar och berätta vad du gör när du kör, till exempel när du svänger eller stannar.',
   '{車|くるま}の{部分|ぶぶん}について{話|はな}し、{曲|ま}がるときや{止|と}まるときなど、{運転|うんてん}するときに{何|なに}をするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['bil', 'trafik', 'vardag'])

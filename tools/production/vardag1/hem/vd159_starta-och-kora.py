import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.spänna-fast-sig.1', defSv='Göra så att man sitter fast i stolen i en bil, så att man inte skadas om något händer.',
    defJa='{何|なに}かあったときにけがをしないよう、{車|くるま}の{座席|ざせき}に{体|からだ}を{固定|こてい}する（シートベルトを{締|し}める）。')
fix('s.körfält.1', usageNote={'sv': 'I vardagen säger man oftare byta fil än byta körfält.',
    'ja': 'ふだんは「byta körfält」より「byta fil」（{車線|しゃせん}を{変|か}える）と{言|い}うことが{多|おお}いです。'})
fix('s.byta-fil.1', examples=[{'sv': 'Använd blinkers när du ska byta fil.', 'ja': '{車線|しゃせん}を{変|か}えるときはウインカーを{出|だ}してください。'}],
    explanation={'sv': 'Om man vill byta fil ska man först titta i backspegeln och sedan använda blinkers. I uttrycket byta fil betyder det sista ordet samma sak som körfält.',
                 'ja': '{車線|しゃせん}を{変|か}えたいときは、まずバックミラーを{見|み}て、それからウインカーを{出|だ}します。「byta fil」の「fil」は「körfält」（{車線|しゃせん}）と{同|おな}じ{意味|いみ}です。'})
reading = ('Första långa resan', [
 'Naoko tog körkort i höstas. Nu ska hon för första gången köra långt, till Göteborg. Hennes vän Lars sitter bredvid henne, och Saki sitter i baksätet.',
 'Alla spänner fast sig. – Nu ska jag starta motorn, säger Naoko. Hon tittar bakåt och backar försiktigt ut från parkeringen. Sedan kör de ut på den stora vägen.',
 'Efter en stund kommer de fram till en gammal bil som kör mycket långsamt. – Ska jag köra om den? frågar Naoko. – Ja, men titta i spegeln först, säger Lars. Hon sätter på blinkers för att byta fil. Men i det vänstra körfältet kommer en bil fort. Naoko väntar lite. Sedan gasar hon och kör förbi den gamla bilen.',
 'Vid ett kafé stannar de för att fika. Naoko parkerar och drar åt handbromsen. – Du är en bra förare, säger Saki. – Tack, säger Naoko. Men det var svårare än jag trodde.',
 'Efter fikat sätter sig Lars bakom ratten. Naoko sitter bredvid och tittar ut på skogen. Hon tycker att det är skönt att bara åka med en stund.'],
 [ch('q1', 'detail', 'Hur länge har Naoko haft körkort?', ['Sedan i höstas', 'I många år', 'Sedan i går', 'Hon har inte körkort.'],
     'Naoko tog körkort i höstas.', 'ナオコは{去年|きょねん}の{秋|あき}に{運転免許|うんてんめんきょ}を{取|と}りました。'),
  ch('q2', 'usage', 'Vad gör Naoko innan hon kör ut från parkeringen?', ['Hon backar.', 'Hon kör om en bil.', 'Hon ska byta fil.', 'Hon drar åt handbromsen.'],
     'Hon tittar bakåt och backar försiktigt ut från parkeringen.', 'ナオコはエンジンをかけて{後|うし}ろを{見|み}て、{駐車場|ちゅうしゃじょう}からゆっくりバックで{出|で}ます。'),
  tf('q3', 'detail', 'Naoko kör om den gamla bilen direkt, utan att vänta.', False,
     'Naoko väntar lite.', '{左|ひだり}の{車線|しゃせん}を{速|はや}い{車|くるま}が{来|き}たので、ナオコは{少|すこ}し{待|ま}ちます。'),
  tf('q4', 'detail', 'Naoko drar åt handbromsen när hon har parkerat vid kaféet.', True,
     'Naoko parkerar och drar åt handbromsen.', 'カフェで{車|くるま}を{止|と}めて、ハンドブレーキを{引|ひ}きます。'),
  ch('q5', 'inference', 'Hur känner sig Naoko efter fikat?', ['Hon är glad att inte köra en stund.', 'Hon vill köra hela vägen själv.', 'Hon är arg på Lars.', 'Hon är rädd för skogen.'],
     'Hon tycker att det är skönt att bara åka med en stund.', 'ナオコは、しばらく{運転|うんてん}しないで{乗|の}っているだけなのが{気持|きも}ちいいと{思|おも}っています。')])
conv = ('Ni pratar om att köra bil på längre resor: vem som kör, vad som är svårt och hur man gör på stora vägar.',
 ['Har du kört bil en lång väg? Vart?', 'Vad tycker du är svårast: att backa, att byta fil eller att köra om?',
  'Kör du hellre själv eller åker du med någon annan?', 'Kör man på vänster sida i Japan? Hur känns det att köra i ett annat land?'])
vd(159, 'starta-och-kora', 'Starta och köra', 'エンジンをかけて{走|はし}る',
   'Lär dig berätta vad du gör när du kör bil, från att du sätter dig i bilen tills du har parkerat.',
   '{車|くるま}に{乗|の}ってから{駐車|ちゅうしゃ}するまで、{運転|うんてん}するときに{何|なに}をするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['bil', 'trafik', 'vardag'])

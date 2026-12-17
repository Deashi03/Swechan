import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.fläckborttagning.1',
    defSv='När man tar bort fläckar från kläder, dukar eller mattor.',
    defJa='{服|ふく}やテーブルクロス、じゅうたんからしみを{取|と}ること。',
    explanation={'sv': 'Fläckborttagning är arbetet med att ta bort fläckar från kläder, dukar och mattor. Det går lättare ju snabbare man gör det. Olika fläckar behöver olika medel.',
                 'ja': '「fläckborttagning」は、{服|ふく}やテーブルクロス、じゅうたんからしみを{取|と}る{作業|さぎょう}です。{早|はや}くやるほど{簡単|かんたん}に{落|お}ちます。しみの{種類|しゅるい}によって、{使|つか}う{洗剤|せんざい}が{違|ちが}います。'})
reading = ('Middag hos Per', [
 'Per har bjudit sina vänner Hiroshi och Maja på middag. Han vill att Hiroshi ska smaka svensk husmanskost, så han steker blodpudding och serverar den med lingonsylt och bacon. Hiroshi tycker att det smakar bättre än han trodde.',
 'Till maten dricker de rödvin. Plötsligt tappar Maja sitt glas på bordet, och det blir en stor rödvinsfläck på den vita duken. – Förlåt! säger hon. – Ingen fara, säger Per. Vi måste behandla den direkt.',
 'Per hämtar kallt vatten och en ren handduk. Han baddar fläcken försiktigt i stället för att gnida, så att den inte blir större. Sedan lägger han salt på den. – Om man väntar blir fläcken ingrodd, och då är den svår att få bort, säger han.',
 'Efter kaffet ser Hiroshi en kaffefläck på sin skjorta. Maja har dessutom en gräsfläck på sina byxor från fotbollen på eftermiddagen. – Vi har en hel kurs i fläckborttagning i kväll, skrattar Per.',
 'Dagen efter tvättar Per duken separat på sextio grader. Han håller tummarna. När maskinen är klar ser han att fläcken har gått bort helt.'],
 [ch('q1', 'detail', 'Vad äter de till blodpuddingen?', ['Lingonsylt och bacon', 'Potatis och sås', 'Bröd och ost', 'Ris och grönsaker'],
     'Han vill att Hiroshi ska smaka svensk husmanskost, så han steker blodpudding och serverar den med lingonsylt och bacon.', 'ブラッドプディングはリンゴンベリーのジャムとベーコンと{一緒|いっしょ}に{出|だ}します。'),
  ch('q2', 'usage', 'Varför baddar Per fläcken i stället för att gnida?', ['Så att den inte blir större', 'Så att den blir torr', 'Så att duken blir varm', 'Så att den syns mindre på bilden'],
     'Han baddar fläcken försiktigt i stället för att gnida, så att den inte blir större.', 'こすると{広|ひろ}がるので、{軽|かる}く{押|お}さえるようにたたきます。'),
  tf('q3', 'inference', 'Det är viktigt att ta hand om en fläck snabbt.', True,
     '– Om man väntar blir fläcken ingrodd, och då är den svår att få bort, säger han.', '{時間|じかん}がたつとしみがこびりついて{落|お}ちにくくなるので、すぐに{処理|しょり}することが{大切|たいせつ}です。'),
  ch('q4', 'detail', 'Var kommer Majas gräsfläck ifrån?', ['Från fotbollen på eftermiddagen', 'Från middagen', 'Från en promenad i parken', 'Från trädgården hos Per'],
     'Maja har dessutom en gräsfläck på sina byxor från fotbollen på eftermiddagen.', '{午後|ごご}にしたサッカーで{草|くさ}のしみがつきました。'),
  tf('q5', 'detail', 'Rödvinsfläcken syns fortfarande efter tvätten.', False,
     'När maskinen är klar ser han att fläcken har gått bort helt.', '{洗濯|せんたく}の{後|あと}、しみは{完全|かんぜん}に{落|お}ちていました。')])
conv = ('Ni pratar om mat och om fläckar på kläder.',
 ['Har du smakat svensk husmanskost? Vad tyckte du?', 'Vad gör du när du får en fläck på kläderna?',
  'Vilka fläckar är svårast att få bort?', 'Finns det någon mat i Japan som liknar blodpudding?'])
v4(73, 'flackar-efter-middagen', 'Fläckar efter middagen', '{夕食|ゆうしょく}の{後|あと}のしみ',
   'Lär dig berätta om vanliga fläckar och förklara hur man får bort dem, efter en middag med svensk husmanskost.',
   'スウェーデンの{家庭料理|かていりょうり}の{夕食|ゆうしょく}を{例|れい}に、よくあるしみと、その{落|お}とし{方|かた}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'mat', 'tvätt'])

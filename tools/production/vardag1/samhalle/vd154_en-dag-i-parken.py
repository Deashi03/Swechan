import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.park.1', defSv='Ett grönt område i en stad med gräs, träd och gångar, där man kan gå runt och vila.')
fix('s.gräsmatta.1', defSv='En yta med kort, grönt gräs, till exempel i en park eller trädgård.')
fix('s.sandlåda.1', examples=[{'sv': 'De små barnen bygger hus av sand i sandlådan.', 'ja': '{小|ちい}さな{子|こ}どもたちが{砂場|すなば}で{砂|すな}のお{家|うち}を{作|つく}っています。'}])
reading = ('Lördag i parken', [
 'Det är lördag och solen skiner. Aiko och Erik tar med sig Mia och Leo till parken nära hemmet. Där finns stora gräsmattor, gamla träd och en damm med ankor. Längs gångarna växer röda och gula blommor i rabatterna.',
 'Först går barnen till lekplatsen. Leo sätter sig direkt i sandlådan och bygger ett hus av sand. Mia åker ner för rutschkanan fem gånger. Sedan klättrar hon högst upp i klätterställningen. – Mamma, titta! ropar hon.',
 'Aiko sitter på en parkbänk och tittar på barnen. Erik lägger ut en filt på gräsmattan nära dammen. Han har med sig smörgåsar, frukt och något att dricka. – Nu är det picknick! ropar han.',
 'Barnen springer till filten och äter. Leo vill ge en bit bröd till ankorna, men Erik säger nej. – Ankorna ska inte äta bröd. Det är inte bra för dem, säger han. Leo ser lite ledsen ut.',
 'Efter maten lägger Erik allt skräp i en papperskorg. Leo somnar på filten, och Mia vill tillbaka till lekplatsen. Aiko tänker att det här är den bästa sortens lördag.'],
 [ch('q1', 'detail', 'Vad gör Leo först på lekplatsen?', ['Han bygger ett hus av sand', 'Han åker rutschkana', 'Han klättrar i klätterställningen', 'Han matar ankorna'],
     'Leo sätter sig direkt i sandlådan och bygger ett hus av sand.', 'レオはすぐに{砂場|すなば}に{座|すわ}って、{砂|すな}のお{家|うち}を{作|つく}ります。'),
  tf('q2', 'detail', 'Mia åker ner för rutschkanan en gång.', False,
     'Mia åker ner för rutschkanan fem gånger.', 'ミアはすべり{台|だい}を5{回|かい}すべります。'),
  ch('q3', 'usage', 'Var lägger Erik ut filten?', ['På gräsmattan nära dammen', 'I sandlådan', 'Bredvid rabatterna', 'Under en parkbänk'],
     'Erik lägger ut en filt på gräsmattan nära dammen.', 'エリックは{池|いけ}の{近|ちか}くの{芝生|しばふ}にシートを{広|ひろ}げます。'),
  ch('q4', 'inference', 'Varför ser Leo ledsen ut?', ['Han får inte ge bröd till ankorna', 'Han vill inte äta', 'Mia tar hans plats i sandlådan', 'Picknicken är slut'],
     '– Ankorna ska inte äta bröd. Det är inte bra för dem, säger han. Leo ser lite ledsen ut.', 'カモにパンをあげたかったのに、お{父|とう}さんにだめだと{言|い}われたからです。'),
  tf('q5', 'inference', 'Aiko tycker om dagen i parken.', True,
     'Aiko tänker att det här är den bästa sortens lördag.', 'アイコは、これが{最高|さいこう}の{土曜日|どようび}だと{思|おも}っています。')])
conv = ('Ni pratar om parker och lekplatser där ni bor.',
 ['Finns det en park nära ditt hem? Vad finns där?', 'Vad tyckte du om att göra på en lekplats när du var barn?',
  'Har du haft picknick någon gång? Vad åt ni?', 'Hur är parker i Japan annorlunda än parker i Sverige?'])
vd(154, 'en-dag-i-parken', 'En dag i parken', '{公園|こうえん}で{過|す}ごす{一日|いちにち}',
   'Lär dig berätta vad som finns i en park och på en lekplats, och vad du och barnen gör där en ledig dag.',
   '{公園|こうえん}や{遊|あそ}び{場|ば}に{何|なに}があるか、{休|やす}みの{日|ひ}に{子|こ}どもとそこで{何|なに}をするかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['samhälle', 'stad', 'fritid'])

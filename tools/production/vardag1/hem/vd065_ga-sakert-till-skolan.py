import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.gågata.1', examples=[{'sv': 'Vi handlar på gågatan.', 'ja': '{歩行者|ほこうしゃ}{天国|てんごく}で{買|か}い{物|もの}をします。'}])
reading = ('Mia visar vägen', [
 'Leo ska snart börja gå själv till skolan. I dag visar hans syster Mia honom vägen.',
 'Först går de en gångväg genom parken. Där får inga bilar köra. Bredvid gångvägen finns en cykelbana. – Gå inte där, säger Mia. Cyklarna kommer fort.',
 'Sedan måste de korsa en stor gata. – Man ska inte gå över gatan var som helst, säger Mia. Vi går till övergångsstället.',
 'Vid övergångsstället stannar en bil för dem. – Här måste bilarna stanna för gående, säger Mia. Men du måste ändå se dig för. Titta åt båda hållen!',
 'Till sist går de på gågatan nära skolan. Där finns det inga bilar, bara fotgängare och några hundar. – Här är det lätt, säger Leo. – Ja, men titta ändå, säger Mia.'],
 [ch('q1', 'detail', 'Vem visar Leo vägen till skolan?', ['Hans syster Mia', 'Hans pappa', 'En lärare', 'En kompis'],
     'I dag visar hans syster Mia honom vägen.', '{今日|きょう}は{姉|あね}のミアがレオに{道|みち}を{教|おし}えます。'),
  ch('q2', 'usage', 'Varför ska Leo inte gå på cykelbanan?', ['Cyklarna kommer fort.', 'Den är stängd.', 'Den är för smal.', 'Den går inte till skolan.'],
     'Cyklarna kommer fort.', '{自転車|じてんしゃ}{道|どう}は{自転車|じてんしゃ}のための{道|みち}で、{自転車|じてんしゃ}が{速|はや}く{走|はし}ってくるからです。'),
  tf('q3', 'detail', 'Mia och Leo går över den stora gatan var som helst.', False,
     'Vi går till övergångsstället.', '{二人|ふたり}は{横断歩道|おうだんほどう}まで{行|い}って{渡|わた}ります。'),
  ch('q4', 'usage', 'Vad betyder ”titta åt båda hållen”?', ['Titta till höger och till vänster', 'Titta upp och ner', 'Titta bakåt', 'Titta på en skylt'],
     'Titta åt båda hållen!', '{渡|わた}る{前|まえ}に{右|みぎ}も{左|ひだり}も{見|み}る、という{意味|いみ}です。'),
  tf('q5', 'inference', 'Mia tycker att man ska se sig för även där det inte finns bilar.', True,
     'Ja, men titta ändå, säger Mia.', '{車|くるま}がいない{道|みち}でも、ミアは{周|まわ}りを{見|み}るように{言|い}っています。')])
conv = ('Ni pratar om att gå och cykla säkert i trafiken, i Sverige och i Japan.',
 ['Hur kom du till skolan när du var barn?', 'Finns det många gågator och cykelbanor där du bor?',
  'Stannar bilarna för gående vid övergångsställen i Japan?', 'Vad är viktigt att lära barn om trafiken?'])
FS = [{'text': 'Vid ett obevakat övergångsställe har förare väjningsplikt mot gående som har gått ut på eller just ska gå ut på övergångsstället.', 'source': 'Trafikförordning (1998:1276), 3 kap. 61 § (riksdagen.se)', 'checked': '2026-12-02', 'recheck': 'årligen'}]
vd(65, 'ga-sakert-till-skolan', 'Gå säkert till skolan', '{安全|あんぜん}に{歩|ある}いて{学校|がっこう}へ',
   'Lär dig prata om vägar för dem som går och cyklar och ge råd om hur man går över gatan säkert.',
   '{歩行者|ほこうしゃ}や{自転車|じてんしゃ}のための{道|みち}について{話|はな}し、{安全|あんぜん}な{道|みち}の{渡|わた}り{方|かた}をアドバイスできるようになります。',
   'B1', reading, conv, tags=['trafik', 'stan'], factSources=FS)

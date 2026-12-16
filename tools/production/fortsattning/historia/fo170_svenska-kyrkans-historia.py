import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

reading = ('Från kristnande till husförhör', [
 'Kristnandet av Sverige tog flera hundra år. De första missionärerna kom på 800-talet, men det dröjde till 1100-talet innan nästan alla var kristna. Landet delades i socknar, och varje socken hade sin kyrka.',
 'Efter reformationen blev kyrkan i Sverige luthersk, och den kallas i dag Svenska kyrkan. I andra delar av Europa gick det på andra sätt. I England bröt kungen med påven år 1534, och så bildades den anglikanska kyrkan.',
 'Katolska kyrkan svarade med motreformationen. Den slutade sälja avlat och byggde stora, vackra kyrkor. Jesuiterna, en ny katolsk orden, startade skolor och skickade missionärer över hela världen. En av dem, Francisco Xavier, kom till Japan år 1549.',
 'Det blev också många krig mellan katoliker och protestanter. Religionsfreden i Augsburg år 1555 bestämde att ledaren i varje land i Tyskland fick välja religion för sitt folk. Men freden höll inte för alltid, och på 1600-talet kom nya krig.',
 'I Sverige var kyrkoherden en av de viktigaste personerna i socknen. Från 1686 skulle han hålla husförhör en gång om året. Då samlades grannarna i en gård, och alla fick läsa högt och svara på frågor ur katekesen. Tack vare husförhören kunde nästan alla svenskar läsa redan på 1700-talet.',
 ], [
 ch('q1', 'detail', 'När kom Francisco Xavier till Japan?', ['År 1549', 'År 1534', 'År 1555', 'År 1686'],
    'En av dem, Francisco Xavier, kom till Japan år 1549.',
    'フランシスコ・ザビエルは1549{年|ねん}に{日本|にっぽん}に{来|き}ました。'),
 ch('q2', 'usage', 'Vad var ett husförhör?', ['Ett möte där prästen kontrollerade att alla kunde läsa', 'En fest i socknen', 'Ett bråk mellan grannar', 'En ny kyrka'],
    'Då samlades grannarna i en gård, och alla fick läsa högt och svara på frågor ur katekesen.',
    '{家庭|かてい}{試問|しもん}では、{牧師|ぼくし}が{全員|ぜんいん}に{教理問答書|きょうりもんどうしょ}を{読|よ}ませ、{質問|しつもん}に{答|こた}えさせました。'),
 tf('q3', 'detail', 'Den anglikanska kyrkan bildades i Tyskland.', False,
    'I England bröt kungen med påven år 1534, och så bildades den anglikanska kyrkan.',
    '{英国国教会|えいこくこっきょうかい}は、イングランドの{王|おう}が{教皇|きょうこう}と{決別|けつべつ}したことで{生|う}まれました。'),
 ch('q4', 'inference', 'Varför kunde nästan alla svenskar läsa på 1700-talet?', ['Prästen kontrollerade vid husförhören att alla kunde läsa', 'Alla gick i skolan', 'Kungen gav dem böcker', 'Jesuiterna startade skolor i Sverige'],
    'Tack vare husförhören kunde nästan alla svenskar läsa redan på 1700-talet.',
    '{毎年|まいとし}の{家庭|かてい}{試問|しもん}で{読|よ}む{力|ちから}が{確|たし}かめられたので、ほとんどの{人|ひと}が{字|じ}を{読|よ}めるようになりました。'),
 tf('q5', 'inference', 'Religionsfreden i Augsburg gav varje människa rätt att välja sin egen religion.', False,
    'Religionsfreden i Augsburg år 1555 bestämde att ledaren i varje land i Tyskland fick välja religion för sitt folk.',
    '{宗教|しゅうきょう}を{選|えら}べたのは{各国|かっこく}の{支配者|しはいしゃ}で、{人々|ひとびと}はその{選択|せんたく}に{従|したが}わなければなりませんでした。'),
 ])
conv = ('Ni pratar om kyrkans roll i Sveriges historia.',
 ['Vad tycker du om att prästen kontrollerade om alla kunde läsa?', 'Varför tror du att det tog så lång tid att kristna Sverige?',
  'Vet du något om jesuiterna i Japans historia?', 'Vilken roll har religionen i samhället i ditt land i dag?'])
fo(170, 'svenska-kyrkans-historia', 'Svenska kyrkans historia', 'スウェーデン{教会|きょうかい}の{歴史|れきし}',
   'Lär dig berätta hur Sverige blev kristet och luthersk, vad som hände med kyrkorna i Europa efter reformationen och hur husförhören lärde svenskarna att läsa.',
   'スウェーデンがどのようにキリスト{教|きょう}とルター{派|は}の{国|くに}になったか、{宗教改革|しゅうきょうかいかく}の{後|あと}にヨーロッパの{教会|きょうかい}に{何|なに}が{起|お}こったか、そして{家庭|かてい}{試問|しもん}がどのようにスウェーデン{人|じん}に{読|よ}み{方|かた}を{教|おし}えたかを{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'religion', 'kristendom'],
   factSources=[('Sveriges kristnande pågick från 800-talet (Ansgar) till 1100-talet. Kyrkolagen 1686 föreskrev årliga husförhör, och läskunnigheten var hög redan på 1700-talet.', 'Nationalencyklopedin, artiklarna kristnandet, husförhör och kyrkolagen 1686', 'aldrig'),
    ('Henrik VIII bröt med påven 1534 (anglikanska kyrkan); Augsburgska religionsfreden 1555; jesuitorden grundades 1540 och Francisco Xavier kom till Kagoshima 1549.', 'Nationalencyklopedin, artiklarna anglikanska kyrkan, augsburgska religionsfreden och jesuiter', 'aldrig')])

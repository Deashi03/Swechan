import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.fälla-noun.1', examples=[{'sv': 'Musen gick i fällan.', 'ja': 'ネズミがわなにかかりました。'}])
fix('s.tävlingsmänniska.1', defSv='En person som alltid vill vinna och som tycker att det är mycket viktigt att vara bäst.',
    defJa='いつも{勝|か}ちたがり、{一番|いちばん}になることがとても{大切|たいせつ}だと{思|おも}っている{人|ひと}。')

reading = ('Bossen i det höga huset', [
 'Naoko och hennes vänner har fastnat i ett spel. Bossen i det höga huset har vunnit över dem elva gånger. Omar, som är en riktig tävlingsmänniska, slänger ner kontrollen. – Var inte en dålig förlorare, säger Naoko. Vi behöver bara en ny spelstrategi. Att springa fram och slå fungerar inte.',
 'De har olika spelstil. Omar vill alltid gå fram direkt. Lisa är försiktig. Hon smyger hellre och försöker komma bakom fienden utan att den märker något. Naoko brukar stå längst bak och ge de andra skydd. Alla tre har sina svagheter, men tillsammans är de starka.',
 'Nu gör de en plan. Först måste de dela upp sig. Omar lurar bossen åt vänster, medan Lisa smyger runt bakom den. Där, på ryggen, finns bossens svaghet. Varje gång bossen slår tar alla skydd bakom stenarna.',
 'De måste också tänka på vad de har kvar. Tidigare drack de alla trolldrycker direkt. Nu sparar de dem till slutet. Och de går inte i samma fälla en gång till: i mitten av rummet finns ett hål under mattan.',
 '– Vi kan välja en lägre svårighetsgrad, säger Omar. Eller läsa en guide. – Eller använda en fuskkod, skrattar Lisa. Men Naoko skakar på huvudet. – Vi börjar om och gör det själva. Den här gången faller bossen.',
 ], [
  ch('q1', 'detail', 'Varför behöver vännerna en ny spelstrategi?', ['Bossen har vunnit över dem elva gånger', 'Spelet har fått nya regler', 'Omar har slutat spela', 'De har inga trolldrycker kvar'],
     'Bossen i det höga huset har vunnit över dem elva gånger.', '{高|たか}い{建物|たてもの}のボスに11{回|かい}も{負|ま}けたからです。'),
  ch('q2', 'detail', 'Var finns bossens svaghet?', ['På ryggen', 'I ögat', 'Under mattan', 'Vid dörren'],
     'Där, på ryggen, finns bossens svaghet.', 'ボスの{弱点|じゃくてん}は{背中|せなか}にあります。'),
  ch('q3', 'usage', 'Vad gör vännerna nu med sina trolldrycker?', ['De sparar dem till slutet', 'De dricker dem direkt', 'De ger dem till bossen', 'De säljer dem'],
     'Nu sparar de dem till slutet.', '{今度|こんど}は{魔法|まほう}の{薬|くすり}を{最後|さいご}まで{取|と}っておきます。'),
  tf('q4', 'inference', 'Omar tycker inte om att förlora.', True,
     'Omar, som är en riktig tävlingsmänniska, slänger ner kontrollen.', 'オマルは{負|ま}けず{嫌|ぎら}いで、{負|ま}けるとコントローラーを{投|な}げてしまいます。'),
  tf('q5', 'detail', 'Till slut använder de en fuskkod.', False,
     '– Vi börjar om och gör det själva.', 'ナオコは、チートコードを{使|つか}わずに{自分|じぶん}たちの{力|ちから}でやり{直|なお}すと{言|い}います。'),
 ])
conv = ('Ni pratar om spel och om hur man spelar för att vinna.',
 ['Vilken spelstil har du: går du fram direkt eller är du försiktig?', 'Läser du guider eller använder fuskkoder? Varför?', 'Är du en tävlingsmänniska, eller spelar du mest för att ha roligt?', 'Hur ska man göra om någon är en dålig förlorare?'])
v2(56, 'strategi-i-datorspel', 'Strategi i datorspel', 'テレビゲームの{戦略|せんりゃく}',
   'Lär dig prata om hur ni ska spela för att vinna, vilken spelstil ni har och hur man beter sig när man förlorar.',
   '{勝|か}つためにどうプレーするか、どんなプレイスタイルか、{負|ま}けたときにどうふるまうかについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel', 'datorspel'])

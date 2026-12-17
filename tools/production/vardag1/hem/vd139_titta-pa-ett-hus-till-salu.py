import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ett hus i förorten', [
 'Johan och Sofia bor i en liten lägenhet i centrum. Gatan utanför är bullrig, och de vill ha mer plats. I söndags åkte de till en förort för att titta på ett hus som är till salu.',
 'Huset är gammalt och har en fasad av rött tegel. En låg grind leder in till trädgården. På baksidan finns en uteplats med ett bord och fyra stolar. – Här kan vi äta på sommaren, säger Sofia.',
 'Inne är det högt i tak, och rummen är ljusa. Men vid de gamla fönstren känner Johan kall luft. – Det är lite dragigt här, säger han. Vi måste nog byta fönster.',
 'Sofia tar fram telefonen och mäter vardagsrummet. Hon vill veta om deras stora soffa får plats. Hon skriver upp alla mått i en anteckning.',
 'På vägen hem pratar de om huset. Läget är bra: det är nära till skolan, affären och bussen, och det är tyst på kvällen. – Fönstren kan vi fixa, säger Johan. Men ett så bra läge hittar vi inte igen.'],
 [ch('q1', 'detail', 'Varför vill Johan och Sofia flytta?', ['De vill ha mer plats, och gatan är bullrig.', 'De har fått nya jobb.', 'Lägenheten är för dyr.', 'De vill bo i centrum.'],
     'Gatan utanför är bullrig, och de vill ha mer plats.', '{今|いま}の{通|とお}りはうるさく、もっと{広|ひろ}い{場所|ばしょ}がほしいからです。'),
  ch('q2', 'detail', 'Vad är huset byggt av?', ['Rött tegel', 'Trä', 'Glas', 'Plåt'],
     'Huset är gammalt och har en fasad av rött tegel.', '{家|いえ}の{外壁|がいへき}は{赤|あか}いれんがです。'),
  ch('q3', 'usage', 'Johan säger att det är dragigt. Vad menar han?', ['Det kommer in kall luft.', 'Det är mörkt i rummet.', 'Det hörs mycket ljud.', 'Rummet är för litet.'],
     'Men vid de gamla fönstren känner Johan kall luft.', '「dragig」は、{古|ふる}い{窓|まど}などから{冷|つめ}たい{空気|くうき}が{入|はい}ってくることです。'),
  tf('q4', 'detail', 'Sofia mäter vardagsrummet för att se om soffan får plats.', True,
     'Hon vill veta om deras stora soffa får plats.', 'ソフィアは{大|おお}きなソファが{入|はい}るか{知|し}りたくて、{居間|いま}を{測|はか}ります。'),
  tf('q5', 'inference', 'Johan tycker att läget är viktigare än de gamla fönstren.', True,
     'Men ett så bra läge hittar vi inte igen.', 'ヨハンは、{窓|まど}は{直|なお}せるけれど、こんなにいい{立地|りっち}はもう{見|み}つからないと{考|かんが}えています。')])
conv = ('Ni pratar om hus och bostäder: hur de ser ut, var de ligger och vad som är viktigt när man letar.',
 ['Vad är viktigast för dig: ett stort hem eller ett bra läge?', 'Vill du hellre bo i centrum eller i en förort? Varför?',
  'Hur ser husen ut där du bor? Vad är fasaderna gjorda av?', 'Är hus i Japan ofta dragiga på vintern? Hur är det i Sverige?'])
vd(139, 'titta-pa-ett-hus-till-salu', 'Titta på ett hus till salu', '{売|う}りに{出|だ}された{家|いえ}を{見|み}に{行|い}く',
   'Lär dig beskriva ett hus utifrån och inifrån, säga vad som är bra och dåligt och prata om var det ligger.',
   '{家|いえ}の{外|そと}と{中|なか}の{様子|ようす}を{説明|せつめい}し、よいところと{悪|わる}いところ、{立地|りっち}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hem', 'bostad', 'hus'])

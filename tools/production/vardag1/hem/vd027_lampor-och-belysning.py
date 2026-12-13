import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.golvlampa.1', examples=[{'sv': 'Golvlampan står bredvid soffan.', 'ja': 'フロアランプはソファの{横|よこ}にあります。'}])
fix('s.ljusstake.1', defSv='En sak som man ställer levande ljus i.')
fix('s.mysbelysning.1', defSv='Svagt och varmt ljus från lampor och levande ljus, som gör ett rum lugnt och skönt att vara i.',
    defJa='ランプやろうそくの{弱|よわ}くて{温|あたた}かい{光|ひかり}。{部屋|へや}が{落|お}ち{着|つ}いた、{居心地|いごこち}のいい{場所|ばしょ}になる。')
reading = ('Ljus i mörkret', [
 'I november blir det mörkt tidigt på eftermiddagen i Sverige. Därför är belysningen hemma mycket viktig. Lena och Per har just flyttat till ett gammalt hus med två våningar.',
 'I vardagsrummet finns bara en taklampa. – Den lyser för starkt, säger Lena. Det känns som på ett kontor. De köper en golvlampa till hörnet och en bordslampa med en lampskärm av papper. Nu blir ljuset mjukare.',
 'Uppe på övervåningen ligger sovrummen. Där fungerar inte lampan i taket. Per tittar länge på den, men till slut ser han att sladden till lampan inte sitter i väggen.',
 'På kvällen ställer Lena fram en ljusstake med fem levande ljus på matbordet. – Mysbelysning, säger Per och ler. Det har nästan alla svenskar på vintern.',
 'När de går och lägger sig släcker de alla lampor i vardagsrummet och köket. Men ljusen på bordet släcker Lena först, så att inget börjar brinna.'],
 [ch('q1', 'inference', 'Varför är belysningen viktig hemma i november?', ['Det blir mörkt tidigt.', 'Det är kallt ute.', 'Lampor är billiga då.', 'Lena och Per har nya lampor.'],
     'I november blir det mörkt tidigt på eftermiddagen i Sverige.', '11{月|がつ}のスウェーデンは{午後|ごご}の{早|はや}い{時間|じかん}に{暗|くら}くなるからです。'),
  ch('q2', 'detail', 'Vad tycker Lena om taklampan?', ['Den lyser för starkt.', 'Den är för liten.', 'Den lyser för svagt.', 'Den är gammal och ful.'],
     '– Den lyser för starkt, säger Lena.', 'レーナは{天井|てんじょう}の{照明|しょうめい}が{明|あか}るすぎると{言|い}っています。'),
  tf('q3', 'detail', 'Lampan på övervåningen fungerade inte, eftersom den var trasig.', False,
     'Per tittar länge på den, men till slut ser han att sladden till lampan inte sitter i väggen.', 'ランプは{壊|こわ}れていませんでした。コードが{壁|かべ}につながっていなかったのです。'),
  ch('q4', 'usage', 'Vad är en ljusstake?', ['En sak som man ställer levande ljus i', 'En lampa som hänger i taket', 'En hög lampa på golvet', 'Det som sitter runt en lampa'],
     'På kvällen ställer Lena fram en ljusstake med fem levande ljus på matbordet.', '「ljusstake」はろうそくを{立|た}てるものです。'),
  tf('q5', 'inference', 'Lena är försiktig med de levande ljusen.', True,
     'Men ljusen på bordet släcker Lena först, så att inget börjar brinna.', '{火事|かじ}にならないように、レーナはまずろうそくを{消|け}します。')])
conv = ('Ni pratar om ljus och lampor hemma: vilka lampor du har, mörka svenska vintrar, levande ljus och vad som är mysig belysning.',
 ['Vilka lampor har du hemma?', 'Hur ser belysningen ut i ett vanligt japanskt hem?',
  'Tänder du levande ljus? När?', 'Hur påverkar mörkret på vintern dig?'])
vd(27, 'lampor-och-belysning', 'Lampor och belysning', 'ランプと{照明|しょうめい}',
   'Lär dig prata om ljuset hemma, olika lampor och hur man gör det ljust eller mysigt en mörk kväll.',
   '{家|いえ}の{明|あか}かり、いろいろなランプ、{暗|くら}い{夜|よる}に{部屋|へや}を{明|あか}るくしたり{居心地|いごこち}よくしたりする{方法|ほうほう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['hemmet'])

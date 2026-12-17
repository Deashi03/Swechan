import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Mias födelsedag', [
 'På lördag fyller Mia år. Erik har köpt en present till henne, och han har gömt undan den högst upp i garderoben. Där brukar Mia aldrig titta.',
 'På lördag morgon är vardagsrummet fullt av saker. Leos leksaker ligger överallt på golvet. – Leo, kan du lägga undan dina leksaker? säger Aiko. Gästerna kommer klockan två. Erik röjer undan på bordet och ställer undan cyklarna i förrådet.',
 'Sedan ska de duka. Aiko tar fram de fina tallrikarna och glasen. Leo plockar fram servetter och koppar. Men var är ljusen till tårtan? Erik letar länge och till slut kan han leta fram dem i en låda i köket.',
 'Festen blir mycket trevlig. Mia blir glad när hon öppnar presenten. Det är ett spel som hon har önskat sig länge.',
 'På kvällen är alla trötta. Erik ställer tillbaka de fina glasen i skåpet. Aiko lägger tillbaka ljusen i lådan. – Nu vet vi var de finns till nästa år, säger hon.'],
 [ch('q1', 'detail', 'Var har Erik lagt presenten?', ['Högst upp i garderoben', 'Under sängen', 'I förrådet', 'I en låda i köket'],
     'Erik har köpt en present till henne, och han har gömt undan den högst upp i garderoben.', 'エリックはプレゼントを、ミアが{見|み}ないクローゼットのいちばん{上|うえ}に{隠|かく}しておきました。'),
  ch('q2', 'usage', 'Aiko vill att Leo ska lägga undan leksakerna. Vad ska han göra?', ['Lägga dem på deras plats', 'Leka med dem', 'Ge dem till Mia', 'Ta fram fler leksaker'],
     '– Leo, kan du lägga undan dina leksaker? säger Aiko.', '「lägga undan」は、{使|つか}わないものを{決|き}まった{場所|ばしょ}にしまうことです。'),
  tf('q3', 'detail', 'Erik hittar ljusen direkt.', False,
     'Erik letar länge och till slut kan han leta fram dem i en låda i köket.', 'エリックは{長|なが}い{間|あいだ}{探|さが}して、やっとキッチンの{引|ひ}き{出|だ}しで{見|み}つけました。'),
  ch('q4', 'detail', 'Vad plockar Leo fram?', ['Servetter och koppar', 'Tallrikar och glas', 'Ljus till tårtan', 'Cyklarna'],
     'Leo plockar fram servetter och koppar.', 'レオはナプキンとカップを{出|だ}します。'),
  tf('q5', 'inference', 'Aiko vill inte behöva leta efter ljusen nästa år.', True,
     '– Nu vet vi var de finns till nästa år, säger hon.', 'アイコは、{来年|らいねん}はろうそくを{探|さが}さなくていいように、{元|もと}の{引|ひ}き{出|だ}しに{戻|もど}しました。')])
conv = ('Ni pratar om att ta fram och lägga undan saker hemma, före och efter en fest.',
 ['Vad brukar du ta fram när du får gäster?', 'Var gömmer du undan presenter hemma?',
  'Lägger du alltid tillbaka saker på sin plats? Vem gör inte det hos er?', 'Vad gör man i Japan på ett barns födelsedag?'])
vd(204, 'plocka-fram-och-stalla-undan', 'Plocka fram och ställa undan', '{出|だ}したり{片付|かたづ}けたり',
   'Lär dig säga att du tar fram, letar efter eller lägger undan saker, och be någon lägga tillbaka något på sin plats.',
   '{物|もの}を{出|だ}したり、{探|さが}したり、{片付|かたづ}けたりすることを{言|い}い、{元|もと}の{場所|ばしょ}に{戻|もど}してと{頼|たの}めるようになります。',
   'B1', reading, conv, tags=['hem', 'städning', 'fest'])

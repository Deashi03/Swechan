import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.sorglös.1', explanation={
    'sv': 'Sorglös betyder att man inte oroar sig för något och lever lätt och glatt. Det kan vara positivt, som i en sorglös sommar, men också lite negativt om någon inte tänker på saker som borde vara viktiga, till exempel pengar. Ordet låter lite gammaldags.',
    'ja': '「sorglös」は、{何|なに}も{心配|しんぱい}せず、{軽|かる}く{楽|たの}しく{暮|く}らすことです。「のんきな{夏|なつ}」のようによい{意味|いみ}にもなりますが、お{金|かね}など{大切|たいせつ}なはずのことを{考|かんが}えない{人|ひと}について、{少|すこ}し{悪|わる}い{意味|いみ}で{使|つか}うこともあります。{少|すこ}し{古|ふる}い{感|かん}じの{言葉|ことば}です。'})
reading = ('Karins svåra vinter', [
 'I november blev Karins man Anders sjuk. Han fick ligga på sjukhuset i flera veckor. Karin jobbade på dagen, besökte honom på kvällen och tog hand om barnen. Hon var trött hela tiden.',
 'En natt kunde hon inte sova. Hon ringde en stödlinje och pratade med en kvinna i en halvtimme. Kvinnan sa att Karin inte skulle bära allt själv. Veckan efter gick Karin till en stödgrupp för anhöriga. Där träffade hon andra som hade det likadant.',
 '– Vi är medmänniskor, sa en man i gruppen. Vi hjälper varandra. Karin kände sig mindre ensam. Hon försökte också tänka positivt: Anders fick bra vård, och barnen var friska.',
 'I februari kom läkaren med goda nyheter. – Det värsta är över, sa hon. Anders kommer att bli frisk, men han behöver lång återhämtningstid. Den kvällen bestämde sig Karin för att ta ett bad. Hon grät i badet, men nu var det av glädje.',
 'Karin tänker ofta på sina sorglösa somrar som barn, när livet kändes bekymmersfritt. – Livet är inte alltid lätt, säger hon. Men man kan ta sig igenom en svår vinter, och det gjorde vi tillsammans.',
 ], [
  ch('q1', 'detail', 'Vem ringde Karin en natt?', ['En stödlinje', 'Sin mamma', 'Läkaren', 'Sin chef'],
     'Hon ringde en stödlinje och pratade med en kvinna i en halvtimme.', '{相談|そうだん}ダイヤルに{電話|でんわ}しました。'),
  ch('q2', 'usage', 'Vad är en stödgrupp enligt texten?', ['En grupp där människor som har det likadant träffas', 'En grupp läkare på sjukhuset', 'En grupp som tränar tillsammans', 'En grupp barn i skolan'],
     'Där träffade hon andra som hade det likadant.', '{同|おな}じような{状況|じょうきょう}にある{人|ひと}たちが{会|あ}うグループです。'),
  tf('q3', 'detail', 'Läkaren säger att Anders snabbt blir pigg igen.', False,
     'Anders kommer att bli frisk, men han behöver lång återhämtningstid.', '{治|なお}りますが、{回復|かいふく}には{長|なが}い{時間|じかん}が{必要|ひつよう}です。'),
  tf('q4', 'inference', 'Karin grät av glädje efter läkarens besked.', True,
     'Hon grät i badet, men nu var det av glädje.', 'よい{知|し}らせを{聞|き}いて、うれしくて{泣|な}きました。'),
  ch('q5', 'inference', 'Hur kände sig Karin efter stödgruppen?', ['Mindre ensam', 'Mer stressad', 'Arg på Anders', 'Sorglös'],
     'Karin kände sig mindre ensam.', 'グループで{人|ひと}と{話|はな}して、あまり{孤独|こどく}を{感|かん}じなくなりました。'),
 ])
conv = ('Ni pratar om oro, stöd och om att klara en svår tid.',
 ['Vad gör du när du är orolig?', 'Vem pratar du med när något är svårt?', 'Tycker du att det är lätt att tänka positivt? Varför?', 'Finns det stödlinjer och stödgrupper i Japan?'])
v3(196, 'oro-stod-och-att-ta-sig-igenom', 'Oro, stöd och att ta sig igenom', '{不安|ふあん}、{支|ささ}え、{乗|の}り{越|こ}えること',
   'Lär dig prata om oro och om var man kan få stöd när livet är svårt, och berätta hur man vilar och klarar sig igenom en jobbig period.',
   '{不安|ふあん}について{話|はな}し、{人生|じんせい}がつらいときにどこで{支|ささ}えを{得|え}られるか、どう{休|やす}んで{大変|たいへん}な{時期|じき}を{乗|の}り{越|こ}えるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['stress', 'stöd', 'människan'])

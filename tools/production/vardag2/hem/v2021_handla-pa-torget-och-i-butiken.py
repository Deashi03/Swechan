import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.fråga-efter.1', examples=[{'sv': 'Hon frågar efter färskt bröd.', 'ja': '{彼女|かのじょ}は{焼|や}きたてのパンがあるか{聞|き}きます。'}])
fix('s.packa-ner.1', examples=[{'sv': 'Han packar ner varorna i påsen.', 'ja': '{彼|かれ}は{商品|しょうひん}を{袋|ふくろ}に{詰|つ}めます。'}])

reading = ('Sara handlar på lördag', [
 'Det är lördag, och Sara ska handla mat för hela veckan. Först går hon till torget. På lördagar finns det torghandel där, med frukt, grönsaker och blommor.',
 'Det är juli, och jordgubbarna är i säsong. Sara köper två lådor jordgubbar, för de är billiga och söta. Hon blippar mobilen för att betala, och säljaren lägger lådorna i en papperspåse.',
 'Sedan går hon till affären. Hon vill köpa kyckling, men den är slutsåld. Hon frågar efter kyckling i kassan, och en man i personalen går och letar upp ett paket längst in i butiken.',
 'Sara tittar noga på paketet. Sista förbrukningsdag är i morgon. – Det gör inget, jag ska laga den i kväll, säger hon.',
 'I kassan märker hon att hon har glömt sin egen väska hemma. Hon köper en bärkasse och packar ner varorna. Den blir tung, men hon har inte långt hem.',
 ], [
  ch('q1', 'detail', 'Vad köper Sara på torget?', ['Jordgubbar', 'Kyckling', 'Blommor', 'Bröd'],
     'Sara köper två lådor jordgubbar, för de är billiga och söta.', 'いちごが{安|やす}くて{甘|あま}いので、サラは2{箱|はこ}{買|か}います。'),
  ch('q2', 'usage', 'Hur betalar Sara på torget?', ['Hon blippar mobilen.', 'Hon ger säljaren pengar i handen.', 'Hon skriver sitt namn.', 'Hon betalar nästa vecka.'],
     'Hon blippar mobilen för att betala, och säljaren lägger lådorna i en papperspåse.', 'サラはスマホをかざして{払|はら}います。'),
  tf('q3', 'inference', 'Det fanns ingen kyckling framme i butiken.', True,
     'Hon vill köpa kyckling, men den är slutsåld.', '{鶏肉|とりにく}は{売|う}り{切|き}れだったので、{売|う}り{場|ば}にはありませんでした。'),
  tf('q4', 'detail', 'Sara tar inte kycklingen, för att sista förbrukningsdag är i morgon.', False,
     'Sista förbrukningsdag är i morgon.', '{消費期限|しょうひきげん}は{明日|あした}ですが、{今夜|こんや}{料理|りょうり}するので、サラは{鶏肉|とりにく}を{買|か}います。'),
  ch('q5', 'usage', 'Vad gör Sara med varorna i kassan?', ['Hon packar ner dem i en bärkasse.', 'Hon lämnar dem i butiken.', 'Hon lägger dem i en papperspåse.', 'Hon letar upp dem.'],
     'Hon köper en bärkasse och packar ner varorna.', 'サラは{買|か}い{物|もの}{袋|ぶくろ}を{買|か}って、{商品|しょうひん}を{詰|つ}めます。'),
 ])
conv = ('Ni pratar om att handla mat: på torget, i butiken och hur ni betalar.',
 ['Handlar du hellre på ett torg eller i en stor butik? Varför?', 'Vilken frukt eller grönsak tycker du bäst om när den är i säsong?', 'Hur betalar du oftast: med kort, med mobilen eller med pengar?', 'Har du med dig en egen väska när du handlar?'])
v2(21, 'handla-pa-torget-och-i-butiken', 'Handla på torget och i butiken', '{青空市場|あおぞらいちば}とお{店|みせ}での{買|か}い{物|もの}',
   'Lär dig handla mat på torget och i butiken: fråga efter en vara, läsa datumet på förpackningen och betala och packa i kassan.',
   '{青空市場|あおぞらいちば}やお{店|みせ}で{食料品|しょくりょうひん}を{買|か}うときに、{商品|しょうひん}があるか{尋|たず}ね、{包装|ほうそう}の{日付|ひづけ}を{読|よ}み、レジで{払|はら}って{袋|ふくろ}に{詰|つ}められるようになります。',
   'B1', reading, conv, tags=['vardag', 'handla', 'mat'])

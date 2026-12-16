import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Jonas cyklar hela året', [
 'Jonas cyklar till jobbet varje dag, både sommar och vinter. Det är billigt och skönt, men han måste akta sig mer när det blir höst.',
 'I oktober ligger det blöta löv på cykelvägen. En morgon svänger han för fort, och hjulet glider på löven. Han vurpar, men han skadar sig inte. – Lövhalka, säger en kvinna som hjälper honom upp. – Det är värre än man tror.',
 'I november kommer dimman. Det är dålig sikt, och han ser inte de stora groparna i vägen förrän han är nära. Därför har han starka lampor på cykeln och en gul jacka, så att bilarna ser honom.',
 'På vintern är det is på marken. Jonas har särskilda däck på cykeln, och när han går till fots har han halkskydd på skorna. Hans pappa, som är åttio år, går aldrig ut utan broddar.',
 'En dag i februari är det så mycket snö att Jonas tar bilen i stället. Han har bråttom och ställer den på fel plats. När han kommer tillbaka sitter det en parkeringsbot på vindrutan. – Nästa gång cyklar jag, tänker han.',
 ], [
  ch('q1', 'detail', 'Varför vurpar Jonas i oktober?', ['Hjulet glider på blöta löv.', 'Det är is på vägen.', 'En bil kör på honom.', 'Han ser inte i dimman.'],
     'En morgon svänger han för fort, och hjulet glider på löven.', '{速|はや}く{曲|ま}がりすぎて、{車輪|しゃりん}が{濡|ぬ}れた{落|お}ち{葉|ば}の{上|うえ}で{滑|すべ}りました。'),
  tf('q2', 'detail', 'Jonas skadar sig när han vurpar.', False,
     'Han vurpar, men han skadar sig inte.', 'ヨナスは{転|ころ}びましたが、けがはしませんでした。'),
  ch('q3', 'inference', 'Varför har Jonas en gul jacka i november?', ['Så att bilarna ser honom i dimman.', 'Det är hans favoritfärg.', 'Den är varm.', 'Den är billig.'],
     'Därför har han starka lampor på cykeln och en gul jacka, så att bilarna ser honom.', '{霧|きり}で{視界|しかい}が{悪|わる}いので、{車|くるま}から{見|み}えるように{黄色|きいろ}い{上着|うわぎ}を{着|き}ます。'),
  ch('q4', 'usage', 'Vad har Jonas pappa på skorna på vintern?', ['Broddar', 'Lampor', 'Löv', 'Däck'],
     'Hans pappa, som är åttio år, går aldrig ut utan broddar.', 'お{父|とう}さんは{冬|ふゆ}、{必|かなら}ず{靴|くつ}に{滑|すべ}り{止|ど}めのスパイクをつけて{出|で}かけます。'),
  tf('q5', 'inference', 'Det blev dyrt för Jonas att ta bilen.', True,
     'När han kommer tillbaka sitter det en parkeringsbot på vindrutan.', '{車|くるま}に{駐車違反|ちゅうしゃいはん}の{罰金|ばっきん}の{紙|かみ}が{貼|は}られていたので、お{金|かね}がかかりました。'),
 ])
conv = ('Ni pratar om att ta sig fram när vädret är dåligt.',
 ['Hur tar du dig till jobbet eller skolan på vintern?', 'Har du halkat eller vurpat någon gång? Vad hände?', 'Vad gör du för att inte halka på isen?', 'Hur är vägarna i Japan när det snöar?'])
v2(172, 'halka-och-faror-pa-vagen', 'Halka och faror på vägen', '{道|みち}の{滑|すべ}りやすさと{危険|きけん}',
   'Lär dig berätta om farliga väglag under året, varna någon och förklara hur du tar dig fram utan att skada dig.',
   '{一年|いちねん}を{通|とお}した{危|あぶ}ない{道|みち}の{状態|じょうたい}について{話|はな}し、{人|ひと}に{注意|ちゅうい}をうながし、けがをしないでどう{移動|いどう}するかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['trafik', 'väder', 'cykel', 'vinter'])

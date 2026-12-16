import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.autopilot.1', examples=[{'sv': 'Planet flög på autopilot över havet.', 'ja': '{飛行機|ひこうき}は{海|うみ}の{上|うえ}を{自動操縦|じどうそうじゅう}で{飛|と}びました。'},
                               {'sv': 'Efter starten fick autopiloten styra planet.', 'ja': '{離陸|りりく}のあと、{自動操縦|じどうそうじゅう}が{飛行機|ひこうき}を{操縦|そうじゅう}しました。'}])

reading = ('Vad gör du med händerna?', [
 'Anders är femtio år och en riktig vanemänniska. Han äter samma frukost varje dag och tar samma buss till jobbet. Han kör hem på autopilot och kommer sällan ihåg vägen.',
 'En dag på ett möte säger hans kollega Maria: – Vet du att du alltid trummar med fingrarna på bordet? Anders blir förvånad. Det är en omedveten vana. Han gör det utan att tänka.',
 'Maria har också vanor. Hon snurrar på håret när hon läser, och hon tuggar på pennan när hon skriver. – Det är en ful ovana, säger hon och skrattar. Pennorna ser hemska ut.',
 'Sedan tänker Anders på sitt arbete. Han har gjort samma sak i tjugo år, och han gör mycket av gammal vana. Ibland känns jobbet som slentrian.',
 'Han bestämmer sig för att ändra något. Nästa morgon tar han cykeln i stället för bussen och äter gröt i stället för smörgås. Det känns konstigt, men också lite roligt.',
 ], [
  ch('q1', 'detail', 'Hur kör Anders hem?', ['På autopilot', 'Mycket långsamt', 'Med en kollega', 'På en ny väg varje dag'],
     'Han kör hem på autopilot och kommer sällan ihåg vägen.', 'アンデシュは{何|なに}も{考|かんが}えずに{車|くるま}で{家|いえ}に{帰|かえ}ります。'),
  ch('q2', 'detail', 'Vad gör Anders med fingrarna på mötet?', ['Han trummar på bordet.', 'Han snurrar på håret.', 'Han skriver på telefonen.', 'Han tuggar på pennan.'],
     '– Vet du att du alltid trummar med fingrarna på bordet?', 'アンデシュはいつも{指|ゆび}でテーブルをトントンたたいています。'),
  tf('q3', 'usage', 'Anders vet om att han trummar med fingrarna.', False,
     'Det är en omedveten vana.', 'それは{無意識|むいしき}の{癖|くせ}なので、アンデシュは{気|き}づいていませんでした。'),
  ch('q4', 'inference', 'Varför ser Marias pennor hemska ut?', ['Hon har dem ofta i munnen.', 'Hon tappar dem ofta.', 'De är mycket gamla.', 'Hon målar på dem.'],
     'Hon snurrar på håret när hon läser, och hon tuggar på pennan när hon skriver.', 'マリアは{書|か}くときペンを{噛|か}むので、ペンがひどい{状態|じょうたい}です。'),
  tf('q5', 'detail', 'Nästa morgon tar Anders cykeln till jobbet.', True,
     'Nästa morgon tar han cykeln i stället för bussen och äter gröt i stället för smörgås.', '{次|つぎ}の{朝|あさ}、アンデシュはバスの{代|か}わりに{自転車|じてんしゃ}で{行|い}きます。'),
 ])
conv = ('Ni pratar om vanor som man har utan att tänka på det.',
 ['Har du en vana som du inte märker själv? Vad har andra sagt?', 'Är du en vanemänniska? På vilket sätt?', 'Vad gör du när ett arbete eller en vardag känns som slentrian?', 'Vilka fula ovanor är vanliga i Japan och i Sverige?'])
v2(91, 'vanor-man-inte-marker', 'Vanor man inte märker', '{気|き}づかない{癖|くせ}',
   'Lär dig berätta om vanor som du och andra har utan att tänka på dem, och säga att du vill ändra en vana.',
   '{自分|じぶん}やほかの{人|ひと}が{無意識|むいしき}にしている{癖|くせ}について{話|はな}し、{習慣|しゅうかん}を{変|か}えたいと{言|い}えるようになります。',
   'B2', reading, conv, tags=['vardag', 'vanor', 'arbete'])

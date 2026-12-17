import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('En tidsoptimist och en punktlig', [
 'Daniel och Saki bor ihop i Västerås. Saki är mycket punktlig. Hon kommer alltid på sekunden, och hon tycker om att ha marginal. Daniel är en riktig tidsoptimist. Han tror alltid att han ska hinna med lite till.',
 'Daniel arbetar ofta hemifrån. Hans hemmakontor är ett litet skrivbord i sovrummet. En onsdag ska han till ett möte på kontoret klockan nio. Han sitter och skriver mejl till kvart i, och sedan måste han jäkta.',
 'Bussen är redan full när den kommer, och det är mycket trafik. Daniel förstår att han inte kommer att hinna fram i tid. Han skickar ett meddelande till sin chef och skriver att han har försenat sig och är där tio över.',
 'På kvällen berättar han om dagen. – Mötet blev kort på grund av tidsbrist, säger han, och jag missade början. Saki skrattar lite. – Du skulle ha gått en kvart tidigare, säger hon.',
 '– Jag vet, säger Daniel. I morgon tar jag en tidigare buss. Saki ser inte helt säker ut. – Det har du sagt förut, säger hon och ler.',
 ], [
  ch('q1', 'detail', 'Vem i texten är en tidsoptimist?', ['Daniel', 'Saki', 'Chefen', 'Ingen'],
     'Daniel är en riktig tidsoptimist.', 'ダニエルは{時間|じかん}を{甘|あま}く{見|み}る{人|ひと}です。'),
  ch('q2', 'usage', 'Vad betyder det att Saki tycker om att ha marginal?', ['Hon vill ha extra tid om något går fel.', 'Hon vill alltid komma sist.', 'Hon tycker om att jäkta.', 'Hon arbetar hemifrån.'],
     'Hon kommer alltid på sekunden, och hon tycker om att ha marginal.', 'サキは、{何|なに}かあったときのために{時間|じかん}の{余裕|よゆう}をもつのが{好|す}きです。'),
  tf('q3', 'detail', 'Daniels hemmakontor är i köket.', False,
     'Hans hemmakontor är ett litet skrivbord i sovrummet.', 'ダニエルのホームオフィスは{寝室|しんしつ}の{小|ちい}さな{机|つくえ}です。'),
  tf('q4', 'inference', 'Daniel kom för sent till mötet.', True,
     'Han skickar ett meddelande till sin chef och skriver att han har försenat sig och är där tio över.', 'ダニエルは9{時|じ}10{分|ぷん}に{着|つ}くと{上司|じょうし}に{伝|つた}えたので、{遅刻|ちこく}しました。'),
  ch('q5', 'inference', 'Vad tror Saki om Daniels plan för i morgon?', ['Hon tror inte riktigt på den.', 'Hon tycker att den är dum.', 'Hon blir arg.', 'Hon vill följa med.'],
     '– Det har du sagt förut, säger hon och ler.', 'サキは「{前|まえ}にもそう{言|い}ったよね」と{言|い}って、あまり{信|しん}じていません。'),
 ])
conv = ('Ni pratar om tid och om att komma i tid.',
 ['Är du punktlig eller en tidsoptimist?', 'Hur mycket marginal brukar du ha när du ska till ett möte?', 'Vad säger man när man har försenat sig, i Sverige och i Japan?', 'När på dagen jäktar du mest?'])
v3(227, 'hinna-i-tid-eller-bli-sen', 'Hinna i tid eller bli sen', '{間|ま}に{合|あ}うか、{遅|おく}れるか',
   'Lär dig berätta om du hinner i tid eller blir sen, och säga till när du har försenat dig.',
   '{時間|じかん}に{間|ま}に{合|あ}うか{遅|おく}れるかを{話|はな}し、{遅|おく}れるときにそれを{伝|つた}えられるようになります。',
   'B2', reading, conv, tags=['vardag', 'tid', 'arbete'])

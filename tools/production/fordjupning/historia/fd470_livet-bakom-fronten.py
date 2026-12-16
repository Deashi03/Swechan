import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Mat, vård och skydd i krig', [
 'När vi tänker på krig tänker vi ofta på strider. Men de flesta människor i ett krig är inte soldater i strid. Både i armén och bland vanliga människor handlade det mesta om att klara vardagen.',
 'En armé består av flera vapenslag, till exempel infanteriet, artilleriet och de som har stridsvagnar. Den minsta större enheten som soldaterna kände väl var plutonen, med ungefär trettio soldater. Bakom dem arbetade många fler med att ge dem mat, vård och transporter. Ett fältkök lagade varm mat nära fronten, och skadade soldater fördes till ett fältsjukhus i tält. Utan drivmedel kunde varken lastbilar, stridsvagnar eller flygplan röra sig.',
 'För vanliga människor blev andra världskriget ofta ännu farligare än för soldaterna. Bombningarna av städer dödade hundratusentals människor, och många fler blev hemlösa när deras hus förstördes. I flera länder ordnade staten en evakuering av barn från de stora städerna till landet, där det var mindre farligt. I Japan skickades många skolbarn från städerna till byar på landet.',
 'Sverige var inte med i kriget, men landet tog emot många människor. Omkring sjuttiotusen finska barn kom till Sverige som krigsbarn och bodde hos svenska familjer. En del av dem stannade kvar för resten av livet. För många var det svårt att komma hem igen efter flera år, när de hade glömt sitt eget språk.',
 'Kriget innebar också umbäranden för nästan alla. Det fanns för lite mat, kläder och värme, och i många länder fick man bara köpa en viss mängd varje månad. När kriget tog slut 1945 var miljontals människor utan hem, och det tog många år att bygga upp städerna igen.'],
 [ch('q1', 'detail', 'Vad gjorde ett fältkök?', ['Det lagade varm mat nära fronten', 'Det vårdade skadade soldater', 'Det körde drivmedel till fronten', 'Det sålde mat till familjer'],
     'Ett fältkök lagade varm mat nära fronten, och skadade soldater fördes till ett fältsjukhus i tält.', '{野外炊事車|やがいすいじしゃ}は{前線|ぜんせん}の{近|ちか}くで{温|あたた}かい{食事|しょくじ}を{作|つく}り、けがをした{兵士|へいし}はテントの{野戦病院|やせんびょういん}に{運|はこ}ばれました。'),
  tf('q2', 'usage', 'En pluton är en stor del av armén med många tusen soldater.', False,
     'Den minsta större enheten som soldaterna kände väl var plutonen, med ungefär trettio soldater.', '{小隊|しょうたい}は{約|やく}30{人|にん}の{兵士|へいし}からなる{小|ちい}さな{部隊|ぶたい}です。'),
  ch('q3', 'inference', 'Varför evakuerade man barn från de stora städerna?', ['Det var mindre farligt på landet', 'Barnen skulle arbeta på fälten', 'Skolorna i städerna var för små', 'Familjerna ville flytta'],
     'I flera länder ordnade staten en evakuering av barn från de stora städerna till landet, där det var mindre farligt.', 'いくつかの{国|くに}では、{国|くに}が{子|こ}どもたちを{大都市|だいとし}から、より{危険|きけん}の{少|すく}ない{田舎|いなか}へ{疎開|そかい}させました。'),
  ch('q4', 'detail', 'Hur många finska krigsbarn kom till Sverige?', ['Omkring sjuttiotusen', 'Omkring tusen', 'Omkring tre miljoner', 'Omkring trettio'],
     'Omkring sjuttiotusen finska barn kom till Sverige som krigsbarn och bodde hos svenska familjer.', '{約|やく}7{万人|まんにん}のフィンランドの{子|こ}どもが{疎開児童|そかいじどう}としてスウェーデンに{来|き}て、スウェーデンの{家庭|かてい}で{暮|く}らしました。'),
  tf('q5', 'inference', 'Det var lätt för alla krigsbarn att komma hem efter kriget.', False,
     'För många var det svårt att komma hem igen efter flera år, när de hade glömt sitt eget språk.', '{何年|なんねん}も{経|た}って{自分|じぶん}の{言葉|ことば}を{忘|わす}れてしまい、{家|いえ}に{帰|かえ}るのが{難|むずか}しかった{子|こ}どもも{多|おお}くいました。')])
conv = ('Ni pratar om hur kriget påverkade människor som inte var soldater.',
 ['Hur tror du att det kändes att vara krigsbarn i ett annat land?', 'Vet du något om hur din familj levde under andra världskriget?',
  'Vad tror du var de största umbärandena för de civila?', 'Hur kan man i dag hjälpa civila människor i krig?'])
fd(470, 'livet-bakom-fronten', 'Livet bakom fronten', '{前線|ぜんせん}の{後|うし}ろの{暮|く}らし',
   'Lär dig beskriva hur en armé fick mat, vård och transporter och hur andra världskriget påverkade människor som inte var soldater. Du kan också berätta om de finska krigsbarnen i Sverige.',
   '{軍隊|ぐんたい}がどのように{食事|しょくじ}や{治療|ちりょう}、{輸送|ゆそう}を{得|え}ていたか、{第二次世界大戦|だいにじせかいたいせん}が{一般|いっぱん}の{人々|ひとびと}にどう{影響|えいきょう}したかを{説明|せつめい}できるようになります。また、スウェーデンに{来|き}たフィンランドの{疎開児童|そかいじどう}についても{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'krig', 'andra världskriget'])

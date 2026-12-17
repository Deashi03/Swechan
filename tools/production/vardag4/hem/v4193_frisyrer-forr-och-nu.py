import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Gamla foton i garderoben', [
 'Elsa hjälper sin mormor Ingrid i tvättstugan. Ingrid vill mangla lakanen och dukarna, för hon tycker att de blir finast så. Hon viker allt med stor omsorg.',
 'Sedan lägger de ylletröjorna i garderoben. Mellan tröjorna lägger Ingrid små bitar av cederträ. – Det håller malen borta, säger hon. Och det luktar gott.',
 'I garderoben hittar Elsa en gammal låda med foton. På ett foto från 1980-talet har Ingrid permanentat håret. – Alla permanentade håret då, skrattar hon. Det var modernt.',
 'På ett annat foto är morfar ung och långhårig. Nu är han nästan skallig, men han säger själv att han har snagg.',
 'Elsas mamma var kortklippt som barn. Sedan hade hon page i många år, med håret rakt runt hela huvudet.',
 'Elsa själv vill pröva något nytt. – Jag ska boka en färgning hos frisören, säger hon. Kanske blått? Ingrid ser lite orolig ut men säger ingenting.'],
 [ch('q1', 'detail', 'Vad gör Ingrid med lakanen?', ['Hon manglar dem.', 'Hon köper nya.', 'Hon färgar dem.', 'Hon lägger dem bland tröjorna.'],
     'Ingrid vill mangla lakanen och dukarna, för hon tycker att de blir finast så.', 'イングリッドは、シーツやテーブルクロスはローラーをかけるといちばんきれいになると{思|おも}っています。'),
  tf('q2', 'inference', 'Ingrid tror att cederträ skyddar ylletröjorna.', True,
     '– Det håller malen borta, säger hon.', 'イングリッドは、シダー{材|ざい}を{入|い}れておくと{衣蛾|いが}が{来|こ}ないので、ウールのセーターを{守|まも}れると{考|かんが}えています。'),
  ch('q3', 'usage', 'Vad betyder det att Ingrid hade permanentat håret?', ['Håret var lockigt länge.', 'Håret var mycket kort.', 'Håret hade en ny färg.', 'Håret var lika långt runt huvudet.'],
     'På ett foto från 1980-talet har Ingrid permanentat håret.', '「permanenta」はパーマをかけることで、{髪|かみ}が{長|なが}い{間|あいだ}{巻|ま}き{毛|げ}になります。'),
  tf('q4', 'inference', 'Morfar har mycket hår i dag.', False,
     'Nu är han nästan skallig, men han säger själv att han har snagg.', 'おじいさんは{今|いま}ほとんど{髪|かみ}がありません。{本人|ほんにん}は{丸刈|まるが}りだと{言|い}っています。'),
  ch('q5', 'detail', 'Vad vill Elsa göra hos frisören?', ['Färga håret', 'Klippa sig i page', 'Permanenta håret', 'Klippa sig kort'],
     '– Jag ska boka en färgning hos frisören, säger hon.', 'エルサは{美容院|びよういん}でカラーリングを{予約|よやく}するつもりです。')])
conv = ('Ni pratar om frisyrer förr och nu och om hur man tar hand om tvätt och kläder.',
 ['Vilken frisyr hade du som barn?', 'Har du permanentat eller färgat håret någon gång?',
  'Vilka frisyrer var moderna när dina föräldrar var unga?', 'Hur skyddar man ullkläder mot mal i Japan?'])
v4(193, 'frisyrer-forr-och-nu', 'Frisyrer förr och nu', '{昔|むかし}と{今|いま}の{髪型|かみがた}',
   'Lär dig beskriva hur någon har håret, berätta om frisyrer förr och nu och om att ta hand om tvätt och ullkläder.',
   '{人|ひと}の{髪型|かみがた}を{説明|せつめい}し、{昔|むかし}と{今|いま}の{髪型|かみがた}や、{洗濯物|せんたくもの}とウールの{服|ふく}の{手入|てい}れについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['skönhet', 'kläder'])

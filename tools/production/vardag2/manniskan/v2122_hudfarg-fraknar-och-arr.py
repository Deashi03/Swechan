import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.rynkig.1', defSv='Som har många små linjer, till exempel huden när man blir gammal.',
    defJa='{年|とし}をとった{肌|はだ}のように、{細|こま}かい{線|せん}がたくさんある。')

reading = ('En dag på stranden', [
 'Det är juli, och Karin är på stranden med sin son Albin och sin mamma Eva. Efter en lång och mörk vinter är Karin och Albin mycket bleka. Men efter en vecka i solen är de solbrända.',
 'Albin har röda hår och många fräknar. Varje sommar får han fler. Karin smörjer in honom med solkräm flera gånger om dagen. Han har också ett litet födelsemärke på ryggen.',
 'När Albin badar i det kalla vattnet får han gåshud på armarna. – Det är så kallt! skriker han och springer upp på stranden.',
 'Eva tittar på sina händer. De är rynkiga nu, och hon har fått många leverfläckar. – Om en leverfläck ändrar färg ska du visa den för en läkare, säger Karin. Eva lovar att göra det.',
 'Albin har ett ärr på knät efter en cykelolycka. Han visar det stolt för en flicka på stranden. Hon säger att det ser coolt ut, och Albin rodnar. Människor på stranden har olika hudfärg, men alla tycker om solen i dag.',
 ], [
  ch('q1', 'detail', 'Hur ser Karin och Albin ut efter vintern?', ['De är bleka.', 'De är solbrända.', 'De är röda.', 'De är rynkiga.'],
     'Efter en lång och mörk vinter är Karin och Albin mycket bleka.', '{長|なが}くて{暗|くら}い{冬|ふゆ}のあと、カリンとアルビンはとても{色|いろ}が{白|しろ}いです。'),
  tf('q2', 'detail', 'Albin får fler fräknar varje sommar.', True,
     'Varje sommar får han fler.', 'アルビンは{毎年夏|まいとしなつ}になるとそばかすが{増|ふ}えます。'),
  ch('q3', 'inference', 'Varför får Albin gåshud?', ['Vattnet är kallt.', 'Han är rädd.', 'Han är sjuk.', 'Solen är för stark.'],
     '– Det är så kallt! skriker han och springer upp på stranden.', '{水|みず}がとても{冷|つめ}たいので、{鳥肌|とりはだ}が{立|た}ちます。'),
  ch('q4', 'usage', 'När ska man visa en leverfläck för en läkare, enligt Karin?', ['Om den ändrar färg', 'Om den är liten', 'Om man har många', 'Om man är solbränd'],
     '– Om en leverfläck ändrar färg ska du visa den för en läkare, säger Karin.', 'ほくろの{色|いろ}が{変|か}わったら{医者|いしゃ}に{見|み}せるべきだとカリンは{言|い}います。'),
  tf('q5', 'inference', 'Albin blir röd i ansiktet när flickan säger att ärret ser coolt ut.', True,
     'Hon säger att det ser coolt ut, och Albin rodnar.', 'アルビンは{女|おんな}の{子|こ}に{言|い}われて{顔|かお}を{赤|あか}くします。'),
 ])
conv = ('Ni pratar om huden och om sol och sommar.',
 ['Blir du lätt solbränd? Hur skyddar du huden?', 'Har du något födelsemärke eller ärr? Finns det en historia bakom det?', 'När får du gåshud?', 'Vad tycker man i Japan och i Sverige om att vara solbränd?'])
v2(122, 'hudfarg-fraknar-och-arr', 'Hudfärg, fräknar och ärr', '{肌|はだ}の{色|いろ}、そばかす、{傷跡|きずあと}',
   'Lär dig beskriva hur huden ser ut, vad som händer med den i solen och i kylan och vilka märken den kan ha.',
   '{肌|はだ}の{様子|ようす}や、{日差|ひざ}しや{寒|さむ}さで{肌|はだ}がどうなるか、{肌|はだ}にどんな{跡|あと}があるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'kropp', 'sommar'])

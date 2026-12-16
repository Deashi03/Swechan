import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Skolavslutning', [
 'Det är en morgon i juni, och i dag är det skolavslutning. Erik står i köket och lagar frukost: ägg, bröd och jordgubbar.',
 'Aiko är mycket ordningsam. Kvällen innan har hon lagt fram finkläderna åt barnen, och nu kollar hon att allt är klart. – Säg till om ni behöver hjälp! ropar hon.',
 'Avslutningen är på skolgården. Alla barn sjunger en gammal sång om sommaren, och sedan får klasserna gå in till sina lärare i tur och ordning.',
 'Mias lärare berättar att hela klassen har slutfört sitt stora arbete om Sverige. Mia får också ett brev till föräldrarna. Där står det att läxhjälpen på eftermiddagarna upphör i juni och börjar igen i augusti.',
 'Leo hittar sina gamla skor och en tröja som han har lämnat kvar i skolan sedan december. – Du borde sluta med det, skrattar Erik. Snart har du inga kläder kvar hemma.',
 'Efteråt sätter sig alla i bilen, och Erik kör hem. I bilen är barnen glada och trötta. Nu är det sommarlov!',
 ], [
  ch('q1', 'detail', 'Vad gör Erik på morgonen?', ['Han lagar frukost.', 'Han sjunger.', 'Han kör till jobbet.', 'Han lägger fram kläder.'],
     'Erik står i köket och lagar frukost: ägg, bröd och jordgubbar.', 'エリックは{台所|だいどころ}で{朝食|ちょうしょく}を{作|つく}っています。'),
  ch('q2', 'usage', 'Varför säger texten att Aiko är ordningsam?', ['Hon har lagt fram kläderna kvällen innan.', 'Hon glömmer allt.', 'Hon kommer för sent.', 'Hon lagar frukost.'],
     'Kvällen innan har hon lagt fram finkläderna åt barnen, och nu kollar hon att allt är klart.', '{前|まえ}の{晩|ばん}に{子|こ}どもたちのよそ{行|ゆ}きの{服|ふく}を{用意|ようい}しておいたので、{几帳面|きちょうめん}だとわかります。'),
  tf('q3', 'detail', 'Läxhjälpen fortsätter hela sommaren.', False,
     'Där står det att läxhjälpen på eftermiddagarna upphör i juni och börjar igen i augusti.', '{宿題|しゅくだい}サポートは6{月|がつ}で{終了|しゅうりょう}し、8{月|がつ}にまた{始|はじ}まります。'),
  tf('q4', 'detail', 'Klasserna går in till sina lärare i tur och ordning.', True,
     'Alla barn sjunger en gammal sång om sommaren, och sedan får klasserna gå in till sina lärare i tur och ordning.', 'クラスは{順番|じゅんばん}に{先生|せんせい}のところへ{行|い}きます。'),
  ch('q5', 'inference', 'Vad borde Leo sluta med, enligt Erik?', ['Att lämna kvar saker i skolan', 'Att äta jordgubbar', 'Att sjunga', 'Att gå i skolan'],
     'Leo hittar sina gamla skor och en tröja som han har lämnat kvar i skolan sedan december.', 'レオは12{月|がつ}からずっと{靴|くつ}やセーターを{学校|がっこう}に{置|お}きっぱなしにしていました。'),
 ])
conv = ('Ni pratar om hur ett skolår eller en kurs tar slut.',
 ['Hur firar man när skolåret slutar i Japan?', 'Har du varit på en svensk skolavslutning?', 'Är du ordningsam, eller lämnar du kvar saker överallt?', 'Vad har du slutfört som du är stolt över?'])
v2(90, 'sista-dagen-fore-sommarlovet', 'Sista dagen före sommarlovet', '{夏休|なつやす}み{前|まえ}の{最後|さいご}の{日|ひ}',
   'Lär dig berätta om något som tar slut, som ett skolår eller en kurs, och om allt som ska göras en morgon när familjen ska iväg.',
   '{学年|がくねん}や{講座|こうざ}など{何|なに}かが{終|お}わることや、{家族|かぞく}で{出|で}かける{朝|あさ}にすることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['familj', 'skola', 'sommar'])

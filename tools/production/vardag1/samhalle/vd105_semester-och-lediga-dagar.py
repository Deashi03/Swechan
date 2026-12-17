import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Ledig eller inte?', [
 'På Elins kontor är det februari, och alla ska lämna sina önskemål om semester. Enligt semesterlagen har alla rätt till 25 semesterdagar om året. Man har också rätt till fyra veckors sammanhängande ledighet under sommaren, om man inte har kommit överens om något annat.',
 'Elin vill ha semester i juli, när barnen är lediga från skolan. Hon tänker också ta ledigt en klämdag i maj. Hennes kollega Ida vill hellre spara några semesterdagar till en resa i höst.',
 'Ida har arbetat mycket övertid i vinter. Därför är hon kompledig några dagar i mars.',
 'Ida har också frågat chefen om hon kan få ledigt två veckor i oktober. Hon vill gå en kurs i ekonomi. – Det är bra, säger chefen. Vi behöver mer kompetens inom ekonomi här. Under kursen får Ida ingen lön, men hon tycker att det är värt det.',
 'När allt är klart sätter chefen upp en lista på väggen. Där ser alla vem som har semester och när. – Nu ser jag fram emot sommaren, säger Elin.'],
 [ch('q1', 'detail', 'Hur många semesterdagar om året har man rätt till enligt semesterlagen?', ['25', '20', '30', '15'],
     'Enligt semesterlagen har alla rätt till 25 semesterdagar om året.', '{休暇法|きゅうかほう}では、{年|ねん}に25{日|にち}の{権利|けんり}があります。'),
  ch('q2', 'detail', 'Varför är Ida kompledig i mars?', ['Hon har arbetat mycket övertid.', 'Hon är sjuk.', 'Hon ska gå en kurs.', 'Hennes barn är lediga från skolan.'],
     'Ida har arbetat mycket övertid i vinter.', 'イーダは{冬|ふゆ}にたくさん{残業|ざんぎょう}したので、3{月|がつ}に{代休|だいきゅう}を{取|と}ります。'),
  ch('q3', 'usage', 'Elin ska ta ledigt en klämdag. Vad betyder det?', ['Hon bestämmer att inte arbeta den dagen.', 'Hon arbetar extra den dagen.', 'Hon är sjuk den dagen.', 'Hon börjar ett nytt jobb den dagen.'],
     'Hon tänker också ta ledigt en klämdag i maj.', '「ta ledigt」は、その{日|ひ}は{仕事|しごと}を{休|やす}むと{決|き}めることです。'),
  tf('q4', 'detail', 'Ida får lön under kursen i oktober.', False,
     'Under kursen får Ida ingen lön, men hon tycker att det är värt det.', '{講座|こうざ}の{間|あいだ}は{給料|きゅうりょう}が{出|で}ません。'),
  tf('q5', 'inference', 'Chefen tycker att Idas kurs är bra för jobbet.', True,
     'Vi behöver mer kompetens inom ekonomi här.', '{上司|じょうし}は「ここでは{経済|けいざい}の{知識|ちしき}がもっと{必要|ひつよう}だ」と{言|い}っています。')])
conv = ('Ni pratar om semester och olika sorters ledighet.',
 ['När vill du helst ha semester, och varför?', 'Är det bättre att ta semester på en gång eller att dela upp den?',
  'Vilka regler för semester finns i Japan eller i ditt land?', 'Skulle du ta ledigt utan lön för att gå en kurs? Varför eller varför inte?'])
vd(105, 'semester-och-lediga-dagar', 'Semester och lediga dagar', '{休暇|きゅうか}と{休|やす}みの{日|ひ}',
   'Lär dig prata om semester och andra sätt att vara ledig från jobbet, och om vilken rätt man har till semester i Sverige.',
   '{休暇|きゅうか}やそのほかの{仕事|しごと}の{休|やす}み{方|かた}、そしてスウェーデンで{休暇|きゅうか}をとる{権利|けんり}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['samhälle', 'arbete', 'ledighet'],
   factSources=[('Arbetstagare har rätt till 25 semesterdagar varje semesterår. Om inget annat har avtalats ska man få minst fyra veckors sammanhängande semester under juni–augusti. Semesterdagar över 20 får sparas till ett senare år.', 'Semesterlagen (1977:480), 4, 12 och 18 §§', 'årligen')])

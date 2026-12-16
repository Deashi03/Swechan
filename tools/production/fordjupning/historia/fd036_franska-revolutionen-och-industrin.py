import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.broderskap.1', explanation={'sv': 'Broderskap betyder en stark gemenskap mellan människor, som i en familj. Ordet är mest känt från den franska revolutionens tre ord: frihet, jämlikhet, broderskap. I dag säger man oftare gemenskap i stället.',
 'ja': '「broderskap」は、{家族|かぞく}のような{人々|ひとびと}の{強|つよ}い{結|むす}びつきのことです。フランス{革命|かくめい}の{三|みっ}つの{言葉|ことば}「{自由|じゆう}、{平等|びょうどう}、{友愛|ゆうあい}」で{最|もっと}もよく{知|し}られています。{今|いま}では、かわりに「gemenskap（{共同体|きょうどうたい}{意識|いしき}）」と{言|い}うことのほうが{多|おお}いです。'})
reading = ('Frihet, jämlikhet, broderskap', [
 'År 1789 var Frankrike en monarki, och kungen Ludvig XVI hade all makt. Samhället var delat i tre stånd. Prästerna och adeln hade många privilegier och betalade nästan ingen skatt. Tredje ståndet, alltså alla andra, fick betala.',
 'Landet hade stora skulder, och priset på bröd var mycket högt. Missnöjet växte. I juni 1789 förklarade tredje ståndet att det var nationalförsamlingen och skulle tala för hela folket. Den 14 juli tog en stor folkmassa med våld Bastiljen, ett gammalt fängelse i Paris.',
 'Nationalförsamlingen avskaffade adelns privilegier och skrev en förklaring om mänskliga rättigheter. Alla människor skulle vara fria och jämlika medborgare. Revolutionens ord blev ”frihet, jämlikhet, broderskap”.',
 'År 1792 avskaffades monarkin, och man avsatte kungen. Året efter dödades han med giljotinen. Sedan kom skräckväldet, när Robespierre och hans vänner styrde. Tusentals människor dödades, även många som själva hade varit med i revolutionen.',
 'Till slut tog Napoleon makten 1799, och 1804 blev han kejsare. Revolutionen hade alltså inte gett folket frihet för lång tid. Men idéerna om jämlikhet och mänskliga rättigheter spreds över hela Europa och lever kvar i dag.',
 'Samtidigt pågick en annan stor förändring: industrialiseringen. Den började i Storbritannien i slutet av 1700-talet. Ångmaskinen, som James Watt hade gjort mycket bättre, kunde driva maskinerna i nya fabriker. Den behövde kol, och därför grävde man allt fler och djupare gruvor. Många som förut hade varit bönder blev nu arbetare.',
 ], [
  ch('q1', 'detail', 'Vilka betalade nästan ingen skatt före revolutionen?', ['Prästerna och adeln', 'Tredje ståndet', 'Bönderna', 'Alla medborgare'],
     'Prästerna och adeln hade många privilegier och betalade nästan ingen skatt.', '{聖職者|せいしょくしゃ}と{貴族|きぞく}はほとんど{税金|ぜいきん}を{払|はら}っていませんでした。', correct=3),
  ch('q2', 'inference', 'Varför växte missnöjet?', ['Landet hade skulder och brödet var dyrt', 'Kungen gav folket för mycket makt', 'Det fanns för många präster', 'Napoleon hade blivit kejsare'],
     'Landet hade stora skulder, och priset på bröd var mycket högt. Missnöjet växte.', '{国|くに}に{大|おお}きな{借金|しゃっきん}があり、パンがとても{高|たか}かったからです。', correct=1),
  ch('q3', 'detail', 'Vad hände den 14 juli 1789?', ['En folkmassa tog Bastiljen', 'Kungen dödades', 'Napoleon blev kejsare', 'Monarkin avskaffades'],
     'Den 14 juli tog en stor folkmassa med våld Bastiljen, ett gammalt fängelse i Paris.', '{群衆|ぐんしゅう}がバスティーユ{牢獄|ろうごく}を{襲撃|しゅうげき}しました。', correct=0),
  tf('q4', 'usage', 'Under skräckväldet dödades bara människor från adeln.', False,
     'Tusentals människor dödades, även många som själva hade varit med i revolutionen.', '{革命|かくめい}に{参加|さんか}した{人|ひと}たちも{多|おお}く{処刑|しょけい}されました。'),
  tf('q5', 'inference', 'Revolutionens idéer blev viktiga även utanför Frankrike.', True,
     'Men idéerna om jämlikhet och mänskliga rättigheter spreds över hela Europa och lever kvar i dag.', 'その{考|かんが}えはヨーロッパじゅうに{広|ひろ}まりました。'),
 ])
conv = ('Ni pratar om den franska revolutionen och om frihet, jämlikhet och broderskap.',
 ['Vilket av orden frihet, jämlikhet och broderskap tycker du är viktigast?', 'Varför tror du att en revolution ibland blir våldsam?', 'Finns det privilegier för vissa grupper i dag?', 'När kom industrialiseringen till ditt land, och vad förändrades?'])
fd(36, 'franska-revolutionen-och-industrin', 'Franska revolutionen och industrin', 'フランス{革命|かくめい}と{工業|こうぎょう}',
   'Lär dig berätta om den franska revolutionen, från missnöjet med kungen till skräckväldet och Napoleon, och om hur maskiner och fabriker förändrade livet för vanliga människor under samma tid.',
   '{王|おう}への{不満|ふまん}から{恐怖政治|きょうふせいじ}とナポレオンまでのフランス{革命|かくめい}の{流|なが}れと、{同|おな}じ{時代|じだい}に{機械|きかい}と{工場|こうじょう}が{普通|ふつう}の{人々|ひとびと}の{生活|せいかつ}をどう{変|か}えたかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'revolutioner', 'industrialisering'])

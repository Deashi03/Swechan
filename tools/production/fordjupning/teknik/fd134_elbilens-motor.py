import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.permanentmagnet.1', explanation={'sv': 'En permanentmagnet är magnetisk hela tiden, som en magnet på kylskåpet. I motorn i en elbil sitter starka permanentmagneter ofta i den del som snurrar. Det skiljer dem från en elektromagnet, som bara är magnetisk när det går ström i den.',
 'ja': '{永久磁石|えいきゅうじしゃく}は、{冷蔵庫|れいぞうこ}にはる{磁石|じしゃく}のように、いつも{磁力|じりょく}をもっています。{電気自動車|でんきじどうしゃ}のモーターでは、{回|まわ}る{部分|ぶぶん}に{強|つよ}い{永久磁石|えいきゅうじしゃく}が{使|つか}われることがよくあります。{電気|でんき}が{流|なが}れているときだけ{磁石|じしゃく}になる{電磁石|でんじしゃく}とはそこが{違|ちが}います。'})
fix('s.rotor.1', defSv='Den del i en elektrisk motor eller en generator som snurrar runt.',
 explanation={'sv': 'Rotorn sitter i mitten av motorn. När motorn får ström snurrar rotorn, och axeln från rotorn får hjulen att rulla. Skillnaden mot den yttre delen är enkel: rotorn rör sig, men delen runt den sitter still.',
 'ja': 'ローターはモーターの{真|ま}ん{中|なか}にあります。モーターに{電気|でんき}が{流|なが}れるとローターが{回|まわ}り、ローターの{軸|じく}が{車輪|しゃりん}を{回|まわ}します。{外側|そとがわ}の{部分|ぶぶん}との{違|ちが}いは{簡単|かんたん}で、ローターは{動|うご}きますが、まわりの{部分|ぶぶん}は{動|うご}きません。'})
fix('s.stator.1', defSv='Den del i en elektrisk motor som sitter still runt rotorn och gör ett magnetfält med ström.',
 explanation={'sv': 'Statorn är den yttre delen av motorn. Den rör sig inte, men strömmen i dess spolar gör ett magnetfält som drar rotorn runt. Rotorn är alltså den del som snurrar, medan statorn alltid sitter fast i motorn.',
 'ja': 'ステーターはモーターの{外側|そとがわ}の{部分|ぶぶん}です。それ{自体|じたい}は{動|うご}きませんが、コイルに{流|なが}れる{電気|でんき}が{磁場|じば}をつくり、ローターを{回|まわ}します。つまり、{回|まわ}るのはローターで、ステーターはいつもモーターに{固定|こてい}されています。'})
fix('s.enväxlad.1', explanation={'sv': 'En enväxlad bil har bara en växel. Motorn i en elbil kan snurra både långsamt och mycket snabbt, så elbilen behöver inte fler växlar. Därför accelererar bilen jämnt, utan pauser. Ordet används också om enkla cyklar.',
 'ja': 'ギアが{一|ひと}つだけの{車|くるま}には、{変速|へんそく}が{一段|いちだん}しかありません。{電気自動車|でんきじどうしゃ}のモーターはゆっくりでもとても{速|はや}くでも{回|まわ}れるので、それ{以上|いじょう}のギアはいりません。そのため{車|くるま}は{途切|とぎ}れずになめらかに{加速|かそく}します。シンプルな{自転車|じてんしゃ}にも{使|つか}う{言葉|ことば}です。'})
reading = ('Så fungerar en elbil', [
 'En elbil går inte på bensin eller diesel. I stället får motorn ström från ett stort batteripaket, som oftast sitter under golvet. Batteripaketet består av tusentals små celler. Varje cell lagrar lite el, men tillsammans räcker de för många mil.',
 'Motorn i en elbil har två huvuddelar. Statorn är den yttre delen och sitter still. När ström går genom den bildas ett magnetfält. Rotorn sitter i mitten och snurrar, eftersom magnetfältet drar den runt. I många elbilar har rotorn starka permanentmagneter, som är magnetiska hela tiden.',
 'Motorns effekt mäts i kilowatt. En vanlig bil för en familj kan ha en motor på omkring 150 kilowatt. Motorn har dessutom hög verkningsgrad: nästan all energi från batteriet blir rörelse, och bara lite blir värme.',
 'Kraften från motorn går till hjulen genom drivlinan. I en bensinbil har drivlinan många delar, bland annat en växellåda med flera växlar. En elbil är oftast enväxlad, eftersom motorn kan snurra både långsamt och mycket snabbt. Därför kan bilen accelerera jämnt, utan pauser.',
 'Många elbilar har bakhjulsdrift, alltså att motorn driver hjulen bak. Andra har en motor fram och en bak, så att alla fyra hjul drivs. Det ger bättre grepp på vintervägar, men bilen blir dyrare och lite tyngre.'],
 [ch('q1', 'detail', 'Vilken del av motorn snurrar?', ['Rotorn', 'Statorn', 'Batteripaketet', 'Drivlinan'],
     'Rotorn sitter i mitten och snurrar, eftersom magnetfältet drar den runt.', 'ローターは{真|ま}ん{中|なか}にあって、{磁場|じば}に{引|ひ}かれて{回|まわ}ります。'),
  tf('q2', 'detail', 'Batteripaketet består av tusentals små celler.', True,
     'Batteripaketet består av tusentals små celler.', 'バッテリーパックは{何千|なんぜん}もの{小|ちい}さなセルでできています。'),
  ch('q3', 'usage', 'Vad mäter man i kilowatt?', ['Motorns effekt', 'Batteriets vikt', 'Bilens fart', 'Antalet celler'],
     'Motorns effekt mäts i kilowatt.', 'モーターの{出力|しゅつりょく}はキロワットで{表|あらわ}します。'),
  tf('q4', 'inference', 'En elbil behöver en växellåda med många växlar.', False,
     'En elbil är oftast enväxlad, eftersom motorn kan snurra både långsamt och mycket snabbt.', 'モーターがゆっくりでも{速|はや}くでも{回|まわ}れるので、{電気自動車|でんきじどうしゃ}はたいていギアが{一|ひと}つだけです。'),
  ch('q5', 'inference', 'Varför väljer någon en elbil där alla fyra hjul drivs?', ['För att få bättre grepp på vintervägar', 'För att bilen blir billigare', 'För att bilen blir lättare', 'För att slippa batteripaketet'],
     'Det ger bättre grepp på vintervägar, men bilen blir dyrare och lite tyngre.', '{冬|ふゆ}の{道|みち}でタイヤがよく{効|き}きますが、{車|くるま}は{高|たか}く、{少|すこ}し{重|おも}くなります。')])
conv = ('Ni pratar om elbilar och hur de fungerar.',
 ['Har du kört eller åkt i en elbil? Hur kändes det?', 'Vad tycker du är bra och dåligt med elbilar?',
  'Är elbilar vanliga där du kommer ifrån?', 'Skulle du köpa en elbil? Varför eller varför inte?'])
fd(134, 'elbilens-motor', 'Elbilens motor', '{電気自動車|でんきじどうしゃ}のモーター',
   'Lär dig förklara hur motorn och batteriet i en elbil fungerar och hur kraften går ut till hjulen, och jämföra elbilar med bensinbilar.',
   '{電気自動車|でんきじどうしゃ}のモーターとバッテリーのしくみや、{力|ちから}が{車輪|しゃりん}に{伝|つた}わるしくみを{説明|せつめい}し、ガソリン{車|しゃ}と{比|くら}べられるようになります。',
   'B2', reading, conv, tags=['fordon', 'energi'])

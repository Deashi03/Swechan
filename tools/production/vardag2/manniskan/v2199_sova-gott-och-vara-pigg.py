import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.sova-som-en-stock.1', examples=[{'sv': 'Efter den långa promenaden sov jag som en stock.', 'ja': '{長|なが}い{散歩|さんぽ}のあと、ぐっすり{眠|ねむ}りました。'}])
fix('s.dygnsrytm.1', defSv='Kroppens naturliga rytm under dag och natt, när man är trött och när man är pigg.',
 defJa='{昼|ひる}と{夜|よる}の{中|なか}で、{眠|ねむ}くなったり{元気|げんき}になったりする{体|からだ}の{自然|しぜん}なリズム。',
 explanation={'sv': 'Dygnsrytm betyder kroppens egen klocka, som gör att man blir trött på kvällen och pigg på morgonen. Den styrs mycket av ljus. När man flyger till Japan och tiden är helt annorlunda, eller när man jobbar natt, blir dygnsrytmen fel. I Sverige påverkas den också av att det är mörkt på vintern och ljust på natten på sommaren.',
 'ja': '「dygnsrytm」は、{夜|よる}に{眠|ねむ}くなり{朝|あさ}に{元気|げんき}になるようにする{体|からだ}の{中|なか}の{時計|とけい}です。{光|ひかり}に{大|おお}きく{左右|さゆう}されます。{時間|じかん}がまったく{違|ちが}う{日本|にほん}に{飛|と}んだり{夜勤|やきん}をしたりすると、リズムが{乱|みだ}れます。スウェーデンでは、{暗|くら}い{冬|ふゆ}や{明|あか}るい{夏|なつ}の{夜|よる}にも{影響|えいきょう}されます。'})

reading = ('Sömn i juni', [
 'Det är juni i Stockholm, och det blir nästan inte mörkt på natten. Yuki har svårt med sömnen.',
 'Hon lägger sig klockan elva, men hon vrider och vänder sig. Klockan tre har hon fortfarande inte somnat. När hon till slut somnar har hon en mardröm.',
 'På dagen är hon dåsig. Efter lunchen tar hon en tupplur på soffan i fikarummet. Hennes kollega Jonas säger: – Din dygnsrytm är fel på grund av ljuset.',
 'Jonas själv sover på dagen och är vaken på natten nu under semestern. Han spelar spel till klockan fyra och slumrar sedan till lunch. – Jag behöver mer djupsömn, säger han och skrattar.',
 'Yuki går till vårdcentralen. Läkaren säger att hon först ska prova en mörk gardin och lägga sig vid samma tid varje kväll. Yuki vill inte att det ska bli sömnlöshet.',
 'Med den mörka gardinen kan hon sova som en stock. Nästa morgon är hon pigg igen.'],
 [ch('q1', 'detail', 'Varför har Yuki svårt att sova?', ['Det är ljust nästan hela natten', 'Det är för kallt', 'Grannen är högljudd', 'Hon dricker för mycket kaffe'],
     'Det är juni i Stockholm, och det blir nästan inte mörkt på natten.', '6{月|がつ}のストックホルムでは、{夜|よる}になってもほとんど{暗|くら}くなりません。'),
  ch('q2', 'usage', 'Vad gör Yuki när hon tar en tupplur?', ['Hon sover en kort stund på dagen', 'Hon går en promenad', 'Hon dricker kaffe', 'Hon ringer läkaren'],
     'Efter lunchen tar hon en tupplur på soffan i fikarummet.', '「tupplur」は{昼間|ひるま}の{短|みじか}い{眠|ねむ}りです。'),
  tf('q3', 'detail', 'Jonas sover på dagen under semestern.', True,
     'Jonas själv sover på dagen och är vaken på natten nu under semestern.', 'ヨーナスは{休暇中|きゅうかちゅう}、{昼|ひる}に{寝|ね}て{夜|よる}は{起|お}きています。'),
  ch('q4', 'detail', 'Vad ska Yuki prova först enligt läkaren?', ['En mörk gardin', 'Medicin för sömnen', 'Mer kaffe', 'Att resa bort'],
     'Läkaren säger att hon först ska prova en mörk gardin och lägga sig vid samma tid varje kväll.', 'まず{遮光|しゃこう}カーテンを{試|ため}し、{毎晩|まいばん}{同|おな}じ{時間|じかん}に{寝|ね}るように{言|い}われます。'),
  tf('q5', 'inference', 'Gardinen hjälper Yuki.', True,
     'Med den mörka gardinen kan hon sova som en stock.', '{遮光|しゃこう}カーテンのおかげで、ぐっすり{眠|ねむ}れるようになりました。'),
 ])
conv = ('Ni pratar om sömn och om hur man sover bättre.',
 ['Hur många timmar sover du en vanlig natt?', 'Brukar du ta en tupplur på dagen?',
  'Vad gör du när du vrider och vänder dig och inte kan somna?', 'Hur påverkar ljuset din dygnsrytm?'])
v2(199, 'sova-gott-och-vara-pigg', 'Sömn och vakenhet', '{睡眠|すいみん}と{目覚|めざ}め',
   'Lär dig berätta hur du sover, om du är pigg eller dåsig och vad man kan göra när man inte kan somna.',
   'どのように{眠|ねむ}っているか、{元気|げんき}か{眠|ねむ}いか、{眠|ねむ}れないときにどうすればいいかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kroppen', 'hälsa', 'sömn'])

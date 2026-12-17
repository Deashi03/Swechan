import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.äkta-bråk.1: förklaringen utan ordet äkta ensamt
fix('s.äkta-bråk.1', explanation={
    'sv': 'Ett äkta bråk är alltid mindre än ett helt, eftersom man tar färre delar än helheten har, till exempel 2/3 eller 5/8. Det visar alltså alltid en del av en helhet. Namnet används bara i matematiken.',
    'ja': '「äkta bråk」は、{全体|ぜんたい}の{部分|ぶぶん}の{数|かず}より{少|すく}なく{取|と}るので、いつも1より{小|ちい}さい{分数|ぶんすう}です（2/3、5/8 など）。つまり、いつも{全体|ぜんたい}の{一部|いちぶ}を{表|あらわ}します。この{名前|なまえ}は{数学|すうがく}でだけ{使|つか}います。'})
reading = ('Halvor, kvartar och oäkta bråk', [
 'Ett äkta bråk är mindre än ett, till exempel 3/4. Där är täljaren mindre än nämnaren. I ett oäkta bråk är täljaren större än nämnaren eller lika stor, till exempel 7/4. Ett oäkta bråk är alltså ett eller mer.',
 'Ett oäkta bråk kan man också skriva i blandad form. Då delar man upp talet i en heltalsdel och ett äkta bråk. 7/4 är 1 ¾, eftersom fyra fjärdedelar blir en hel. Heltalsdelen är 1. Det går också åt andra hållet: talet 2 ½ blir 5/2 i bråkform.',
 'I vardagen använder man ofta halvor och fjärdedelar. En halv liter kallas en halvliter, och trettio minuter är en halvtimme. Om en film är en och en halv timme lång, varar den 90 minuter. Man kan också säga att den är halvannan timme lång, men det ordet är lite gammaldags.',
 'Tre kvart betyder tre fjärdedelar av en timme, alltså 45 minuter. Sara ska ta bussen, som kommer om tre kvart. Efter en halvtimme är det en kvart kvar, alltså 15 minuter.',
 'I bråkform skriver man en och en halv som 3/2. Om ett recept säger 1 ½ liter mjölk och man vill göra dubbelt så mycket, kan man räkna 3/2 + 3/2 = 6/2. Det är 3 liter.'],
 [ch('q1', 'detail', 'Vad är ett äkta bråk?', ['Ett bråk som är mindre än ett', 'Ett bråk som är större än ett', 'Ett bråk med en heltalsdel', 'Ett bråk med nämnaren ett'],
     'Ett äkta bråk är mindre än ett, till exempel 3/4.', '{真分数|しんぶんすう}は、3/4のように1より{小|ちい}さい{分数|ぶんすう}です。'),
  ch('q2', 'inference', 'Vilket bråk är ett oäkta bråk?', ['9/5', '4/5', '1/2', '2/3'],
     'I ett oäkta bråk är täljaren större än nämnaren eller lika stor, till exempel 7/4.', '9/5は{分子|ぶんし}が{分母|ぶんぼ}より{大|おお}きいので、{仮分数|かぶんすう}です。'),
  tf('q3', 'detail', 'En halvtimme är trettio minuter.', True,
     'En halv liter kallas en halvliter, och trettio minuter är en halvtimme.', '30{分|ぷん}は「halvtimme」です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Bussresan tog … timme, alltså 90 minuter.”', ['halvannan', 'tre kvart', 'halv', 'halvliter'],
     'Man kan också säga att den är halvannan timme lång, men det ordet är lite gammaldags.', '90{分|ぷん}は1{時間|じかん}{半|はん}なので、「halvannan timme」と{言|い}えます。'),
  ch('q5', 'inference', 'Man skriver 11/4 i blandad form. Vad blir heltalsdelen?', ['2', '11', '4', '3'],
     'Då delar man upp talet i en heltalsdel och ett äkta bråk.', '11/4は8/4と3/4に{分|わ}けられます。8/4は2なので、11/4は2 ¾で、{整数部分|せいすうぶぶん}は2です。')])
conv = ('Ni pratar om halvor och kvartar i vardagen, till exempel om tid, mat och resor.',
 ['Hur säger man en och en halv timme och tre kvart på japanska?', 'Vad gör du på en halvtimme, till exempel på morgonen?',
  'Hur mycket vatten dricker du på en dag, i halvliter?', 'Vilket är lättast för dig: bråk, tal med komma eller ord som halvannan?'])
gk(78, 'halvor-kvartar-och-oakta-brak', 'Halvor, kvartar och oäkta bråk', '{半分|はんぶん}、4{分|ぶん}の1、{仮分数|かぶんすう}',
   'Lär dig skilja på bråk som är mindre och större än ett, skriva om dem mellan olika former och använda halvor och kvartar när du talar om tid och mängder.',
   '1より{小|ちい}さい{分数|ぶんすう}と{大|おお}きい{分数|ぶんすう}を{区別|くべつ}し、{形|かたち}を{書|か}き{換|か}え、{時間|じかん}や{量|りょう}を{話|はな}すときに{半分|はんぶん}や4{分|ぶん}の1を{使|つか}えるようになります。',
   'B1', reading, conv, tags=['matematik', 'bråk'])

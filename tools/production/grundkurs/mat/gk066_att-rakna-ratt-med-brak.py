import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.miniräknare.1: utan apparat
fix('s.miniräknare.1', defSv='En liten maskin som man räknar med.')
reading = ('Att räkna rätt med bråk', [
 'Ett bråk visar en del av en helhet. I bråket 3/4 är helheten delad i fyra lika delar, och man tar tre av dem. Man läser det som tre fjärdedelar. Talet under bråkstrecket heter nämnare. Det visar hur många delar helheten är delad i.',
 'Talet ovanför bråkstrecket heter täljare. Det visar hur många delar man tar. I 3/4 är alltså 3 täljaren och 4 nämnaren. Om täljaren och nämnaren är lika stora, som i 4/4, tar man alla delar. Då är bråket lika med 1.',
 'Bråkstrecket betyder samma sak som delat med. 3/4 är alltså 3 delat med 4. Med en miniräknare får man 0,75. Men man kan räkna fel med en miniräknare också. Om man trycker in 4 delat med 3 i stället, får man ungefär 1,33. Det är ett vanligt slarvfel.',
 'Därför ska man dubbelkolla svaret. Man kan också använda sunt förnuft. Tre fjärdedelar är mindre än en hel. Då kan svaret inte vara större än 1. Svaret 1,33 kan alltså inte vara korrekt.',
 'Kenji har en pizza som är delad i åtta lika delar. Han äter tre delar. Hur stor del av pizzan har han ätit? Täljaren är 3 och nämnaren är 8, så svaret är 3/8. Om Kenji säger att han har ätit 8/3 av pizzan, har han gjort ett slarvfel: han har bytt plats på täljaren och nämnaren.'],
 [ch('q1', 'detail', 'Vad heter talet under bråkstrecket?', ['Nämnare', 'Täljare', 'Bråk', 'Kvot'],
     'Talet under bråkstrecket heter nämnare.', '{分数|ぶんすう}の{線|せん}の{下|した}の{数|かず}は「nämnare（{分母|ぶんぼ}）」です。'),
  tf('q2', 'detail', 'Bråket 4/4 är lika med 1.', True,
     'Då är bråket lika med 1.', '{分子|ぶんし}と{分母|ぶんぼ}が{同|おな}じなら、すべての{部分|ぶぶん}を{取|と}るので、{分数|ぶんすう}は1になります。'),
  ch('q3', 'inference', 'En tårta är delad i sex lika delar, och Sara äter fem. Hur stor del har hon ätit?', ['5/6', '6/5', '1/6', '5/11'],
     'Täljaren är 3 och nämnaren är 8, så svaret är 3/8.', '{食|た}べた{数|かず}5が{分子|ぶんし}、{全体|ぜんたい}を{分|わ}けた{数|かず}6が{分母|ぶんぼ}なので、5/6です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Jag … svaret med miniräknaren en gång till.”', ['dubbelkollar', 'räknar fel', 'delar', 'lägger ihop'],
     'Därför ska man dubbelkolla svaret.', '{答|こた}えをもう{一度確|いちどたし}かめることを「dubbelkolla（{再確認|さいかくにん}する）」と{言|い}います。'),
  tf('q5', 'inference', 'Svaret på 3 delat med 4 kan vara större än 1.', False,
     'Då kan svaret inte vara större än 1.', '4{分|ぶん}の3は1より{小|ちい}さいので、{答|こた}えが1より{大|おお}きくなることはありません。')])
conv = ('Ni pratar om fel som man gör när man räknar, och om hur man kan upptäcka dem.',
 ['Vilka slarvfel gör du ofta, i matematik eller i andra ämnen?', 'Hur dubbelkollar du ett svar på ett prov?',
  'När använder du miniräknare, och när räknar du hellre själv?', 'I vilka situationer i vardagen använder du bråk, till exempel i köket?'])
gk(66, 'att-rakna-ratt-med-brak', 'Att räkna rätt med bråk', '{分数|ぶんすう}を{正|ただ}しく{計算|けいさん}する',
   'Lär dig namnen på delarna i ett bråk, vad de betyder och hur man kontrollerar svaret så att man upptäcker vanliga fel.',
   '{分数|ぶんすう}の{各部分|かくぶぶん}の{名前|なまえ}とその{意味|いみ}を{学|まな}び、よくある{間違|まちが}いに{気|き}づけるように{答|こた}えを{確|たし}かめる{方法|ほうほう}を{身|み}につけます。',
   'B1', reading, conv, tags=['matematik', 'bråk'])

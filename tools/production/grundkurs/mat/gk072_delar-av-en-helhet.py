import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# s.dela-in.1: övningsramen utan cirkel
fix('s.dela-in.1', frame={'subject': 'Läraren', 'complement': 'en tårta'})
reading = ('Delar av en helhet', [
 'Om man delar in en helhet i lika stora delar, får varje del ett eget namn. Om man delar in en tårta i tre lika delar, är varje del en tredjedel. Delar man in den i fyra, blir varje del en fjärdedel. På samma sätt finns femtedelar, sjättedelar, åttondelar och tiondelar.',
 'En tredjedel skriver man 1/3. Det är ett stambråk, alltså ett bråk där täljaren är ett. Även en halv, en femtedel och en tiondel är stambråk. Ju större nämnaren är, desto mindre är delen. En åttondel är därför mindre än en fjärdedel.',
 'Om Ali delar in en pizza i sex delar och äter fyra av dem, har han ätit fyra sjättedelar, alltså 4/6. Det är samma sak som två tredjedelar, eftersom 4/6 = 2/3.',
 'Ibland är täljaren större än nämnaren, som i 7/2. Då är talet större än 1. Man kan skriva det i blandad form, med ett heltal och ett bråk: 7/2 är samma sak som 3 ½, eftersom två halvor blir en hel. I recept ser man ofta blandad form, till exempel 1 ½ liter mjölk.',
 'Bråk används också i statistik. En klass med 20 elever svarar på hur de tar sig till skolan. Svaret ”cykel” har frekvensen 5. Det betyder att 5 elever cyklar. Det är 5 av 20, alltså en fjärdedel av klassen.'],
 [ch('q1', 'detail', 'Vad kallas ett bråk där täljaren är ett?', ['Stambråk', 'Blandad form', 'Nämnare', 'Frekvens'],
     'Det är ett stambråk, alltså ett bråk där täljaren är ett.', '{分子|ぶんし}が1の{分数|ぶんすう}を「stambråk（{単位分数|たんいぶんすう}）」と{言|い}います。'),
  tf('q2', 'inference', 'En tiondel är större än en femtedel.', False,
     'Ju större nämnaren är, desto mindre är delen.', '{分母|ぶんぼ}が{大|おお}きいほど1つの{部分|ぶぶん}は{小|ちい}さくなるので、10{分|ぶん}の1は5{分|ぶん}の1より{小|ちい}さいです。'),
  ch('q3', 'inference', 'Hur skriver man 5/2 i blandad form?', ['2 ½', '5 ½', '1 ½', '3 ½'],
     'Man kan skriva det i blandad form, med ett heltal och ett bråk: 7/2 är samma sak som 3 ½, eftersom två halvor blir en hel.', '{半分|はんぶん}が2つで1になるので、5/2は2と{半分|はんぶん}、つまり2 ½です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Om man delar en tårta i fem lika delar, är varje del en …”', ['femtedel', 'fjärdedel', 'sjättedel', 'tiondel'],
     'På samma sätt finns femtedelar, sjättedelar, åttondelar och tiondelar.', '5つに{等|ひと}しく{分|わ}けた1つは「femtedel（5{分|ぶん}の1）」です。'),
  tf('q5', 'detail', 'Fem elever i klassen cyklar till skolan.', True,
     'Det betyder att 5 elever cyklar.', '「{自転車|じてんしゃ}」の{度数|どすう}が5なので、5{人|にん}が{自転車|じてんしゃ}で{通学|つうがく}しています。')])
conv = ('Ni pratar om bråk i vardagen, till exempel i köket och när man delar mat.',
 ['Hur många delar brukar ni dela in en pizza eller en tårta i?', 'Vilka bråk ser du i recept, och hur skriver man dem i Japan?',
  'Hur säger man en tredjedel och tre fjärdedelar på japanska?', 'Hur stor del av din dag sover du, ungefär?'])
gk(72, 'delar-av-en-helhet', 'Delar av en helhet', '{全体|ぜんたい}の{一部|いちぶ}',
   'Lär dig namnen på vanliga delar som tredjedel och åttondel, jämföra hur stora de är och skriva tal större än ett med heltal och bråk.',
   '3{分|ぶん}の1や8{分|ぶん}の1のような{部分|ぶぶん}の{名前|なまえ}を{覚|おぼ}え、その{大|おお}きさを{比|くら}べ、1より{大|おお}きい{数|かず}を{整数|せいすう}と{分数|ぶんすう}で{書|か}けるようになります。',
   'B1', reading, conv, tags=['matematik', 'bråk'])

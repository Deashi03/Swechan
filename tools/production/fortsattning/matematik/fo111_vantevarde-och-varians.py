import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.stokastisk-variabel.1',
 defSv='En storhet vars värde beror på resultatet av ett slumpförsök, till exempel summan av två tärningar.',
 defJa='2つのサイコロの{和|わ}のように、{試行|しこう}の{結果|けっか}によって{値|あたい}が{決|き}まる{量|りょう}。',
 explanation={
 'sv': 'En stokastisk variabel ger ett tal till varje utfall i ett slumpförsök. Om man kastar tre mynt kan variabeln vara antalet krona: 0, 1, 2 eller 3. Man skriver den ofta med en stor bokstav, till exempel X. Ordet är formellt och används nästan bara i matematik.',
 'ja': '「stokastisk variabel（{確率変数|かくりつへんすう}）」は、{試行|しこう}の{一|ひと}つ{一|ひと}つの{結果|けっか}に{数|かず}を{当|あ}てはめるものです。コインを3{枚|まい}{投|な}げるなら、{表|おもて}の{枚数|まいすう}、つまり 0、1、2、3 を{確率変数|かくりつへんすう}にできます。X のように{大文字|おおもじ}で{書|か}くことが{多|おお}いです。かたい{言葉|ことば}で、ほとんど{数学|すうがく}でしか{使|つか}いません。'})
fix('s.likformig-fördelning.1', defSv='En sannolikhetsfördelning där alla möjliga värden har samma sannolikhet.')
fix('s.normalfördelning.1', defSv='En sannolikhetsfördelning som ser ut som en klocka och är lika på båda sidor, där de flesta värden ligger nära medelvärdet.')
reading = ('Lönar det sig att spela?', [
 'Många spel om pengar bygger på slumpförsök. Man köper en skraplott eller fyller i en lottorad och hoppas på en vinst. Men hur mycket kan man vänta sig att få tillbaka?',
 'För att svara använder man en stokastisk variabel, till exempel X = vinsten på en skraplott. Dess sannolikhetsfördelning visar vilka vinster som är möjliga och hur stor sannolikhet varje vinst har. När alla värden är lika sannolika, som för en vanlig tärning, talar man om en likformig fördelning.',
 'Väntevärdet är det man får i genomsnitt om man spelar väldigt många gånger. Man tar varje vinst gånger dess sannolikhet och lägger ihop. Anta att en skraplott kostar 25 kronor och att väntevärdet för vinsten är 15 kronor. Då förlorar man i genomsnitt 10 kronor av sin insats varje gång.',
 'Två spel kan ha samma väntevärde men olika varians. Om man får 15 kronor varje gång är variansen noll. Om en lott på tusen ger 15 000 kronor och de andra ingenting, är väntevärdet också 15 kronor, men variansen är mycket stor.',
 'Om man lägger ihop väldigt många slumpmässiga värden får man ofta en normalfördelning. Kurvan är högst vid medelvärdet och ser ut som en klocka. Människors längd är ett exempel på något som är ungefär normalfördelat.'],
 [ch('q1', 'detail', 'Vad visar en sannolikhetsfördelning?', ['Vilka värden som är möjliga och hur stor sannolikhet varje värde har', 'Hur mycket en skraplott kostar', 'Vem som vinner nästa gång', 'Hur lång en människa är'],
     'Dess sannolikhetsfördelning visar vilka vinster som är möjliga och hur stor sannolikhet varje vinst har.', '{確率分布|かくりつぶんぷ}は、ありうる{値|あたい}とそれぞれの{確率|かくりつ}を{示|しめ}します。'),
  ch('q2', 'detail', 'Hur mycket förlorar man i genomsnitt på skraplotten?', ['10 kronor', '15 kronor', '25 kronor', '40 kronor'],
     'Då förlorar man i genomsnitt 10 kronor av sin insats varje gång.', '25 − 15 ＝ 10 なので、{平均|へいきん}して{毎回|まいかい}10クローナの{損|そん}です。'),
  tf('q3', 'usage', 'Väntevärdet visar vad man får nästa gång man spelar.', False,
     'Väntevärdet är det man får i genomsnitt om man spelar väldigt många gånger.', '{期待値|きたいち}は、とても{多|おお}くくり{返|かえ}したときの{平均|へいきん}です。{次|つぎ}の1{回|かい}の{結果|けっか}ではありません。'),
  tf('q4', 'inference', 'Två spel med samma väntevärde kan ge vinster som skiljer sig mycket åt.', True,
     'Två spel kan ha samma väntevärde men olika varians.', '{期待値|きたいち}が{同|おな}じでも{分散|ぶんさん}が{違|ちが}えば、{結果|けっか}のばらつきが{違|ちが}います。'),
  ch('q5', 'detail', 'Hur ser kurvan för en normalfördelning ut?', ['Som en klocka', 'Som en rak linje', 'Som en trappa', 'Som en cirkel'],
     'Kurvan är högst vid medelvärdet och ser ut som en klocka.', '{正規分布|せいきぶんぷ}の{曲線|きょくせん}は{釣|つ}り{鐘|がね}のような{形|かたち}です。')])
conv = ('Ni pratar om spel om pengar och om vad matematiken säger om dem.',
 ['Har du köpt en skraplott eller spelat på en lottorad? Vann du något?', 'Varför tror du att människor spelar, fast väntevärdet är negativt?',
  'Skulle du hellre få 15 kronor säkert eller en liten chans att vinna 15 000 kronor? Varför?', 'Vad mer i vardagen tror du är ungefär normalfördelat?'])
fo(111, 'vantevarde-och-varians', 'Väntevärde och varians', '{期待値|きたいち}と{分散|ぶんさん}',
   'Lär dig räkna ut vad man i genomsnitt kan vänta sig av ett spel om pengar och förklara varför två spel med samma genomsnitt kan vara olika riskabla.',
   'お{金|かね}を{賭|か}けるゲームで{平均|へいきん}してどれだけ{期待|きたい}できるかを{計算|けいさん}し、{平均|へいきん}が{同|おな}じ2つのゲームでもリスクが{違|ちが}うことがある{理由|りゆう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['matematik', 'sannolikhet'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.påstående.1', explanation={
    'sv': 'Om någon säger att te är bättre för kroppen än kaffe, är det ett påstående. Det kan vara sant eller falskt, och ofta behöver man förklara varför det stämmer. I skolan lär man sig att se skillnad på påståenden och fakta.',
    'ja': '{誰|だれ}かが「お{茶|ちゃ}はコーヒーより{体|からだ}にいい」と{言|い}えば、それは{主張|しゅちょう}です。{正|ただ}しいことも{間違|まちが}っていることもあり、なぜ{正|ただ}しいのかを{説明|せつめい}する{必要|ひつよう}があることがよくあります。{学校|がっこう}では、{主張|しゅちょう}と{事実|じじつ}を{区別|くべつ}することを{学|まな}びます。'})
fix('s.med-tanke-på.1', examples=[{'sv': 'Med tanke på priset är maten bra.', 'ja': '{値段|ねだん}を{考|かんが}えると、{料理|りょうり}はいいです。'}])
fix('s.prata-till-punkt.1', explanation={
    'sv': 'Den som får prata till punkt kan säga allt utan att någon avbryter. Man säger det ofta när någon avbryter: Låt mig prata till punkt!',
    'ja': '{最後|さいご}まで{話|はな}せる{人|ひと}は、{誰|だれ}にもさえぎられずに{全部|ぜんぶ}{言|い}えます。{誰|だれ}かに{口|くち}をはさまれたとき、よく「{最後|さいご}まで{言|い}わせて！」と{言|い}います。'})
reading = ('Ska vi ha en hund?', [
 'Lisa är 14 år och vill ha en hund. Vid middagen säger hon: – En hund skulle vara bra för hela familjen. – Varför då? frågar pappa Per. – För det första kommer vi ut mer. För det andra blir alla gladare med en hund.',
 '– Det andra är bara ett påstående, säger Per. Det kan du inte visa. Mamma Maria håller med Lisa, men Per är emot. Föräldrarna är oense, och de börjar prata samtidigt. – Med tanke på hur mycket vi jobbar har vi inte tid med en hund, säger Per.',
 'Lisas lillebror Oskar vill också säga något, men det är svårt att få en syl i vädret när alla pratar. Till sist säger han högt: – Förlåt att jag avbryter, men jag vill också säga något!',
 '– Låt Oskar prata till punkt nu, säger Maria. Oskar berättar att han kan gå ut med hunden varje morgon före skolan. Lisa flikar in: – Och jag tar kvällen!',
 'Per tänker efter en stund. – Okej, säger han till sist. Vi kan prova att ta hand om farmors hund i en vecka. Sedan bestämmer vi.'],
 [ch('q1', 'detail', 'Vilket är Lisas första skäl?', ['De kommer ut mer', 'Alla blir gladare', 'Alla kompisar har hund', 'Hundar är billiga'],
     '– För det första kommer vi ut mer.', 'リーサは「まず{第一|だいいち}に、{外|そと}に{出|で}ることが{多|おお}くなる」と{言|い}います。'),
  ch('q2', 'usage', 'Varför säger Per att Lisas andra skäl är ”bara ett påstående”?', ['Lisa kan inte visa att det stämmer', 'Han tycker att det är sant', 'Han håller med Lisa', 'Han hörde inte vad hon sa'],
     'Det kan du inte visa.', 'ペールは「それは{示|しめ}せないだろう」と{言|い}います。{裏付|うらづ}けのない{主張|しゅちょう}だという{意味|いみ}です。'),
  tf('q3', 'detail', 'Lisas föräldrar tycker samma sak om hunden.', False,
     'Föräldrarna är oense, och de börjar prata samtidigt.', '{両親|りょうしん}は{意見|いけん}が{合|あ}わず、{同時|どうじ}に{話|はな}し{始|はじ}めます。'),
  ch('q4', 'usage', 'Vad säger Oskar när han till sist vill börja prata?', ['Förlåt att jag avbryter', 'Varför då?', 'För det första', 'Med tanke på det'],
     '– Förlåt att jag avbryter, men jag vill också säga något!', 'オスカルは「お{話|はなし}{中|ちゅう}ごめん、ぼくも{何|なに}か{言|い}いたい！」と{言|い}います。'),
  tf('q5', 'inference', 'Familjen bestämmer inte direkt om de ska köpa en hund.', True,
     'Sedan bestämmer vi.', 'まずおばあさんの{犬|いぬ}を1{週間|しゅうかん}{世話|せわ}してみて、そのあとで{決|き}めます。')])
conv = ('Din familj eller dina vänner ska bestämma något, och ni är inte överens.',
 ['Hur ger du skäl för det du vill? Börjar du med för det första?', 'Vad gör du när det är svårt att få en syl i vädret?',
  'Är det okej att avbryta någon? När?', 'Vad brukar du och din familj vara oense om?'])
vd(98, 'motivera-ett-pastaende', 'Motivera ett påstående', '{主張|しゅちょう}の{理由|りゆう}を{説明|せつめい}する',
   'Lär dig ge skäl i ordning, fråga varför och ta ordet på ett artigt sätt när andra pratar.',
   '{理由|りゆう}を{順序|じゅんじょ}{立|だ}てて{述|の}べ、「なぜ？」とたずね、ほかの{人|ひと}が{話|はな}しているときに{丁寧|ていねい}に{話|はなし}に{入|はい}れるようになります。',
   'B1', reading, conv, tags=['samtal', 'åsikter', 'argument'])

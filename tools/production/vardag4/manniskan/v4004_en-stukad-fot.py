import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.svullna.1', defSv='Bli större och tjockare än vanligt, till exempel efter en skada.',
    defJa='けがのあとなどに、いつもより{大|おお}きく{太|ふと}くなる。')
fix('s.elastisk-binda.1', defSv='Ett band av tyg som man kan dra ut och som sedan går tillbaka. Man lindar det runt en skadad led.',
    defJa='{引|ひ}っ{張|ぱ}ると{伸|の}びて{元|もと}に{戻|もど}る{布|ぬの}の{帯|おび}。けがをした{関節|かんせつ}に{巻|ま}く。')
reading = ('Halt på trappan', [
 'Det har varit kallt i flera dagar, och på nyheterna säger de att halkolyckor är vanliga just nu. Lena tänker inte så mycket på det. Hon ska bara gå ut med soporna.',
 'På trappan utanför huset tar hon ett snedsteg. Foten vrids, och hon sätter sig ner på den kalla trappan. Efter några minuter har foten svullnat.',
 'Grannen Johan ser henne och hjälper henne in. Han hämtar en ispåse och en elastisk binda. – Kyla, tryck och högläge, säger han. Lägg upp benet på soffan, så hämtar jag en kudde.',
 'Men Lena kan inte stödja på foten alls. Det gör för ont. – Då ska du till sjukhuset, säger Johan. Det kan vara brutet.',
 'På sjukhuset tar de en röntgenbild. Läkaren säger att foten inte är bruten, bara stukad. – Belasta den så lite som möjligt i en vecka, säger hon. Lena lovar att vara försiktig, och nästa gång tänker hon ha bättre skor på sig.'],
 [ch('q1', 'detail', 'Hur skadar sig Lena?', ['Hon tar ett snedsteg på trappan.', 'Hon ramlar med cykeln.', 'Hon halkar i köket.', 'Hon tappar soporna på foten.'],
     'På trappan utanför huset tar hon ett snedsteg.', '{家|いえ}の{外|そと}の{階段|かいだん}で{足|あし}を{踏|ふ}み{外|はず}しました。'),
  ch('q2', 'usage', 'Vad gör man när man lägger upp benet?', ['Man lägger benet högt, till exempel på en kudde.', 'Man står på benet.', 'Man lindar en binda runt benet.', 'Man lägger is på benet.'],
     'Lägg upp benet på soffan, så hämtar jag en kudde.', '「lägga upp benet」は{脚|あし}をクッションなどの{上|うえ}に{高|たか}く{置|お}くことです。'),
  tf('q3', 'detail', 'Lenas fot är bruten.', False,
     'Läkaren säger att foten inte är bruten, bara stukad.', '{骨折|こっせつ}ではなく、ねんざだけでした。'),
  tf('q4', 'inference', 'Johan tycker att det är viktigt att Lena åker till sjukhuset.', True,
     '– Då ska du till sjukhuset, säger Johan.', 'リーナが{足|あし}に{体重|たいじゅう}をかけられないので、ヨハンは{骨折|こっせつ}かもしれないと{思|おも}い、{病院|びょういん}に{行|い}くように{言|い}います。'),
  ch('q5', 'inference', 'Varför ska Lena belasta foten så lite som möjligt?', ['Så att foten kan bli bra igen.', 'Så att hon kan gå ut med soporna.', 'Så att foten blir kall.', 'Så att hon slipper köpa nya skor.'],
     '– Belasta den så lite som möjligt i en vecka, säger hon.', '{足|あし}が{治|なお}るように、1{週間|しゅうかん}はできるだけ{体重|たいじゅう}をかけないようにと{言|い}われました。')],
)
conv = ('Ni pratar om skador och om att vara försiktig när det är halt.',
 ['Har du någon gång stukat en fot eller brutit något? Vad hände?', 'Vad gör du för att inte halka på vintern?',
  'Vad har du hemma om någon skadar sig?', 'När åker man till sjukhuset, och när räcker det att stanna hemma?'])
v4(4, 'en-stukad-fot', 'En stukad fot', 'ねんざした{足|あし}',
   'Lär dig berätta om en skada på foten, säga vad man ska göra vid en stukning och förstå vad läkaren säger.',
   '{足|あし}のけがについて{話|はな}し、ねんざのときにすべきことを{言|い}い、{医師|いし}の{説明|せつめい}を{理解|りかい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'hälsa', 'skador'],
   factSources=[('Vid en stukning hjälper kyla, tryck med en elastisk binda och högläge mot svullnaden.', '1177: Stukning', 'årligen'),
                ('Den som inte kan stödja på foten efter en skada bör söka vård, eftersom foten kan vara bruten.', '1177: Stukad fot', 'årligen')])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.surra.1', defSv='Låta som ett bi när det flyger.', defJa='ハチが{飛|と}ぶときのような{音|おと}を{出|だ}す。')
fix('s.gadd.1', examples=[{'sv': 'Rockan har en gadd på svansen.', 'ja': 'そのエイは{尾|お}に{毒|どく}のとげがあります。'}])
fix('s.drönare.1', defSv='En liten flygande maskin som styrs från marken, utan någon människa i.',
    defJa='{人|ひと}が{乗|の}らずに{地上|ちじょう}から{操縦|そうじゅう}する、{小|ちい}さな{飛|と}ぶ{機械|きかい}。')

reading = ('Ett besök hos biodlaren', [
 'Sara hälsar på sin morbror Per, som är biodlare. Han har sex bikupor i trädgården. Saras första fråga är om bina sticker. – Bara om de blir rädda, säger Per. Ett bi har en gadd längst bak på kroppen. När ett bi sticker en människa dör biet ofta efteråt.',
 'Per öppnar en bikupa. Inne i den hänger vaxkakor med tusentals små rum. – Varje bikupa är ett bisamhälle, säger Per. På sommaren kan det bo tiotusentals bin i ett samhälle, men det finns bara en drottning. Hon lägger alla äggen. De andra honorna arbetar, och hanarna kallas drönare.',
 'Det surrar runt blommorna i trädgården. Bina flyger från blomma till blomma och samlar en söt saft, och av den gör de honung. Samtidigt hjälper de blommorna, så att träden kan få frukt. – Utan bin skulle vi få mycket färre äpplen, säger Per.',
 'Per berättar att det finns omkring 300 sorters vildbin i Sverige. De flesta bor inte i samhällen, utan lever ensamma. Men många av dem blir allt ovanligare.',
 'Innan Sara åker hem bygger de ett bihotell av trä, så att vildbina får fler platser att lägga sina ägg på.',
 ], [
  ch('q1', 'detail', 'Vad händer ofta med ett bi när det sticker en människa?', ['Det dör.', 'Det flyger hem till drottningen.', 'Det gör honung.', 'Det blir en drönare.'],
     'När ett bi sticker en människa dör biet ofta efteråt.', '{人|ひと}を{刺|さ}したミツバチは、たいていそのあと{死|し}んでしまいます。'),
  ch('q2', 'detail', 'Vem lägger äggen i ett bisamhälle?', ['Drottningen', 'Drönarna', 'Biodlaren', 'Vildbina'],
     'Hon lägger alla äggen.', '{卵|たまご}を{全部|ぜんぶ}{産|う}むのは{女王|じょおう}バチです。'),
  ch('q3', 'usage', 'Vad finns inne i en bikupa?', ['Vaxkakor med många små rum', 'Ett bihotell av trä', 'Blommor och frukt', 'Små hål i marken'],
     'Inne i den hänger vaxkakor med tusentals små rum.', '{巣箱|すばこ}の{中|なか}には、{小|ちい}さな{部屋|へや}がたくさんある{巣板|すいた}が{下|さ}がっています。'),
  tf('q4', 'detail', 'De flesta vildbin lever tillsammans i stora samhällen.', False,
     'De flesta bor inte i samhällen, utan lever ensamma.', 'ほとんどの{野生|やせい}のハチは{群|む}れをつくらず、{単独|たんどく}で{暮|く}らしています。'),
  tf('q5', 'inference', 'Ett bihotell är till för vildbin, inte för honungsbin.', True,
     'Innan Sara åker hem bygger de ett bihotell av trä, så att vildbina får fler platser att lägga sina ägg på.', 'ハチのホテルは、{野生|やせい}のハチが{卵|たまご}を{産|う}む{場所|ばしょ}を{増|ふ}やすためのものです。'),
 ])
conv = ('Ni pratar om bin, humlor och getingar.',
 ['Har du blivit stucken av ett bi eller en geting?', 'Äter du honung? Vad tycker du om den?', 'Varför tror du att många vildbin blir ovanligare?', 'Vad kan man göra för att hjälpa bin och humlor?'])
v2(159, 'bin-och-biodling', 'Bin och biodling', 'ミツバチと{養蜂|ようほう}',
   'Lär dig berätta hur ett bisamhälle fungerar, vad en biodlare gör och hur man kan hjälpa vildbina.',
   'ミツバチの{群|む}れのしくみ、{養蜂家|ようほうか}の{仕事|しごと}、そして{野生|やせい}のハチを{助|たす}ける{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'insekter'],
   factSources=[('Ett bisamhälle av honungsbin har en drottning som lägger äggen; på sommaren kan samhället bestå av flera tiotusentals bin.', 'Nationalencyklopedin, ”honungsbi”; Jordbruksverket, ”Biodling”', 'aldrig'),
                ('I Sverige finns cirka 300 arter av vildbin; de flesta lever ensamma, och många arter har minskat.', 'Naturvårdsverket, ”Vilda pollinatörer”', 'årligen')])

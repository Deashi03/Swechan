import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.droppsten.1', defSv='En sten som hänger från taket eller står på golvet i en grotta. Den växer mycket långsamt när vatten med kalk droppar.',
 defJa='{洞窟|どうくつ}の{天井|てんじょう}から{下|さ}がったり、{床|ゆか}から{立|た}ったりしている{石|いし}。{石灰|せっかい}を{含|ふく}んだ{水|みず}がしたたって、とてもゆっくり{育|そだ}つ。')
fix('s.reningsverk.1', defSv='Ett ställe där man gör smutsigt vatten från hus och fabriker rent innan det går ut i en sjö eller i havet.',
 defJa='{家|いえ}や{工場|こうじょう}から{出|で}る{汚|よご}れた{水|みず}をきれいにしてから、{湖|みずうみ}や{海|うみ}に{流|なが}す{施設|しせつ}。')
fix('s.mögla.1', defSv='Få gröna, vita eller svarta fläckar som växer, till exempel när bröd blir gammalt.',
 defJa='{古|ふる}くなったパンなどに、{緑|みどり}や{白|しろ}や{黒|くろ}のカビが{生|は}えること。')
fix('s.explosion.1', defSv='När något plötsligt går sönder med ett högt ljud, starkt ljus och mycket värme.',
 defJa='{何|なに}かが{突然|とつぜん}、{大|おお}きな{音|おと}、{強|つよ}い{光|ひかり}、{熱|ねつ}とともに{破裂|はれつ}すること。')
reading = ('Snabba och långsamma reaktioner', [
 'Kemiska reaktioner går olika fort. Hur fort ämnen reagerar med varandra kallas reaktionshastighet. Vissa reaktioner är klara på mindre än en sekund, medan andra tar tusentals år.',
 'I en grotta kan man se en mycket långsam process. Vatten med kalk droppar från taket, och varje droppe lämnar lite kalk efter sig. På det sättet växer en droppsten, ofta bara någon millimeter på tio år.',
 'Ett ämne som är lösligt försvinner när man rör ner det i vatten, som socker i te. Men om det bildas ett ämne som inte är lösligt, blir vätskan grumlig. Det använder man på ett reningsverk. Där tillsätter man ett ämne som gör att små korn av smuts fastnar i varandra och sjunker till botten. Då blir det grumliga vattnet klart igen.',
 'Temperaturen påverkar reaktionshastigheten. När det är varmt rör sig molekylerna fortare och krockar oftare. Därför ruttnar frukt snabbare på köksbänken än i kylskåpet, och bröd möglar fortare på sommaren. Kyla gör att det går långsammare, men den stoppar inte reaktionerna helt.',
 'En explosion är en reaktion som går extremt snabbt. Mycket gas och värme bildas på en gång, och gasen behöver plötsligt mycket mer plats. Till och med mjöl i luften kan ge en explosion om det kommer en gnista, eftersom de små kornen har en stor yta som kan reagera.'],
 [ch('q1', 'detail', 'Hur fort växer en droppsten enligt texten?', ['Ofta bara någon millimeter på tio år', 'Flera centimeter varje år', 'En meter på hundra år', 'Den växer inte alls'],
     'På det sättet växer en droppsten, ofta bara någon millimeter på tio år.', '{鍾乳石|しょうにゅうせき}は、たいてい10{年|ねん}で{数|すう}ミリしか{育|そだ}ちません。'),
  ch('q2', 'usage', 'Vad gör man på ett reningsverk?', ['Man tillsätter ett ämne så att smutsen sjunker till botten', 'Man värmer vattnet tills det blir gas', 'Man gör vattnet grumligt för att det ska bli godare', 'Man låter vatten droppa i en grotta'],
     'Där tillsätter man ett ämne som gör att små korn av smuts fastnar i varandra och sjunker till botten.', '{下水処理場|げすいしょりじょう}では、ある{物質|ぶっしつ}を{加|くわ}えて、{汚|よご}れの{小|ちい}さな{粒|つぶ}をくっつけ、{底|そこ}に{沈|しず}めます。'),
  tf('q3', 'detail', 'Bröd möglar fortare på sommaren.', True,
     'Därför ruttnar frukt snabbare på köksbänken än i kylskåpet, och bröd möglar fortare på sommaren.', '{暖|あたた}かいと{反応|はんのう}が{速|はや}くなるので、パンは{夏|なつ}のほうが{早|はや}くカビが{生|は}えます。'),
  tf('q4', 'inference', 'I kylskåpet stannar alla reaktioner helt.', False,
     'Kyla gör att det går långsammare, men den stoppar inte reaktionerna helt.', '{寒|さむ}さは{反応|はんのう}を{遅|おそ}くしますが、{完全|かんぜん}には{止|と}めません。'),
  ch('q5', 'inference', 'Varför kan mjöl i luften ge en explosion?', ['De små kornen har en stor yta som kan reagera', 'Mjöl är en vätska', 'Mjöl är lösligt i vatten', 'Det är kallt i luften'],
     'Till och med mjöl i luften kan ge en explosion om det kommer en gnista, eftersom de små kornen har en stor yta som kan reagera.', '{小|ちい}さな{粒|つぶ}は{反応|はんのう}できる{表面|ひょうめん}が{大|おお}きいので、{空気中|くうきちゅう}の{小麦粉|こむぎこ}は{火花|ひばな}で{爆発|ばくはつ}することがあります。')])
conv = ('Ni pratar om reaktioner som går snabbt eller långsamt i vardagen.',
 ['Hur gör du för att mat inte ska ruttna eller mögla så fort?', 'Har du varit i en grotta och sett droppstenar? Hur såg det ut?',
  'Vilka saker i köket är lösliga i vatten?', 'Vet du var det närmaste reningsverket finns där du bor?'])
fo(265, 'snabba-och-langsamma-reaktioner', 'Snabba och långsamma reaktioner', '{速|はや}い{反応|はんのう}と{遅|おそ}い{反応|はんのう}',
   'Lär dig förklara vad reaktionshastighet är, varför mat ruttnar fortare i värme och hur ett reningsverk gör grumligt vatten klart.',
   '{反応速度|はんのうそくど}とは{何|なに}か、なぜ{暖|あたた}かいと{食|た}べ{物|もの}が{早|はや}く{腐|くさ}るのか、そして{下水処理場|げすいしょりじょう}が{濁|にご}った{水|みず}をどう{澄|す}ませるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'reaktioner'])

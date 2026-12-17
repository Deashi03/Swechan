import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Att lyssna på varandra', [
 'Sara och Lina bor ihop och har bråkat om städningen i flera veckor. Aiko är vän med båda och vill hjälpa dem. Hon har läst en bok om konflikter. Där står det att det viktigaste är att lyssna på den andra.',
 'En kväll sätter de sig vid köksbordet. Först ska Sara berätta, och Lina ska bara lyssna. Ämnet är känsloladdat, och Lina vill avbryta flera gånger. Aiko gör tecken åt henne att vänta. Hon ber henne att ta ett steg tillbaka och lyssna färdigt.',
 'Då händer något. Lina förstår att det underliggande problemet inte är disken: Sara jobbar natt och är alltid trött. Båda tonar ner sina ord, och samtalet blir lugnare.',
 'Till slut enas de om ett nytt schema för städningen. De bestämmer att det ska gälla under en provperiod på en månad. Sedan ska de prata igen och se om det fungerar.',
 'När samtalet är slut ger Lina Sara en klapp på axeln, och Sara ger henne en kram. Aiko tänker på hur olika det är. I Japan har vänner ofta mindre kroppskontakt än i Sverige. Och kindpuss, som många hälsar med i Frankrike, är ovanligt i båda länderna.'],
 [ch('q1', 'detail', 'Vad har Sara och Lina bråkat om?', ['Städningen', 'Pengar', 'Semestern', 'Musik'],
     'Sara och Lina bor ihop och har bråkat om städningen i flera veckor.', 'サラとリーナは{何週間|なんしゅうかん}も{掃除|そうじ}のことでけんかしています。'),
  ch('q2', 'usage', 'Varför gör Aiko tecken åt Lina?', ['Hon vill att Lina ska vänta och lyssna.', 'Hon vill att Lina ska gå.', 'Hon vill ha kaffe.', 'Hon vill att Lina ska prata högre.'],
     'Aiko gör tecken åt henne att vänta.', 'アイコは、リーナに{話|はなし}をさえぎらずに{待|ま}つよう{合図|あいず}しました。'),
  tf('q3', 'inference', 'Disken är det egentliga problemet mellan Sara och Lina.', False,
     'Lina förstår att det underliggande problemet inte är disken: Sara jobbar natt och är alltid trött.', '{根底|こんてい}にある{問題|もんだい}は{皿洗|さらあら}いではなく、サラが{夜|よる}{働|はたら}いていていつも{疲|つか}れていることです。'),
  ch('q4', 'detail', 'Hur länge ska det nya schemat gälla först?', ['En månad', 'En vecka', 'Ett år', 'För alltid'],
     'De bestämmer att det ska gälla under en provperiod på en månad.', '{新|あたら}しい{当番表|とうばんひょう}は、まず1か{月|げつ}のお{試|ため}し{期間|きかん}で{使|つか}います。'),
  tf('q5', 'inference', 'Sara och Lina är sams igen när samtalet är slut.', True,
     'När samtalet är slut ger Lina Sara en klapp på axeln, och Sara ger henne en kram.', '{話|はな}し{合|あ}いのあと、リーナはサラの{肩|かた}をぽんとたたき、サラはリーナを{抱|だ}きしめました。')])
conv = ('Ni pratar om hur man lyssnar på någon som man är osams med, och om närhet mellan vänner.',
 ['Hur visar du att du lyssnar?', 'Varför är det svårt att lyssna när man är arg?',
  'Vilka ämnen är känsloladdade i ditt land?', 'Hur mycket kroppskontakt är normalt mellan vänner där du kommer ifrån?'])
v3(110, 'lyssna-och-bli-sams-igen', 'Lyssna och bli sams igen', '{話|はなし}を{聞|き}いて{仲直|なかなお}りする',
   'Lär dig prata om hur man lugnar ett bråk, hittar det verkliga problemet och kommer överens, och om hur man visar närhet i olika kulturer.',
   'けんかを{落|お}ち{着|つ}かせて{本当|ほんとう}の{問題|もんだい}を{見|み}つけ、{合意|ごうい}する{方法|ほうほう}や、{文化|ぶんか}による{親|した}しさの{表|あらわ}し{方|かた}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'konflikt', 'kommunikation'])

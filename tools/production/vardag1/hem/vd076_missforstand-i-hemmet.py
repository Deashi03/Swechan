import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Mjölk eller mjöl?', [
 'Aiko ringer Erik från jobbet. – Kan du köpa mjöl i affären? Det är mycket ljud på bussen, och Erik hör fel. Han köper mjölk.',
 'När Aiko kommer hem ser hon mjölken på bordet. – Varför köpte du mjölk? – Du sa ju mjölk! – Nej, du missförstod mig.',
 'De pratar förbi varandra en stund. Erik tror att Aiko syftar på mjölken i kylen, men hon menar kakan som hon ska baka. Det är oklart för dem båda vad den andra menar.',
 '– Får jag förtydliga? säger Aiko. Jag ska baka en kaka, och då behöver jag mjöl, inte mjölk. Nu kan de reda ut saken.',
 'Samma kväll blir det fel igen. Leo tar fel på väskorna och lägger sina böcker i Mias väska. Barnen har likadana väskor, och Leo blandar ihop dem hela tiden.',
 '– Du lyssnar aldrig, säger Aiko till Erik, men bara på skämt. Han skrattar och lovar att köpa mjöl i morgon.'],
 [ch('q1', 'detail', 'Vad ville Aiko att Erik skulle köpa?', ['Mjöl', 'Mjölk', 'Bröd', 'Socker'],
     'Jag ska baka en kaka, och då behöver jag mjöl, inte mjölk.', 'ケーキを{焼|や}くので、{牛乳|ぎゅうにゅう}ではなく{小麦粉|こむぎこ}が{必要|ひつよう}でした。'),
  tf('q2', 'inference', 'Erik köpte mjölk eftersom han inte hörde riktigt vad Aiko sa.', True,
     'Det är mycket ljud på bussen, och Erik hör fel.', 'バスの{中|なか}がうるさくて、エリックは{聞|き}き{間違|まちが}えました。'),
  ch('q3', 'usage', 'Aiko frågar: ”Får jag förtydliga?” Vad gör hon sedan?', ['Hon säger samma sak igen på ett tydligare sätt.', 'Hon pratar om något helt annat.', 'Hon slutar prata med Erik.', 'Hon säger något bara på skämt.'],
     'Jag ska baka en kaka, och då behöver jag mjöl, inte mjölk.', '「förtydliga」は、わかりやすく{言|い}い{直|なお}すことです。アイコは{何|なに}が{必要|ひつよう}なのかをはっきり{説明|せつめい}します。'),
  tf('q4', 'detail', 'Leo lägger sina böcker i sin egen väska.', False,
     'Leo tar fel på väskorna och lägger sina böcker i Mias väska.', 'レオはかばんを{間違|まちが}えて、ミアのかばんに{本|ほん}を{入|い}れました。'),
  tf('q5', 'inference', 'Aiko är arg på Erik på riktigt i slutet.', False,
     '– Du lyssnar aldrig, säger Aiko till Erik, men bara på skämt.', 'アイコは{冗談|じょうだん}で{言|い}っているだけで、{本気|ほんき}で{怒|おこ}ってはいません。')])
conv = ('Ni pratar om missförstånd: när ni har hört fel, missförstått någon eller pratat förbi varandra, och hur ni redde ut det.',
 ['Har du hört fel på ett svenskt ord någon gång? Vad hände?', 'Vilka svenska ord blandar du ihop?',
  'Vad säger du när du inte förstår vad någon syftar på?', 'Är det lätt att höra om någon säger något på skämt på svenska?'])
vd(76, 'missforstand-i-hemmet', 'Missförstånd i hemmet', '{家|いえ}での{誤解|ごかい}',
   'Lär dig berätta om när du har hört eller förstått fel, och be om och ge en tydligare förklaring så att alla förstår.',
   '{聞|き}き{間違|まちが}えたり{誤解|ごかい}したりしたことを{話|はな}し、みんながわかるように、もっとはっきりした{説明|せつめい}を{頼|たの}んだりしたりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'problem', 'kommunikation'])

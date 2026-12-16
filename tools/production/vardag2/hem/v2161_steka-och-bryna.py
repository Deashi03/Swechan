import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bryna.1', examples=[{'sv': 'Bryn köttet innan du lägger det i grytan.', 'ja': '{煮込|にこ}む{前|まえ}に{肉|にく}に{焼|や}き{色|いろ}をつけてください。'}])

reading = ('Kenji lagar köttgryta', [
 'Kenji ska laga köttgryta till sina vänner. Han har fått receptet av sin granne Ingrid. – Det viktigaste är att bryna köttet först, sa hon.',
 'Han sätter stekpannan på den största plattan och vrider upp värmen. Sedan lägger han i lite fett, en bit smör och lite olja.',
 'När smöret är varmt fräser han löken i några minuter. Det låter och luktar gott i hela köket. Han lägger löken i grytan.',
 'Sedan steker han köttet, lite i taget. Med stekspaden vänder han bitarna, så att de blir bruna på alla sidor. – Gyllenbruna, inte svarta, tänker han.',
 'Men telefonen ringer, och Kenji pratar lite för länge. När han kommer tillbaka luktar det bränt i köket. De sista bitarna är svarta. – Nej! Nu brände jag dem.',
 'Han slänger de brända bitarna och börjar om med resten. Två timmar senare är grytan klar, och vännerna tycker att den är jättegod.',
 ], [
  ch('q1', 'detail', 'Vem har gett Kenji receptet?', ['Hans granne Ingrid', 'Hans mamma', 'En kock', 'Hans vänner'],
     'Han har fått receptet av sin granne Ingrid.', 'ケンジは{近所|きんじょ}のイングリッドからレシピをもらいました。'),
  ch('q2', 'usage', 'Vad gör Kenji med stekspaden?', ['Han vänder köttbitarna.', 'Han skär löken.', 'Han rör i grytan.', 'Han lägger i smör.'],
     'Med stekspaden vänder han bitarna, så att de blir bruna på alla sidor.', 'フライ{返|がえ}しで{肉|にく}を{裏返|うらがえ}して、{全部|ぜんぶ}の{面|めん}に{焼|や}き{色|いろ}をつけます。'),
  tf('q3', 'detail', 'Kenji fräser löken innan han steker köttet.', True,
     'När smöret är varmt fräser han löken i några minuter.', 'バターが{熱|あつ}くなると、まず{玉|たま}ねぎを{数分|すうふん}{炒|いた}めます。'),
  ch('q4', 'inference', 'Varför blir de sista bitarna svarta?', ['Kenji pratar i telefon för länge.', 'Plattan är trasig.', 'Han har för lite fett.', 'Köttet är gammalt.'],
     'Men telefonen ringer, och Kenji pratar lite för länge.', '{電話|でんわ}で{長|なが}く{話|はな}しすぎて、{肉|にく}を{焦|こ}がしてしまいました。'),
  tf('q5', 'inference', 'Middagen blir dålig.', False,
     'Två timmar senare är grytan klar, och vännerna tycker att den är jättegod.', '{友|とも}だちはシチューがとてもおいしいと{思|おも}っています。'),
 ])
conv = ('Ni pratar om att steka mat hemma.',
 ['Vad brukar du steka?', 'Steker du i smör eller i olja?', 'Har du bränt maten någon gång? Vad hände?', 'Vilken mat steker man ofta i Japan?'])
v2(161, 'steka-och-bryna', 'Steka och bryna', '{焼|や}く・{焼|や}き{色|いろ}をつける',
   'Lär dig förstå ett recept och berätta hur du steker mat i pannan, så att den blir gyllenbrun och inte bränd.',
   'レシピを{理解|りかい}し、{食|た}べ{物|もの}を{焦|こ}がさずにこんがり{焼|や}く{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'matlagning', 'kök'])

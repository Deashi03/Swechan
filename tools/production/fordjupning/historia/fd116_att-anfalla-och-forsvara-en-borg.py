import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Muren, bron och tiden', [
 'Under medeltiden byggde kungar och stormän borgar och fästningar för att kunna försvara sitt land. En fästning hade tjocka murar av sten och höga torn. Runt muren fanns ofta en vallgrav med vatten, och över den gick en vindbrygga. När fienden kom drog man upp vindbryggan, och då fanns det ingen väg in.',
 'Det var svårt att ta en sådan plats. Den som ville anfalla en borg kunde försöka klättra över muren, men soldaterna på muren kämpade emot och sköt pilar och kastade stenar. Ett anfall rakt mot muren kostade ofta många liv.',
 'Därför valde många arméer ett annat sätt: de belägrade borgen. Soldaterna omringade den, så att ingen kunde komma in eller ut. Sedan väntade de. Inne i borgen blev det till slut ont om mat och vatten, och människorna där måste välja mellan att dö av hunger och att ge upp.',
 'En belägring kunde pågå i veckor eller månader. Den var inte bara svår för dem som satt inne i borgen. Även armén utanför behövde mat, och sjukdomar spreds lätt i lägret. Ofta hotade ledaren för armén dem som var inne i borgen: om de inte gav upp skulle de straffas hårt när borgen föll.',
 'Kalmar slott är ett exempel. Det har belägrats många gånger, eftersom den som hade Kalmar kunde styra handeln i södra Östersjön. Med tiden kom kanoner som kunde skjuta sönder murarna, och då förlorade de gamla borgarna mycket av sin betydelse.',
 ], [
  ch('q1', 'detail', 'Vad gjorde man med vindbryggan när fienden kom?', ['Man drog upp den', 'Man brände den', 'Man byggde en ny', 'Man öppnade den för fienden'],
     'När fienden kom drog man upp vindbryggan, och då fanns det ingen väg in.', '{敵|てき}が{来|く}るとはね{橋|ばし}を{引|ひ}き{上|あ}げ、{中|なか}に{入|はい}る{道|みち}はなくなりました。'),
  ch('q2', 'inference', 'Varför valde många arméer att belägra en borg i stället för att anfalla den direkt?', ['Ett anfall rakt mot muren kostade många liv', 'De hade inga soldater', 'Borgen hade ingen mur', 'De ville bo i lägret'],
     'Ett anfall rakt mot muren kostade ofta många liv.', '{城壁|じょうへき}に{正面|しょうめん}から{攻撃|こうげき}すると、{多|おお}くの{命|いのち}が{失|うしな}われることがよくありました。'),
  ch('q3', 'usage', 'Vilket ord passar? Soldaterna stod runt borgen på alla sidor. De hade … den.', ['omringat', 'försvarat', 'hotat', 'kämpat'],
     'Soldaterna omringade den, så att ingen kunde komma in eller ut.', '{兵士|へいし}たちは{城|しろ}を{取|と}り{囲|かこ}み、{誰|だれ}も{出入|でい}りできないようにしました。'),
  tf('q4', 'detail', 'En belägring var bara svår för människorna inne i borgen.', False,
     'Den var inte bara svår för dem som satt inne i borgen.', '{包囲戦|ほういせん}は、{城|しろ}の{中|なか}にいる{人々|ひとびと}にとってだけ{厳|きび}しいものではありませんでした。'),
  tf('q5', 'inference', 'Kanonerna gjorde de gamla borgarna mindre viktiga.', True,
     'Med tiden kom kanoner som kunde skjuta sönder murarna, och då förlorade de gamla borgarna mycket av sin betydelse.', 'やがて{城壁|じょうへき}を{壊|こわ}せる{大砲|たいほう}が{現|あらわ}れ、{古|ふる}い{城|しろ}はその{重要性|じゅうようせい}を{大|おお}きく{失|うしな}いました。'),
 ])
conv = ('Ni pratar om borgar, fästningar och krig förr i tiden.',
 ['Har du besökt en borg eller en fästning? Hur var den?', 'Hur skiljer sig japanska borgar från borgarna i Europa?',
  'Vad tror du var svårast under en belägring, inne i borgen eller utanför?', 'Varför tror du att så många gamla fästningar i dag är museer?'])
fd(116, 'att-anfalla-och-forsvara-en-borg', 'Att anfalla och försvara en borg', '{城|しろ}を{攻|せ}めることと{守|まも}ること',
   'Lär dig förklara hur borgar och fästningar byggdes för att försvara ett land och hur arméer försökte ta dem, genom anfall eller genom en lång belägring.',
   '{国|くに}を{守|まも}るために{城|しろ}や{要塞|ようさい}がどのように{造|つく}られたか、そして{軍隊|ぐんたい}が{攻撃|こうげき}や{長|なが}い{包囲戦|ほういせん}によって、どのようにそれを{奪|うば}おうとしたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'krig', 'medeltiden'])

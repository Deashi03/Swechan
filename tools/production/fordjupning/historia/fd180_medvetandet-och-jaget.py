import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vad är medvetandet, och vem är jag?', [
 'När du tänker på din mamma, känner glädje eller minns en sommar, har du ett mentalt tillstånd. Samtidigt kan en forskare mäta hjärnverksamheten i ditt huvud. Filosofer har länge frågat hur dessa två saker hänger ihop. Är tanken och hjärnans arbete samma sak, eller två olika saker?',
 'Descartes svarade med dualism. Enligt honom består människan av två helt olika slags saker: en kropp som tar plats och ett medvetande som inte gör det. Men då uppstår ett problem. Om själen inte är materia, hur kan den få armen att röra sig? Och hur kan ett slag mot huvudet påverka tankarna? Descartes trodde att det fanns en växelverkan mellan själ och kropp, men han kunde inte förklara hur den gick till.',
 'Motsatsen till dualism är monism, tanken att allt i grunden är av ett enda slag. Den vanligaste formen i dag är materialism. Enligt materialismen är alla tankar och känslor hjärnverksamhet och inget annat. Många forskare håller med, men andra menar att materialismen inte kan förklara hur det känns att uppleva något.',
 'En annan gammal fråga gäller personlig identitet. Kroppen förändras hela livet, och nästan alla celler byts ut. Vad gör då att du är samma person som när du var fem år? Den engelske filosofen John Locke svarade på 1600-talet att det är minnet. Du är samma person eftersom du kan minnas vad du har gjort och upplevt.',
 'Men vi glömmer mycket, och vissa människor förlorar minnet helt. Därför talar många i dag om en psykologisk kontinuitet: tankar, minnen, vanor och planer hänger ihop som en kedja från dag till dag. Jaget är då inte en fast sak, utan något som växer och förändras, ungefär som en berättelse som vi hela tiden skriver vidare på.',
 ], [
  ch('q1', 'detail', 'Vad menade Descartes med dualism?', ['Att människan består av två helt olika slags saker', 'Att allt är materia', 'Att minnet gör oss till samma person', 'Att hjärnan inte arbetar när vi sover'],
     'Enligt honom består människan av två helt olika slags saker: en kropp som tar plats och ett medvetande som inte gör det.', '{人間|にんげん}は、まったく{違|ちが}う{二|ふた}つの{種類|しゅるい}のものからできているという{考|かんが}えです。', correct=2),
  ch('q2', 'usage', 'Vilket problem hade Descartes med växelverkan?', ['Han kunde inte förklara hur själ och kropp påverkar varandra', 'Han trodde inte att kroppen fanns', 'Han kunde inte mäta hjärnverksamheten', 'Han hade förlorat minnet'],
     'Descartes trodde att det fanns en växelverkan mellan själ och kropp, men han kunde inte förklara hur den gick till.', '{魂|たましい}と{体|からだ}がどのように{影響|えいきょう}し{合|あ}うのかを{説明|せつめい}できませんでした。', correct=0),
  tf('q3', 'detail', 'Materialism är en form av monism.', True,
     'Den vanligaste formen i dag är materialism.', '{唯物論|ゆいぶつろん}は、{一元論|いちげんろん}のもっとも{一般的|いっぱんてき}な{形|かたち}です。'),
  tf('q4', 'detail', 'Enligt Locke är det kroppen som gör oss till samma person.', False,
     'Den engelske filosofen John Locke svarade på 1600-talet att det är minnet.', 'ロックは、{同|おな}じ{人|ひと}であるのは{記憶|きおく}によるのだと{考|かんが}えました。'),
  ch('q5', 'inference', 'Varför räcker inte minnet som svar för många filosofer i dag?', ['Vi glömmer mycket, och vissa förlorar minnet helt', 'Minnet är materia', 'Ingen har ett minne', 'Minnet finns bara hos barn'],
     'Men vi glömmer mycket, och vissa människor förlorar minnet helt.', '{人|ひと}は{多|おお}くのことを{忘|わす}れ、{記憶|きおく}をすべて{失|うしな}う{人|ひと}もいるからです。', correct=3),
 ])
conv = ('Ni diskuterar vad medvetandet är och vad som gör att man är samma person hela livet.',
 ['Tror du att tankar bara är hjärnverksamhet? Varför?', 'Är du samma person som när du var fem år? Vad är detsamma?', 'Om någon förlorar hela sitt minne, är han eller hon då en ny person?', 'Hur skulle du beskriva ditt eget jag med några ord?'])
fd(180, 'medvetandet-och-jaget', 'Medvetandet och jaget', '{意識|いしき}と{自我|じが}',
   'Lär dig att förklara och jämföra hur filosofer har tänkt om förhållandet mellan tankar och hjärna. Du kan också diskutera vad som gör att en människa är samma person genom hela livet.',
   '{考|かんが}えと{脳|のう}の{関係|かんけい}について、{哲学者|てつがくしゃ}たちがどう{考|かんが}えてきたかを{説明|せつめい}し、{比|くら}べられるようになります。また、{人|ひと}が{一生|いっしょう}を{通|つう}じて{同|おな}じ{人|ひと}であるのはなぜかについて{話|はな}し{合|あ}えます。',
   'C1', reading, conv, tags=['filosofi', 'medvetande', 'identitet'])

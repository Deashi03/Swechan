import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Små himlakroppar med stor betydelse', [
 'Upptäckten av Pluto gjordes 1930, och i över 70 år räknades den som solsystemets nionde planet. Men när forskarna hittade fler himlakroppar av samma storlek längre ut, ändrade de reglerna. År 2006 bestämde de att nedgradera Pluto till dvärgplanet. När en farkost flög förbi Pluto 2015, fick man se bilder av ytan för första gången. Där finns ett stort, ljust och hjärtformat område av is.',
 'Mellan Mars och Jupiter ligger asteroidbältet. Där kretsar miljontals asteroider kring solen. En asteroid är en klump av sten eller metall. De flesta är bara några meter eller kilometer stora och har en ojämn form. Japan har två gånger skickat en farkost till en asteroid och tagit hem sten därifrån.',
 'En komet består i stället mest av is blandad med damm och sten. Långt från solen är den mörk och liten. När den kommer nära solen, blir isen till gas, och kometen får en lång och lysande svans. Förr trodde många att kometer betydde olycka.',
 'En komet lämnar damm efter sig. Varje år passerar jorden genom samma moln av damm, och då brinner dammet upp i atmosfären. Vi ser det som stjärnfall. Om man ser många stjärnfall under några nätter, kallas det meteorsvärm. Den mest kända kommer i augusti.',
 'Ibland är stenen så stor att den inte hinner brinna upp. Om den når marken, kallas den meteorit. Ett stort nedslag kan få enorma följder. För 66 miljoner år sedan slog en asteroid som var ungefär tio kilometer bred ner i Mexiko. Klimatet förändrades, och dinosaurierna dog ut. Därför håller forskare i dag noga koll på asteroider som kommer nära jorden.'],
 [ch('q1', 'detail', 'När blev Pluto en dvärgplanet?', ['År 2006', 'År 1930', 'År 2015', 'För 70 år sedan'],
     'År 2006 bestämde de att nedgradera Pluto till dvärgplanet.', '{冥王星|めいおうせい}は2006{年|ねん}に{準惑星|じゅんわくせい}に{格下|かくさ}げされました。'),
  ch('q2', 'detail', 'Var ligger asteroidbältet?', ['Mellan Mars och Jupiter', 'Mellan jorden och Mars', 'Utanför Neptunus', 'Nära solen'],
     'Mellan Mars och Jupiter ligger asteroidbältet.', '{小惑星帯|しょうわくせいたい}は{火星|かせい}と{木星|もくせい}の{間|あいだ}にあります。'),
  tf('q3', 'detail', 'En komet har alltid en lång svans.', False,
     'Långt från solen är den mörk och liten.', '{彗星|すいせい}は{太陽|たいよう}から{遠|とお}いときは{暗|くら}くて{小|ちい}さく、{太陽|たいよう}に{近|ちか}づいたときだけ{尾|お}ができます。'),
  ch('q4', 'usage', 'Vad är en meteorsvärm?', ['Många stjärnfall under några nätter', 'En stor asteroid', 'En sten som har nått marken', 'En komet med lång svans'],
     'Om man ser många stjärnfall under några nätter, kallas det meteorsvärm.', '{数日|すうじつ}の{夜|よる}にたくさんの{流|なが}れ{星|ぼし}が{見|み}えることを{流星群|りゅうせいぐん}と{言|い}います。'),
  tf('q5', 'inference', 'Ett nedslag av en asteroid kan påverka livet på hela jorden.', True,
     'Klimatet förändrades, och dinosaurierna dog ut.', '{小惑星|しょうわくせい}の{衝突|しょうとつ}で{気候|きこう}が{変|か}わり、{恐竜|きょうりゅう}が{絶滅|ぜつめつ}しました。')])
conv = ('Ni pratar om stjärnfall, kometer och asteroider.',
 ['Har du sett ett stjärnfall? Önskade du dig något?', 'Vad vet du om de japanska farkosterna som har hämtat sten från asteroider?',
  'Är du orolig för att en asteroid ska slå ner på jorden? Varför eller varför inte?', 'Var är det bäst att titta på stjärnhimlen där du bor?'])
fd(274, 'asteroider-och-kometer', 'Asteroider och kometer', '{小惑星|しょうわくせい}と{彗星|すいせい}',
   'Lär dig beskriva de mindre himlakropparna i solsystemet och förklara vad man ser på natthimlen när en sten från rymden möter atmosfären.',
   '{太陽系|たいようけい}の{小|ちい}さな{天体|てんたい}について{説明|せつめい}し、{宇宙|うちゅう}の{石|いし}が{大気|たいき}に{入|はい}ったときに{夜空|よぞら}に{何|なに}が{見|み}えるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['astronomi', 'rymden'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur vet vi att jorden blir varmare?', [
 'Global uppvärmning betyder att medeltemperaturen på hela jordytan ökar under lång tid. För att veta om det händer räcker det inte att en sommar är varm. Man behöver mätningar från tusentals mätstationer på land och till havs, gjorda på samma sätt under många år.',
 'Sådana långa mätserier finns. I många länder har man mätt temperaturen sedan 1800-talet. Klimatforskare jämför ofta med den förindustriella tiden, åren 1850–1900, innan människor började bränna stora mängder kol och olja. Sedan dess har temperaturökningen varit drygt en grad. Det låter lite, men det är en medeltemperatur för hela jorden, och uppvärmningen går snabbare på land och i norr än över haven.',
 'Samtidigt har halten av koldioxid i luften ökat. Den mäts i miljondelar. Före industrialiseringen fanns det ungefär 280 miljondelar koldioxid i luften. I dag är det över 420. En av de mest kända mätserierna kommer från en mätstation på ett berg på Hawaii, där man har mätt koldioxiden varje dag sedan 1958.',
 'Jordens klimat har alltid varierat, till exempel under istiderna. Men de naturliga förändringarna, som små skillnader i solens strålning, kan inte förklara den snabba uppvärmningen de senaste hundra åren. FN:s klimatpanel samlar forskning från hela världen, och nästan alla klimatforskare är överens: det är människans utsläpp som är den viktigaste orsaken.',
 'Följderna märks redan. De senaste tio åren har varit de varmaste sedan mätningarna började, och rekordvarma somrar har blivit vanligare. Isen i Arktis blir mindre, glaciärerna smälter och havsnivån stiger.'],
 [ch('q1', 'inference', 'Varför räcker det inte med en varm sommar för att visa global uppvärmning?', ['Man behöver mätningar från hela jorden under många år', 'Det är alltid varmt på sommaren', 'Man mäter bara på vintern', 'Det finns inga mätstationer'],
     'Man behöver mätningar från tusentals mätstationer på land och till havs, gjorda på samma sätt under många år.', '{陸|りく}や{海|うみ}の{何千|なんぜん}もの{観測所|かんそくじょ}で、{何年|なんねん}も{同|おな}じ{方法|ほうほう}で{測|はか}ったデータが{必要|ひつよう}です。'),
  ch('q2', 'usage', 'Vilka år menar man med den förindustriella tiden?', ['1850–1900', '1958–2000', '1900–1950', 'Tiden efter 2000'],
     'Klimatforskare jämför ofta med den förindustriella tiden, åren 1850–1900, innan människor började bränna stora mängder kol och olja.', '{気候研究者|きこうけんきゅうしゃ}は、よく{産業革命前|さんぎょうかくめいまえ}の1850〜1900{年|ねん}と{比|くら}べます。'),
  tf('q3', 'detail', 'Uppvärmningen går lika snabbt överallt på jorden.', False,
     'Det låter lite, men det är en medeltemperatur för hela jorden, och uppvärmningen går snabbare på land och i norr än över haven.', '{温暖化|おんだんか}は{海|うみ}の{上|うえ}より{陸|りく}や{北|きた}の{地域|ちいき}で{速|はや}く{進|すす}んでいます。'),
  ch('q4', 'detail', 'Hur mycket koldioxid fanns i luften före industrialiseringen?', ['Ungefär 280 miljondelar', 'Över 420 miljondelar', 'Ungefär 1 958 miljondelar', 'Ingen alls'],
     'Före industrialiseringen fanns det ungefär 280 miljondelar koldioxid i luften.', '{産業化|さんぎょうか}の{前|まえ}は、{空気|くうき}の{中|なか}の{二酸化炭素|にさんかたんそ}は{約|やく}280ppmでした。'),
  tf('q5', 'detail', 'Nästan alla klimatforskare är överens om att människans utsläpp är den viktigaste orsaken.', True,
     'FN:s klimatpanel samlar forskning från hela världen, och nästan alla klimatforskare är överens: det är människans utsläpp som är den viktigaste orsaken.', 'ほとんどすべての{気候研究者|きこうけんきゅうしゃ}が、{人間|にんげん}の{排出|はいしゅつ}がもっとも{重要|じゅうよう}な{原因|げんいん}だという{点|てん}で{一致|いっち}しています。')])
conv = ('Ni pratar om klimatet och om hur det förändras.',
 ['Har du märkt att klimatet har förändrats där du bor?', 'Vilken rekordvarm sommar minns du?',
  'Vad tycker du att länder och människor borde göra för att minska utsläppen?', 'Varför tror du att långa mätserier är så viktiga?'])
fd(505, 'global-uppvarmning', 'Global uppvärmning', '{地球温暖化|ちきゅうおんだんか}',
   'Lär dig förklara hur forskarna vet att jorden blir varmare, vad mätningarna visar och varför människans utsläpp är den viktigaste orsaken.',
   '{研究者|けんきゅうしゃ}が{地球|ちきゅう}の{温暖化|おんだんか}をどうやって{知|し}るのか、{測定|そくてい}から{何|なに}がわかるか、そしてなぜ{人間|にんげん}の{排出|はいしゅつ}がもっとも{重要|じゅうよう}な{原因|げんいん}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['klimat', 'miljö'],
   factSources=[('Halten av koldioxid i luften är över 420 miljondelar.', 'NOAA Global Monitoring Laboratory, Mauna Loa', 'årligen'),
                ('Temperaturökningen sedan 1850–1900 är drygt en grad.', 'IPCC AR6; WMO State of the Global Climate', 'årligen'),
                ('De senaste tio åren har varit de varmaste sedan mätningarna började.', 'WMO State of the Global Climate', 'årligen')])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sköldpadda.1', defSv='Ett djur med ett hårt skal runt kroppen. Det rör sig ofta långsamt.',
 defJa='{体|からだ}のまわりに{硬|かた}い{甲羅|こうら}がある{動物|どうぶつ}。たいていゆっくり{動|うご}く。')
fix('s.fossil.1', explanation={
 'sv': 'Fossil visar hur livet på jorden såg ut för miljoner år sedan. De är ett viktigt stöd för teorin om evolutionen. Även olja och kol har bildats av växter och djur som levde för mycket länge sedan.',
 'ja': '{化石|かせき}は、{何百万年|なんびゃくまんねん}も{前|まえ}の{地球|ちきゅう}の{生命|せいめい}の{姿|すがた}を{教|おし}えてくれます。{進化論|しんかろん}を{支|ささ}える{大切|たいせつ}な{証拠|しょうこ}です。{石油|せきゆ}や{石炭|せきたん}も、ずっと{昔|むかし}に{生|い}きていた{植物|しょくぶつ}や{動物|どうぶつ}からできたものです。'})
fix('s.förstenad.1', examples=[
 {'sv': 'I museet finns en förstenad trädstam.', 'ja': '{博物館|はくぶつかん}には{化石|かせき}になった{木|き}の{幹|みき}があります。'},
 {'sv': 'Forskarna hittade förstenade ben av ett stort djur.', 'ja': '{研究者|けんきゅうしゃ}たちは、{大|おお}きな{動物|どうぶつ}の{化石|かせき}になった{骨|ほね}を{見|み}つけました。'}])
fix('s.avtryck.1', examples=[
 {'sv': 'I stenen ser man avtrycket av ett blad.', 'ja': '{石|いし}の{中|なか}に{葉|は}の{跡|あと}が{見|み}えます。'},
 {'sv': 'Djuret lämnade avtryck av sina fötter i leran.', 'ja': 'その{動物|どうぶつ}は{泥|どろ}に{足|あし}の{跡|あと}を{残|のこ}しました。'}])
fix('s.ammonit.1', defSv='Ett havsdjur som inte finns kvar i dag. Det hade ett runt skal som snurrar inåt och är vanligt som fossil.',
 examples=[{'sv': 'Han hittade en ammonit i kalkstenen.', 'ja': '{彼|かれ}は{石灰岩|せっかいがん}の{中|なか}にアンモナイトを{見|み}つけました。'},
  {'sv': 'Ammoniterna dog ut för ungefär 66 miljoner år sedan.', 'ja': 'アンモナイトは{約|やく}6600{万年前|まんねんまえ}に{絶滅|ぜつめつ}しました。'}],
 explanation={'sv': 'Ammoniter var havsdjur med ett hårt, runt skal och armar som en bläckfisk. De levde i hundratals miljoner år och dog ut för ungefär 66 miljoner år sedan, samtidigt som många andra stora djur. Skalen är vanliga fossil i många delar av världen.',
  'ja': 'アンモナイトは、{硬|かた}くて{丸|まる}い{殻|から}と、イカやタコのような{腕|うで}をもつ{海|うみ}の{生|い}き{物|もの}でした。{何億年|なんおくねん}も{生|い}きつづけ、{約|やく}6600{万年前|まんねんまえ}に、ほかの{多|おお}くの{大|おお}きな{動物|どうぶつ}と{同|おな}じころ{絶滅|ぜつめつ}しました。{殻|から}は{世界|せかい}の{多|おお}くの{地域|ちいき}で{化石|かせき}としてよく{見|み}つかります。'})
fix('s.trilobit.1', defSv='Ett havsdjur med skal i tre delar på längden, som levde för mycket länge sedan och inte finns kvar i dag.')
fix('s.dinosaurie.1', defSv='Ett djur som liknar en stor ödla och som levde på jorden för mycket länge sedan. Många dinosaurier var mycket stora.',
 defJa='トカゲに{似|に}た、ずっと{昔|むかし}に{地球|ちきゅう}にいた{動物|どうぶつ}。とても{大|おお}きなものが{多|おお}かった。')
fix('s.urfågel.1', defSv='Ett djur som inte finns kvar i dag. Det hade både fjädrar, tänder och klor och räknas som en av de första fåglarna.')
fix('s.levande-fossil.1', examples=[
 {'sv': 'Ett havsdjur som liknar en krabba med lång svans kallas ofta ett levande fossil.', 'ja': '{長|なが}い{尾|お}のあるカニのような{海|うみ}の{生|い}き{物|もの}、カブトガニは、よく「{生|い}きた{化石|かせき}」と{呼|よ}ばれます。'},
 {'sv': 'Många levande fossil lever i havet.', 'ja': '{生|い}きた{化石|かせき}の{多|おお}くは{海|うみ}にすんでいます。'}],
 explanation={'sv': 'Ett levande fossil är en art som nästan inte har förändrats på mycket lång tid. Ett exempel är ett havsdjur som liknar en krabba med lång svans och som har sett nästan likadant ut i hundratals miljoner år. Uttrycket är inte helt vetenskapligt, för även dessa arter har förändrats lite.',
  'ja': '「levande fossil」は、とても{長|なが}い{間|あいだ}ほとんど{変化|へんか}していない{種|しゅ}のことです。{長|なが}い{尾|お}のあるカニのような{海|うみ}の{生|い}き{物|もの}、カブトガニがその{例|れい}で、{何億年|なんおくねん}もほとんど{同|おな}じ{姿|すがた}をしています。ただし、これらの{種|しゅ}も{少|すこ}しは{変化|へんか}しているので、{厳密|げんみつ}な{科学用語|かがくようご}ではありません。'})
reading = ('Spår av liv i stenen', [
 'Ett fossil är rester av ett djur eller en växt som levde för mycket länge sedan. Fossil bildas när döda djur eller växter hamnar i lera eller sand som långsamt blir till sten. Ibland blir ett ben eller en trädstam helt förstenad. Ofta finns bara ett avtryck kvar: djuret är borta, men formen syns i stenen.',
 'I kalksten på Öland och Gotland är det vanligt att hitta trilobiter. De var små havsdjur med skal i tre delar, och de fanns i haven i mer än 250 miljoner år. Ammoniter är också vanliga fossil. De hade ett runt skal som snurrar inåt.',
 'De mest kända fossilen kommer från dinosaurierna. De levde på jorden i mer än 150 miljoner år. För ungefär 66 miljoner år sedan dog de stora dinosaurierna ut, samtidigt som ammoniterna. Urfågeln, som hittades i Tyskland på 1860-talet, hade både fjädrar och tänder. Den visar att fåglarna är släkt med dinosaurierna.',
 'De flesta arter som har levt på jorden är i dag utdöda. Men några arter har nästan inte förändrats på mycket lång tid. De kallas levande fossil. Även sköldpaddan har sett ungefär likadan ut i över 200 miljoner år.',
 'Fossil hjälper forskarna att förstå hur arter är släkt med varandra. Djupare lager i marken är oftast äldre än lagren ovanför. Genom att jämföra fossil från olika lager kan man se hur livet har förändrats. På vissa platser är det förbjudet att plocka fossil, så det är bra att kolla reglerna först.'],
 [ch('q1', 'detail', 'Hur bildas fossil?', ['Döda djur och växter hamnar i lera eller sand som blir sten', 'Djur äter sten och blir hårda', 'Is fryser djuren i tusentals år', 'Människor gör dem av lera'],
     'Fossil bildas när döda djur eller växter hamnar i lera eller sand som långsamt blir till sten.', '{化石|かせき}は、{死|し}んだ{動物|どうぶつ}や{植物|しょくぶつ}が{泥|どろ}や{砂|すな}に{埋|う}まり、それがゆっくり{石|いし}になってできます。'),
  ch('q2', 'usage', 'Vad kallas formen som blir kvar i stenen när djuret är borta?', ['Ett avtryck', 'En ammonit', 'Ett levande fossil', 'En urfågel'],
     'Ofta finns bara ett avtryck kvar: djuret är borta, men formen syns i stenen.', '{動物|どうぶつ}がなくなっても{石|いし}に{残|のこ}った{形|かたち}を「avtryck（{跡|あと}）」と{言|い}います。'),
  tf('q3', 'detail', 'Urfågeln hade både fjädrar och tänder.', True,
     'Urfågeln, som hittades i Tyskland på 1860-talet, hade både fjädrar och tänder.', '{始祖鳥|しそちょう}には{羽|はね}も{歯|は}もありました。'),
  tf('q4', 'inference', 'Ett fossil som ligger djupare i marken är oftast yngre.', False,
     'Djupare lager i marken är oftast äldre än lagren ovanför.', '{深|ふか}い{層|そう}ほどふつうは{古|ふる}いので、{深|ふか}いところの{化石|かせき}のほうが{古|ふる}いことが{多|おお}いです。'),
  ch('q5', 'inference', 'Varför är urfågeln viktig för forskarna?', ['Den visar att fåglarna är släkt med dinosaurierna', 'Den är ett levande fossil', 'Den levde i havet', 'Den hittades på Öland'],
     'Den visar att fåglarna är släkt med dinosaurierna.', '{始祖鳥|しそちょう}は、{鳥|とり}が{恐竜|きょうりゅう}の{仲間|なかま}であることを{示|しめ}しています。')])
conv = ('Ni pratar om fossil och om djur som levde för länge sedan.',
 ['Har du hittat ett fossil någon gång? Var?', 'Vilka fossil eller dinosaurier har du sett på museum?',
  'Varför tror du att så många arter är utdöda i dag?', 'Tycker du att man ska få plocka fossil i naturen?'])
fd(97, 'fossil-och-slaktskap', 'Fossil och släktskap', '{化石|かせき}と{類縁関係|るいえんかんけい}',
   'Lär dig förklara hur fossil bildas och hur de visar vilka djur som levde förr och hur arter är släkt med varandra.',
   '{化石|かせき}がどのようにできるか、そして{化石|かせき}から{昔|むかし}どんな{動物|どうぶつ}がいたか、{種|しゅ}どうしがどのように{近|ちか}い{関係|かんけい}にあるかがわかることを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'evolution', 'fossil'])

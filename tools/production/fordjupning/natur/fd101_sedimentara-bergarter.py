import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.porfyr.1', explanation={
 'sv': 'I porfyr syns några stora korn tydligt i en massa av mycket små korn. Det visar att stenen först svalnade långsamt och sedan snabbt. Porfyr från Älvdalen i Dalarna är mycket hård och blir blank när man slipar den. Den har använts till bord och till en kungs grav.',
 'ja': '「porfyr（{斑岩|はんがん}）」は、とても{細|こま}かい{粒|つぶ}の{中|なか}に{大|おお}きな{粒|つぶ}がはっきり{見|み}えます。はじめはゆっくり、そのあと{速|はや}く{冷|さ}えたしるしです。ダーラナ{地方|ちほう}エルヴダーレンの{斑岩|はんがん}はとてもかたく、{磨|みが}くとつやが{出|で}ます。{机|つくえ}や{王|おう}の{棺|ひつぎ}に{使|つか}われてきました。'})
fix('s.sandsten.1', explanation={
 'sv': 'Sandsten bildas när sand på en strand, i en öken eller på havsbotten pressas ihop och blir till sten. Man kan ofta känna kornen med handen. Sandsten är ganska mjuk och lätt att arbeta med, och man har byggt många kyrkor av den.',
 'ja': '「sandsten（{砂岩|さがん}）」は、{浜辺|はまべ}や{砂漠|さばく}、{海底|かいてい}の{砂|すな}が{押|お}し{固|かた}められて{石|いし}になったものです。{手|て}でさわると{粒|つぶ}を{感|かん}じることがよくあります。わりあいやわらかくて{加工|かこう}しやすいので、{多|おお}くの{教会|きょうかい}が{砂岩|さがん}で{建|た}てられました。'})
reading = ('Sten av eld och sten av lager', [
 'Magmatiska bergarter bildas av het, smält sten. Hur de ser ut beror på hur snabbt stenen svalnar. Basalt är mörk och finkornig, eftersom den har svalnat snabbt vid ytan. Den är den vanligaste bergarten på jordens yta, och under de stora haven finns mest basalt.',
 'Diabas har stelnat i sprickor i berget. Den är nästan svart och blir blank när man slipar den, och därför används den ofta till gravstenar. Porfyr har några stora korn i en massa av mycket små korn. Det visar att stenen först svalnade långsamt och sedan snabbt. Den röda porfyren från Älvdalen i Dalarna är känd för sin vackra färg.',
 'Hårda magmatiska bergarter, särskilt granit, har länge använts till gatsten. Gatstenen i många gamla stadskärnor har legat där i hundratals år.',
 'Sedimentära bergarter bildas på ett helt annat sätt. Floder för med sig sand och lera ut i sjöar och hav. Där sjunker de till botten och bildar avlagringar. Under mycket lång tid kommer nya lager ovanpå, och tyngden pressar ihop de gamla lagren till sten. Därför har sedimentära bergarter ofta tydliga lager.',
 'Sand som har pressats ihop blir sandsten. Om man tar på den känner man kornen. Mycket fin lera som har sjunkit till havsbotten i stilla vatten blir lerskiffer, en mörk sten som delar sig i tunna lager. Det är i sådana bergarter som man oftast hittar fossil.'],
 [ch('q1', 'detail', 'Var finns det mest basalt?', ['Under de stora haven', 'I Älvdalen', 'I gamla stadskärnor', 'I sprickor i granit'],
     'Den är den vanligaste bergarten på jordens yta, och under de stora haven finns mest basalt.', '{大|おお}きな{海|うみ}の{底|そこ}には、おもに{玄武岩|げんぶがん}があります。'),
  ch('q2', 'inference', 'Varför används diabas ofta till gravstenar?', ['Den är svart och blir blank när man slipar den', 'Den är mjuk och lätt', 'Den är röd och har stora korn', 'Den delar sig i tunna lager'],
     'Den är nästan svart och blir blank när man slipar den, och därför används den ofta till gravstenar.', '{輝緑岩|きりょくがん}はほとんど{黒|くろ}く、{磨|みが}くとつやが{出|で}るので、よく{墓石|ぼせき}に{使|つか}われます。'),
  tf('q3', 'detail', 'Porfyr har bara mycket små korn.', False,
     'Porfyr har några stora korn i en massa av mycket små korn.', '{斑岩|はんがん}には、{細|こま}かい{粒|つぶ}の{中|なか}に{大|おお}きな{粒|つぶ}がいくつかあります。'),
  ch('q4', 'usage', 'Vad kallas ett lager av sand eller lera som har sjunkit till botten?', ['En avlagring', 'En gatsten', 'En porfyr', 'En havsbotten'],
     'Där sjunker de till botten och bildar avlagringar.', '{底|そこ}にたまった{砂|すな}や{粘土|ねんど}の{層|そう}を「avlagring（{堆積物|たいせきぶつ}）」と{言|い}います。'),
  tf('q5', 'inference', 'Man hittar oftare fossil i lerskiffer än i basalt.', True,
     'Det är i sådana bergarter som man oftast hittar fossil.', '{化石|かせき}は、{頁岩|けつがん}のような{堆積岩|たいせきがん}の{中|なか}でよく{見|み}つかります。')])
conv = ('Ni pratar om stenar som ni ser i naturen och i staden.',
 ['Har du sett gatsten i en gammal stad? Var?', 'Vilka bergarter tror du att det finns där du bor?',
  'Har du varit på en plats med svart basalt, till exempel en vulkanö?', 'Varför tror du att man byggde många kyrkor av sandsten?'])
fd(101, 'sedimentara-bergarter', 'Sedimentära bergarter', '{堆積岩|たいせきがん}',
   'Lär dig förklara skillnaden mellan bergarter som bildas av smält sten och bergarter som bildas av lager av sand och lera, och var man möter dem.',
   '{溶|と}けた{石|いし}からできる{岩石|がんせき}と、{砂|すな}や{粘土|ねんど}の{層|そう}からできる{岩石|がんせき}の{違|ちが}い、そしてそれらにどこで{出会|であ}うかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'geologi', 'bergarter'])

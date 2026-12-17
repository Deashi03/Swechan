import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Surdegen i kylskåpet', [
 'Erik har börjat baka surdegsbröd. I kylskåpet står en glasburk med surdeg. Den är gjord av bara mjöl och vatten, men den lever. Varje fredag matar Erik surdegen med rågmjöl och lite vatten. – Den är som ett husdjur, säger Mia.',
 'På lördagen blandar han surdeg, vetemjöl, vatten och salt till en deg. Han knådar inte så mycket. I stället viker han degen några gånger och låter den jäsa i ett par timmar.',
 'Degen är lös, så Erik lyfter den med en degskrapa. Han formar ett runt bröd och lägger det i en jäskorg. Sedan får brödet kalljäsa i kylskåpet över natten. Då får det mer smak.',
 'På söndagsmorgonen är ugnen mycket varm. Erik snittar brödet med en vass kniv, så att det kan växa i ugnen. Sedan gräddar han det i fyrtio minuter. Hela köket luktar nybakat bröd.',
 'Brödet får en hård, mörk skorpa. Inkråmet är mjukt, med stora hål. – Det här är godare än brödet från bageriet, säger Aiko. Mia tar en skiva till. Hembakat bröd tar slut fort i den här familjen.',
 ], [
 ch('q1', 'detail', 'Vad är surdegen gjord av?', ['Mjöl och vatten', 'Jäst och socker', 'Mjölk och ägg', 'Salt och smör'],
    'Den är gjord av bara mjöl och vatten, men den lever.', 'サワー{種|だね}は{粉|こな}と{水|みず}だけでできています。'),
 ch('q2', 'usage', 'Vad betyder det att brödet får kalljäsa?', ['Det jäser långsamt på en kall plats', 'Det gräddas i en varm ugn', 'Det läggs i frysen', 'Man äter det kallt'],
    'Sedan får brödet kalljäsa i kylskåpet över natten.', '「kalljäsa」は、{冷|つめ}たい{場所|ばしょ}でゆっくり{発酵|はっこう}させることです。パンは{一晩|ひとばん}{冷蔵庫|れいぞうこ}に{入|い}れておきます。'),
 ch('q3', 'cause', 'Varför snittar Erik brödet?', ['Så att det kan växa i ugnen', 'Så att det blir mindre', 'För att se om det är färdigt', 'För att dela det i skivor'],
    'Erik snittar brödet med en vass kniv, så att det kan växa i ugnen.', 'オーブンの{中|なか}でパンがふくらめるように、{切|き}り{込|こ}みを{入|い}れます。'),
 tf('q4', 'detail', 'Erik knådar degen länge.', False,
    'Han knådar inte så mycket.', 'エリックはあまりこねません。'),
 tf('q5', 'inference', 'Familjen tycker om Eriks bröd.', True,
    'Hembakat bröd tar slut fort i den här familjen.', '{手作|てづく}りのパンは、この{家族|かぞく}ではすぐになくなります。'),
 ])
conv = ('Ni pratar om att baka bröd hemma och om vilket bröd ni tycker om.',
 ['Har du bakat bröd själv? Hur gick det?', 'Vad är skillnaden mellan bröd i Sverige och bröd i Japan?', 'Tycker du bäst om hård eller mjuk skorpa?', 'Skulle du vilja ha en surdeg hemma? Vem skulle mata den?'])
v3(143, 'brodbakning', 'Brödbakning', 'パン{作|づく}り',
   'Hur man talar om att baka bröd hemma, särskilt med surdeg: mjölet, redskapen och stegen från deg till färdigt bröd. Du lär dig följa ett brödrecept och beskriva hur ett bröd ska vara.',
   '{家|いえ}でパンを{焼|や}くこと、とくにサワー{種|だね}のパンについて{話|はな}すしかたを{学|まな}びます。{粉|こな}、{道具|どうぐ}、{生地|きじ}から{焼|や}き{上|あ}がりまでの{手順|てじゅん}。パンのレシピを{読|よ}んだり、パンのできあがりを{説明|せつめい}したりできるようになります。',
   'B1', reading, conv, tags=['mat', 'hobby', 'bakning'])

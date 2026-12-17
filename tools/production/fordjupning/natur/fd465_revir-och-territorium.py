import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
# Lästexten från den gamla modulen behålls i stort; ett stycke om försvar läggs till.
fix('s.markera-revir.1',
    examples=[{'sv': 'Hackspetten markerar revir genom att slå på en torr gren.', 'ja': 'キツツキは{枯|か}れ{枝|えだ}をたたいて{縄張|なわば}りを{主張|しゅちょう}します。'},
              {'sv': 'Hanen markerade sitt revir genom att kissa längs stigen.', 'ja': 'オスは{小道|こみち}に{沿|そ}っておしっこをして、{縄張|なわば}りを{示|しめ}しました。'}],
    explanation={'sv': 'Djur markerar revir på många sätt. Fåglar sjunger eller trummar, och däggdjur lämnar ofta lukt efter sig, till exempel genom att kissa eller gnida kroppen mot något. Meddelandet är ungefär: ”Här bor jag – håll dig borta!”',
                 'ja': '{動物|どうぶつ}はさまざまな{方法|ほうほう}で{縄張|なわば}りを{示|しめ}します。{鳥|とり}はさえずったり{木|き}をたたいたりし、{哺乳類|ほにゅうるい}はおしっこをしたり{体|からだ}をこすりつけたりして、においを{残|のこ}すことがよくあります。「ここは{私|わたし}の{場所|ばしょ}だ、{近|ちか}づくな」という{合図|あいず}です。'})
fix('s.doftmärka.1', defSv='Om djur: lämna sin lukt på ett ställe, till exempel genom att kissa där, så att andra djur känner den.')
reading = ('Här bor jag!', [
 'Det är en morgon i april. Johan och hans dotter Maja går en promenad i skogen. Överallt sjunger fåglar. – Det är revirsång, säger Johan. Hanen sjunger för att visa att det här är hans revir. Ett revir har en gräns, och den försvarar han mot andra hanar.',
 'Från ett dött träd hörs ett snabbt ljud. Det är en hackspett. – Trumningen är hackspettens sätt att markera revir, säger Johan. Vid stigen sitter en koltrast. När en annan hane landar i närheten blir koltrasten hotfull och jagar bort den andra hanen.',
 'Däggdjur använder ofta lukt i stället för ljud. Vid en stor sten ser Maja spillning. – Utter och räv lämnar spillning på stenar, säger Johan. Vargar och lodjur doftmärker längs gränsen till reviret. På ett träd ser de djupa märken. – Här har en björn klöst, säger Johan.',
 '– Är hela skogen björnens revir? frågar Maja. – Nej, svarar Johan. Björnens hemområde är mycket stort, och det delar den med andra björnar. Men vissa djur är mycket revirhävdande. En liten rödhake kan slåss för sitt lilla revir.',
 'På vägen hem hittar Maja en igelkott i gräset. Igelkotten rullar ihop sig till en boll av taggar när hon kommer nära. – Så brukar den försvara sig mot rävar och hundar, säger Johan. Andra djur gör sig större i stället. En padda kan blåsa upp sig med luft, så att den blir svårare för en orm att svälja.'],
 [ch('q1', 'usage', 'Varför sjunger fågelhanarna på våren?', ['För att visa att de har ett revir', 'För att de är rädda', 'För att de har hittat mat', 'För att de ska flytta'],
     'Hanen sjunger för att visa att det här är hans revir.', '{縄張|なわば}りがあることを{示|しめ}すためです。'),
  ch('q2', 'detail', 'Vad gör koltrasten när en annan hane kommer?', ['Den jagar bort honom', 'Den flyger sin väg', 'Den sjunger tillsammans med honom', 'Den spelar död'],
     'När en annan hane landar i närheten blir koltrasten hotfull och jagar bort den andra hanen.', 'ほかのオスを{追|お}い{払|はら}います。'),
  ch('q3', 'detail', 'Hur markerar vargar och lodjur sina revir?', ['Med lukt', 'Med sång', 'Med trumning', 'Med färger'],
     'Vargar och lodjur doftmärker längs gränsen till reviret.', 'においでマーキングします。'),
  tf('q4', 'detail', 'Märkena på trädet kommer från en hackspett.', False,
     '– Här har en björn klöst, säger Johan.', '{木|き}の{跡|あと}はクマがひっかいたものです。'),
  tf('q5', 'inference', 'Ett hemområde är alltid samma sak som ett revir.', False,
     'Björnens hemområde är mycket stort, och det delar den med andra björnar.', 'クマの{行動圏|こうどうけん}はほかのクマと{共有|きょうゆう}されています。'),
  tf('q6', 'inference', 'En uppblåst padda är svårare för en orm att äta.', True,
     'En padda kan blåsa upp sig med luft, så att den blir svårare för en orm att svälja.', '{体|からだ}をふくらませたヒキガエルは、ヘビが{飲|の}み{込|こ}みにくくなります。')])
conv = ('Ni pratar om djur, revir och försvar.',
 ['Vilka fåglar hör du sjunga på våren där du bor?', 'Har du sett en igelkott rulla ihop sig?',
  'Känner du till ett djur i Japan som är revirhävdande?', 'Finns det människor som markerar revir? Hur gör de?'])
F = [('Hos många tättingar sjunger hanen på våren för att hävda revir och locka till sig en hona.', 'Naturhistoriska riksmuseet (fågelsång)', 'aldrig'),
     ('Större hackspetten trummar med snabba slag på torra grenar för att markera revir och för att kommunicera med en partner.', 'Artdatabanken, SLU (större hackspett)', 'aldrig'),
     ('Uttrar och rävar lämnar spillning och urin på framträdande platser, vilket tolkas som doftmarkering. Vargar och lodjur doftmarkerar längs sina revir.', 'Svenska Jägareförbundet (viltfakta); Skandinaviska vargforskningsprojektet (SKANDULV)', 'aldrig'),
     ('Björnar klöser, biter och gnider sig mot träd, vilket forskare tolkar som ett sätt att lämna doftsignaler till andra björnar. Björnars hemområden är stora och går in i varandra.', 'Skandinaviska björnprojektet; Svenska Jägareförbundet (viltfakta) (björn)', 'aldrig'),
     ('Rödhaken försvarar sitt revir kraftigt mot andra rödhakar.', 'Artdatabanken, SLU (rödhake)', 'aldrig'),
     ('Igelkotten rullar ihop sig till en taggig boll när den känner sig hotad. Paddor kan blåsa upp kroppen med luft för att se större ut och bli svårare att svälja för ormar.', 'Naturhistoriska riksmuseet (igelkott); Encyclopaedia Britannica, ”toad”', 'aldrig')]
fd(465, 'revir-och-territorium', 'Revir och territorium', '{縄張|なわば}り',
   'Lär dig hur djur visar och försvarar sina revir med sång, lukt och märken, och hur de försvarar sig mot fiender.',
   '{動物|どうぶつ}が、さえずりやにおい、{跡|あと}で{縄張|なわば}りを{示|しめ}して{守|まも}る{方法|ほうほう}や、{敵|てき}から{身|み}を{守|まも}る{方法|ほうほう}を{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'djur', 'beteende'], factSources=F)

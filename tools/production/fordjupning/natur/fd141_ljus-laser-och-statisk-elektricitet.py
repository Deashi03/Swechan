import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.bländare.1', explanation={'sv': 'Bländaren är ett runt hål i kamerans objektiv. Det kan göras större eller mindre, ungefär som det svarta hålet mitt i ögat. En stor bländaröppning släpper in mycket ljus och passar när det är mörkt. En liten öppning släpper in mindre ljus, men då blir mer av bilden skarp.',
 'ja': '「bländare（{絞|しぼ}り）」は、カメラのレンズの{中|なか}にある{丸|まる}い{穴|あな}です。{目|め}の{真|ま}ん{中|なか}の{黒|くろ}い{部分|ぶぶん}のように、{大|おお}きくしたり{小|ちい}さくしたりできます。{絞|しぼ}りを{大|おお}きく{開|ひら}くと{光|ひかり}がたくさん{入|はい}り、{暗|くら}いときに{向|む}いています。{小|ちい}さくすると{入|はい}る{光|ひかり}は{減|へ}りますが、{写真|しゃしん}のより{広|ひろ}い{範囲|はんい}にピントが{合|あ}います。'})
fix('s.laser.1', explanation={'sv': 'En laser ger ljus som går i en mycket smal och rak stråle och som oftast har bara en färg. Lasrar finns i allt från pekare till verktyg som kan skära i metall. Även en liten laser kan skada ögat, så man ska aldrig titta in i en laserstråle.',
 'ja': '「laser（レーザー）」は、とても{細|ほそ}くまっすぐな{光線|こうせん}を、たいてい{一|ひと}つの{色|いろ}で{出|だ}します。ポインターから{金属|きんぞく}を{切|き}る{道具|どうぐ}まで、いろいろなところに{使|つか}われています。{小|ちい}さなレーザーでも{目|め}を{傷|いた}めることがあるので、レーザー{光線|こうせん}を{決|けっ}してのぞきこんではいけません。'})
fix('s.statisk-elektricitet.1', defSv='Elektrisk laddning som samlas på ett föremål och stannar kvar där, till exempel när man drar en ballong fram och tillbaka mot håret.',
 explanation={'sv': 'Statisk elektricitet uppstår när två material dras mot varandra och elektroner går över från det ena till det andra. Då blir det ena föremålet negativt laddat och det andra positivt laddat. Det är vanligast när luften är torr, till exempel inomhus på vintern.',
 'ja': '{静電気|せいでんき}は、{二|ふた}つの{素材|そざい}がこすれ{合|あ}って、{電子|でんし}が{一方|いっぽう}からもう{一方|いっぽう}へ{移|うつ}るときに{生|しょう}じます。すると、{一方|いっぽう}はマイナスに、もう{一方|いっぽう}はプラスに{帯電|たいでん}します。{冬|ふゆ}の{室内|しつない}のように、{空気|くうき}が{乾燥|かんそう}しているときによく{起|お}こります。'})
reading = ('Ljus som styrs och laddning som hoppar', [
 'En kamera behöver rätt mängd ljus. Bländaren är ett runt hål i objektivet som kan bli större eller mindre. När det är mörkt öppnar man bländaren mer, så att mer ljus kommer in. En liten bländare släpper in mindre ljus, men då blir mer av bilden skarp.',
 'En projektor gör tvärtom: den skickar ut ljus. Inne i projektorn finns en stark lampa, och linser gör bilden stor på väggen. En laser ger i stället en mycket smal och rak stråle, ofta med bara en färg. Titta aldrig in i en laser, eftersom även en liten laser kan skada ögat.',
 'Ljus och el hänger ihop, men el kan också stanna kvar på ett föremål. Det kallas statisk elektricitet. Om man tar en ballong och gnuggar den mot en ylletröja, går elektroner över från tröjan till ballongen. Ballongen blir negativt laddad, och nu kan den fastna på väggen eller dra till sig håret.',
 'På vintern är luften inomhus torr, och då kan laddningen bli stor. Har man gått på en matta och sedan tar i ett handtag av metall, kan man få en stöt. Ibland syns det också en liten gnista mellan fingret och handtaget. Det känns obehagligt, men en sådan stöt är ofarlig.',
 'I skolan kan man se om något är laddat med ett elektroskop. Det har två tunna blad av metall. När man håller fram en laddad ballong, får båda bladen samma laddning och går isär.',
 'Statisk elektricitet kan skada små delar inne i en dator. Därför jordar man ofta sig själv innan man öppnar en dator, så att laddningen kan gå ner i jorden i stället för in i datorn.'],
 [ch('q1', 'detail', 'Vad gör man med bländaren när det är mörkt?', ['Öppnar den mer', 'Gör den mindre', 'Tar bort den', 'Stänger den helt'],
     'När det är mörkt öppnar man bländaren mer, så att mer ljus kommer in.', '{暗|くら}いときは、{光|ひかり}がもっと{入|はい}るように{絞|しぼ}りを{開|ひら}きます。'),
  tf('q2', 'detail', 'Det är ofarligt att titta in i en liten laser.', False,
     'Titta aldrig in i en laser, eftersom även en liten laser kan skada ögat.', '{小|ちい}さなレーザーでも{目|め}を{傷|いた}めることがあるので、のぞきこんではいけません。'),
  ch('q3', 'usage', 'Vad händer när man gnuggar en ballong mot en ylletröja?', ['Elektroner går över till ballongen', 'Ballongen blir jordad', 'Ballongen får en stöt', 'Tröjan blir negativt laddad'],
     'Om man tar en ballong och gnuggar den mot en ylletröja, går elektroner över från tröjan till ballongen.', '{風船|ふうせん}をウールのセーターにこすりつけると、{電子|でんし}がセーターから{風船|ふうせん}へ{移|うつ}ります。'),
  tf('q4', 'inference', 'Man får lättare en stöt från ett handtag på vintern än på sommaren.', True,
     'På vintern är luften inomhus torr, och då kan laddningen bli stor.', '{冬|ふゆ}は{室内|しつない}の{空気|くうき}が{乾燥|かんそう}しているので、{電荷|でんか}が{大|おお}きくなりやすいです。'),
  ch('q5', 'inference', 'Varför går bladen i elektroskopet isär?', ['De får samma laddning', 'De blir jordade', 'De blir varma', 'De träffas av en laser'],
     'När man håller fram en laddad ballong, får båda bladen samma laddning och går isär.', '{帯電|たいでん}した{風船|ふうせん}を{近|ちか}づけると、{二枚|にまい}の{箔|はく}が{同|おな}じ{電荷|でんか}をもって{開|ひら}きます。')])
conv = ('Ni pratar om kameror, ljus och statisk elektricitet i vardagen.',
 ['När har du fått en stöt av statisk elektricitet?', 'Vad gör du för att få bra bilder när det är mörkt?',
  'Var har du sett en laser användas?', 'Varför tror du att det blir mer statisk elektricitet på vintern?'])
fd(141, 'ljus-laser-och-statisk-elektricitet', 'Ljus, laser och statisk elektricitet', '{光|ひかり}、レーザー、{静電気|せいでんき}',
   'Lär dig förklara hur en kamera tar in ljus, vad en laser är och varför man ibland får en stöt av statisk elektricitet.',
   'カメラがどのように{光|ひかり}を{取|と}り{入|い}れるか、レーザーとは{何|なに}か、そしてなぜときどき{静電気|せいでんき}でビリッとくるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fysik', 'elektricitet', 'optik'])

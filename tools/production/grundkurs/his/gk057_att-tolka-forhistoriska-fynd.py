import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.förhistorisk.1', explanation={
    'sv': 'Förhistorisk tid är den långa tiden innan det fanns skrivna texter. Det vi vet om den tiden kommer från saker som man har hittat i marken. I Sverige räknar man ofta stenåldern, bronsåldern och järnåldern till förhistorisk tid.',
    'ja': '「förhistorisk tid（{先史時代|せんしじだい}）」は、{書|か}かれた{文章|ぶんしょう}がなかった{長|なが}い{時代|じだい}です。その{時代|じだい}についてわかっていることは、{地面|じめん}から{見|み}つかったものに{基|もと}づいています。スウェーデンでは、{石器時代|せっきじだい}、{青銅器時代|せいどうきじだい}、{鉄器時代|てっきじだい}を{先史時代|せんしじだい}に{含|ふく}めることが{多|おお}いです。'})
fix('s.utgrävning.1', examples=[
    {'sv': 'Utgrävningen pågick hela sommaren.', 'ja': '{発掘|はっくつ}は{夏|なつ}の{間|あいだ}ずっと{続|つづ}きました。'},
    {'sv': 'Vid utgrävningarna hittades spår av flera hus.', 'ja': 'その{発掘|はっくつ}では、いくつもの{家|いえ}の{跡|あと}が{見|み}つかりました。'}],
    explanation={'sv': 'En utgrävning är ett noggrant arbete. Arkeologerna tar bort jorden lite i taget, ofta med små redskap. Allt som de hittar mäts, och man tar bilder av det och skriver ner det. I dag görs många utgrävningar innan man bygger nya vägar eller hus.',
                 'ja': '「utgrävning」は{丁寧|ていねい}な{作業|さぎょう}です。{考古学者|こうこがくしゃ}は、{小|ちい}さな{道具|どうぐ}を{使|つか}って{少|すこ}しずつ{土|つち}を{取|と}りのぞきます。{見|み}つけたものはすべて{測|はか}り、{写真|しゃしん}をとり、{記録|きろく}します。{今日|こんにち}では、{新|あたら}しい{道路|どうろ}や{家|いえ}を{建|た}てる{前|まえ}に{発掘|はっくつ}が{行|おこな}われることが{多|おお}いです。'})
fix('s.fornlämning.1', defSv='En plats eller sak i landskapet som visar att människor har levt där för länge sedan, till exempel en gravhög.',
    defJa='{墳丘|ふんきゅう}など、{大昔|おおむかし}にそこで{人々|ひとびと}が{暮|く}らしていたことを{示|しめ}す{場所|ばしょ}や{物|もの}。',
    explanation={'sv': 'Fornlämningar är spår av människor från äldre tider som finns kvar i landskapet, till exempel gravhögar, hällristningar och boplatser. I Sverige skyddas fornlämningar av lagen. Man får inte gräva i en fornlämning eller ta något därifrån utan lov.',
                 'ja': '「fornlämning」は、{古|ふる}い{時代|じだい}の{人々|ひとびと}の{跡|あと}で、{風景|ふうけい}の{中|なか}に{残|のこ}っているものです。{墳丘|ふんきゅう}、{岩面彫刻|がんめんちょうこく}、{住居跡|じゅうきょあと}などがあります。スウェーデンでは{遺跡|いせき}は{法律|ほうりつ}で{守|まも}られています。{許可|きょか}なしに{遺跡|いせき}を{掘|ほ}ったり、そこから{何|なに}かを{持|も}ち{去|さ}ったりしてはいけません。'})

reading = ('Att tolka förhistoriska fynd', [
 'Förhistorisk tid är tiden innan människorna började skriva. Det finns alltså inga texter från den tiden. Det vi vet kommer från fynd, alltså saker som man har hittat i marken.',
 'En arkeolog forskar om människor som levde för länge sedan. Arkeologer gräver försiktigt i marken, lite i taget. En sådan utgrävning kan ta flera månader. Allt som man hittar skrivs ner, och man skriver också exakt var det låg.',
 'Marken består av många jordlager. Det som ligger djupare är oftast äldre än det som ligger högre upp. Därför är det viktigt att veta i vilket jordlager ett fynd låg.',
 'Ett exempel: i ett långhus från järnåldern hittar arkeologerna många små ringar av bränd lera i en rad. De tolkar fyndet så att det har stått en vävstol där. Ringarna hängde längst ner på trådarna och höll dem raka när man vävde.',
 'Tyg blir sällan kvar så länge i jorden. Men i blöt mark kan man ibland hitta bitar av ylle som är flera tusen år gamla. Många gamla platser, som gravhögar och hällristningar, är fornlämningar. De skyddas av lagen, och man får inte gräva där utan lov.'],
 [ch('q1', 'detail', 'Varför finns det inga texter från förhistorisk tid?', ['Människorna hade inte börjat skriva', 'Texterna har brunnit', 'Arkeologerna har inte letat', 'Texterna ligger i blöt mark'],
     'Förhistorisk tid är tiden innan människorna började skriva.', '{先史時代|せんしじだい}は、{人々|ひとびと}が{文字|もじ}を{書|か}き{始|はじ}める{前|まえ}の{時代|じだい}です。'),
  tf('q2', 'inference', 'Ett fynd i ett djupt jordlager är oftast äldre än ett fynd högre upp.', True,
     'Det som ligger djupare är oftast äldre än det som ligger högre upp.', '{深|ふか}いところにあるものは、たいてい{上|うえ}のほうにあるものより{古|ふる}いです。'),
  ch('q3', 'detail', 'Vad hittade arkeologerna i långhuset från järnåldern?', ['Små ringar av bränd lera', 'Bitar av ylle', 'En gammal kniv', 'En hällristning'],
     'Ett exempel: i ett långhus från järnåldern hittar arkeologerna många små ringar av bränd lera i en rad.', '{例|れい}では、{鉄器時代|てっきじだい}のロングハウスで、{焼|や}いた{粘土|ねんど}の{小|ちい}さな{輪|わ}が{一列|いちれつ}に{並|なら}んで{見|み}つかりました。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Gravhögar och hällristningar är …, och de skyddas av lagen.”', ['fornlämningar', 'jordlager', 'vävstolar', 'utgrävningar'],
     'Många gamla platser, som gravhögar och hällristningar, är fornlämningar.', '{墳丘|ふんきゅう}や{岩面彫刻|がんめんちょうこく}のような{古|ふる}い{場所|ばしょ}は「fornlämning（{遺跡|いせき}）」です。'),
  tf('q5', 'inference', 'Vem som helst får gräva i en fornlämning.', False,
     'De skyddas av lagen, och man får inte gräva där utan lov.', '{遺跡|いせき}は{法律|ほうりつ}で{守|まも}られていて、{許可|きょか}なしに{掘|ほ}ってはいけません。')])
conv = ('Ni pratar om arkeologi och om hur vi kan veta något om tiden före skriften.',
 ['Skulle du vilja vara med på en utgrävning? Varför eller varför inte?', 'Vad skulle en arkeolog om tusen år kunna förstå om vår tid från det vi lämnar efter oss?',
  'Finns det fornlämningar där du bor? Vad vet du om dem?', 'Varför är det viktigt att lagen skyddar gamla platser?'])
gk(57, 'att-tolka-forhistoriska-fynd', 'Att tolka förhistoriska fynd', '{先史時代|せんしじだい}の{出土品|しゅつどひん}を{読|よ}み{解|と}く',
   'Lär dig hur arkeologer arbetar, hur de tar reda på hur gammalt ett fynd är och hur de drar slutsatser om människornas liv, till exempel om hur de gjorde tyg.',
   '{考古学者|こうこがくしゃ}がどのように{仕事|しごと}をし、{出土品|しゅつどひん}の{古|ふる}さをどう{調|しら}べ、たとえば{布|ぬの}の{作|つく}り{方|かた}など、{人々|ひとびと}の{暮|く}らしについてどう{結論|けつろん}を{出|だ}すかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'förhistoria', 'arkeologi'],
   factSources=[('Vävtyngder av bränd lera hittas ofta i rader i järnålderns hus och visar var en varpvävstol har stått.', 'Statens historiska museer (historiska.se), ”Textilhantverk under järnåldern”', 'aldrig'),
                ('Fornlämningar skyddas i Sverige av kulturmiljölagen; det är förbjudet att utan tillstånd gräva i en fornlämning.', 'Riksantikvarieämbetet (raa.se), ”Fornlämningar”', 'årligen')])

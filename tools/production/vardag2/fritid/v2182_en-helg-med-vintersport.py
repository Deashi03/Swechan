import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.masstart.1', defSv='En start där alla i loppet startar på samma gång.', defJa='レースの{参加者|さんかしゃ}{全員|ぜんいん}が{同時|どうじ}にスタートすること。')
fix('s.tidstillägg.1', examples=[
    {'sv': 'I det längsta loppet ger varje miss en minuts tidstillägg.', 'ja': 'いちばん{長|なが}いレースでは、1{発|ぱつ}{外|はず}すごとに1{分|ぷん}のタイムが{加算|かさん}されます。'},
    {'sv': 'Två missar gav henne två minuters tidstillägg.', 'ja': '2{発|はつ}{外|はず}したので、{彼女|かのじょ}には2{分|ふん}が{加算|かさん}されました。'}],
    explanation={'sv': 'Tidstillägg används i det längsta loppet i den sport där man både åker skidor och skjuter. Där åker man ingen straffrunda; i stället räknar man ihop alla missar och lägger till en minut per miss på tiden. I de andra loppen åker man straffrunda, så där syns straffet direkt i spåret.',
                 'ja': 'タイム{加算|かさん}は、スキーと{射撃|しゃげき}を{組|く}み{合|あ}わせたスポーツ（バイアスロン）のいちばん{長|なが}いレースで{使|つか}われます。そこではペナルティループを{滑|すべ}らず、{外|はず}した{数|かず}を{数|かぞ}えて、1{発|ぱつ}につき1{分|ぷん}をタイムに{加|くわ}えます。ほかのレースではペナルティループを{滑|すべ}るので、{罰|ばつ}がすぐコース{上|じょう}で{見|み}えます。'})
fix('s.jaktstart.1', explanation={'sv': 'I en jaktstart är den som korsar mållinjen först vinnaren, och alla kan se hur loppet går. Startordningen och tidsavstånden bestäms av ett kortare lopp som har åkts tidigare. Skillnaden mot masstart är att i masstart startar alla på samma gång.',
    'ja': 'パシュートでは、{最初|さいしょ}にゴールラインを{越|こ}えた{人|ひと}が{勝者|しょうしゃ}なので、レースの{展開|てんかい}が{誰|だれ}にでもわかります。スタートの{順番|じゅんばん}とタイム{差|さ}は、その{前|まえ}に{行|おこな}われた{短|みじか}いレースで{決|き}まります。マススタートとの{違|ちが}いは、マススタートでは{全員|ぜんいん}が{同時|どうじ}にスタートすることです。'})

reading = ('En helg med vintersport', [
 'Olle älskar vintersport, och den här helgen får han se mycket. På lördagsmorgonen sitter han framför tv:n och tittar på ett störtlopp. Åkarna kommer ner för backen i över hundra kilometer i timmen.',
 'Sedan kommer ett lopp där åkarna både åker skidor och skjuter. Det är jaktstart, så den som var bäst i fredagens lopp startar först. Olle förklarar för sin dotter Elsa att det finns ett lopp där man inte åker straffrunda. Där får man tidstillägg i stället för varje miss.',
 'På kvällen går de på ishockey. Två spelare från hemmalaget hamnar i utvisningsbåset, men laget klarar sig. Sedan får hemmalaget själv spela powerplay och gör mål. Hela hallen står upp och jublar.',
 'På söndagen tittar de på bandy utomhus. Planen är stor som en fotbollsplan, och alla som tittar håller varma koppar i händerna. Efter matchen gör de en skidtur på sjön. Olle har en kastlina i ryggsäcken, för man vet aldrig hur tjock isen är.',
 'På sjön har en klubb ett litet lopp med masstart. Alla startar samtidigt och försvinner bort över isen. Olle och Elsa stannar och dricker varm blåbärssoppa.',
 ], [
  ch('q1', 'detail', 'Vad tittar Olle på först på lördagen?', ['Ett störtlopp', 'En match i bandy', 'En match i ishockey', 'Ett lopp på sjön'],
     'På lördagsmorgonen sitter han framför tv:n och tittar på ett störtlopp.', '{土曜日|どようび}の{朝|あさ}、オッレはテレビで{滑降|かっこう}を{見|み}ています。'),
  ch('q2', 'usage', 'Vem startar först i en jaktstart?', ['Den som var bäst i ett tidigare lopp', 'Den som är yngst', 'Alla startar på samma gång', 'Den som har missat mest'],
     'Det är jaktstart, så den som var bäst i fredagens lopp startar först.', 'パシュートでは、{前|まえ}のレースでいちばんよかった{人|ひと}が{最初|さいしょ}にスタートします。'),
  tf('q3', 'usage', 'Hemmalaget har fler spelare på isen när det spelar powerplay.', True,
     'Sedan får hemmalaget själv spela powerplay och gör mål.', 'パワープレーでは、{相手|あいて}が{退場|たいじょう}しているので、{自分|じぶん}のチームの{選手|せんしゅ}のほうが{多|おお}くなります。'),
  tf('q4', 'detail', 'Matchen i bandy som de ser spelas inne i en hall.', False,
     'På söndagen tittar de på bandy utomhus.', 'バンディの{試合|しあい}は{屋外|おくがい}で{行|おこな}われます。'),
  ch('q5', 'inference', 'Varför har Olle en kastlina med sig?', ['Om någon skulle ramla genom isen', 'För att mäta hur lång sjön är', 'För att dra Elsa på skidor', 'För att fiska'],
     'Olle har en kastlina i ryggsäcken, för man vet aldrig hur tjock isen är.', '{氷|こおり}が{割|わ}れて{誰|だれ}かが{水|みず}に{落|お}ちたときに{使|つか}うためです。'),
 ])
conv = ('Ni pratar om vintersporter som ni tittar på eller själva håller på med.',
 ['Vilken vintersport tycker du är roligast att titta på?', 'Har du sett en hockeymatch eller en bandymatch på riktigt?', 'Vad tar du med dig när du går ut på isen?', 'Vilka vintersporter är populära i Japan?'])
v2(182, 'en-helg-med-vintersport', 'En helg med vintersport', 'ウィンタースポーツの{週末|しゅうまつ}',
   'Lär dig förstå och berätta om vintersport på tv och på plats: olika sorters lopp, regler i hockey och hur man är säker på isen.',
   'テレビや{会場|かいじょう}で{見|み}るウィンタースポーツについて、いろいろなレースの{種類|しゅるい}、アイスホッケーのルール、{氷|こおり}の{上|うえ}での{安全|あんぜん}を{理解|りかい}し、{話|はな}せるようになります。',
   'B2', reading, conv, tags=['fritid', 'sport', 'vintersport'])

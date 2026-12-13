import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.muntlig.1',
 examples=[{'sv': 'Provet har en muntlig del, där man svarar genom att prata.', 'ja': 'その{試験|しけん}には、{話|はな}して{答|こた}える{口頭|こうとう}の{部分|ぶぶん}があります。'}])
fix('s.underkänd.1', explanation={
 'sv': 'Den som är underkänd har inte nått det som behövs för att bli godkänd. I skolan motsvarar det betyget F, och man kan ofta göra om provet.',
 'ja': '{不合格|ふごうかく}とは、{合格|ごうかく}に{必要|ひつよう}な{水準|すいじゅん}に{届|とど}かなかったということです。{学校|がっこう}ではFの{成績|せいせき}にあたり、たいていテストを{受|う}け{直|なお}せます。'})
fix('s.väl-godkänd.1', explanation={
 'sv': 'Väl godkänd är det högsta betyget när en kurs har tre steg: underkänd, godkänd och väl godkänd. Man får det när man har visat att man kan mer än det som behövs för att bli godkänd. Man säger att man får väl godkänt på en tenta.',
 'ja': '「väl godkänd」は、{不合格|ふごうかく}・{合格|ごうかく}・{優|ゆう}の3{段階|だんかい}の{成績|せいせき}でいちばん{上|うえ}です。{合格|ごうかく}に{必要|ひつよう}な{以上|いじょう}のことができると{示|しめ}したときにもらえます。「få väl godkänt på en tenta」と{言|い}います。'})
fix('s.komplettera.1',
 examples=[{'sv': 'Karin läser på kvällarna för att komplettera sina betyg.', 'ja': 'カリンは{成績|せいせき}を{補|おぎな}うために、{夜|よる}に{勉強|べんきょう}しています。'}],
 explanation={'sv': 'Man kompletterar till exempel sina betyg eller en text. Det betyder att man lägger till det som fattas.',
              'ja': 'たとえば{成績|せいせき}や{文章|ぶんしょう}を「komplettera」します。{足|た}りないものを{加|くわ}えるという{意味|いみ}です。'})
reading = ('Från tenta till examen', [
 'På många svenska universitet skriver man inte sitt namn på tentan. I stället får man en anonymkod, en kod med siffror och bokstäver. Då vet läraren inte vem som har skrivit svaren, och alla bedöms på samma sätt.',
 'Alla kurser har inte en tenta. Ibland består examinationen av inlämningsuppgifter, som man gör hemma och lämnar in före ett visst datum. På andra kurser har man ett muntligt prov, där man svarar genom att prata med läraren.',
 'Många kurser har tre betyg. Den som inte har klarat kursen är underkänd. Den som har klarat det som behövs är godkänd. Den som kan ännu mer blir väl godkänd, och det är det högsta betyget.',
 'Om man blir underkänd på en tenta kan man skriva en omtenta några veckor senare. Om det bara fattas lite i en inlämningsuppgift får man ibland komplettera den, alltså lägga till det som saknas.',
 'När man har klarat alla kurser i en utbildning kan man ta examen. En examen är alltså inte ett prov, utan det man får när utbildningen är klar. Med en examen kan man söka jobb, till exempel som lärare eller sjuksköterska.'],
 [ch('q1', 'detail', 'Varför skriver man en anonymkod på tentan?', ['Så att läraren inte vet vem som har skrivit svaren', 'Så att tentan går fortare', 'Så att man kan skriva en omtenta', 'Så att man får väl godkänt'],
     'Då vet läraren inte vem som har skrivit svaren, och alla bedöms på samma sätt.',
     '{先生|せんせい}が{誰|だれ}の{答案|とうあん}か{知|し}らずに、{全員|ぜんいん}を{同|おな}じように{評価|ひょうか}するためです。'),
  tf('q2', 'usage', 'En examen är ett prov i slutet av en kurs.', False,
     'En examen är alltså inte ett prov, utan det man får när utbildningen är klar.',
     '「examen」は{試験|しけん}ではなく、{教育|きょういく}を{終|お}えたときにもらう{学位|がくい}や{資格|しかく}です。'),
  ch('q3', 'detail', 'Vilket betyg är högst?', ['Väl godkänd', 'Godkänd', 'Underkänd', 'Omtenta'],
     'Den som kan ännu mer blir väl godkänd, och det är det högsta betyget.', 'いちばん{上|うえ}の{成績|せいせき}は「väl godkänd（{優|ゆう}）」です。'),
  tf('q4', 'inference', 'Den som blir underkänd en gång kan ändå klara kursen.', True,
     'Om man blir underkänd på en tenta kan man skriva en omtenta några veckor senare.',
     '{再試験|さいしけん}があるので、{一度|いちど}{不合格|ふごうかく}になっても{合格|ごうかく}できます。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Det fattas en sida i din text. Du måste … den.”', ['komplettera', 'tentera', 'examinera', 'redovisa'],
     'Om det bara fattas lite i en inlämningsuppgift får man ibland komplettera den, alltså lägga till det som saknas.',
     '{足|た}りない{部分|ぶぶん}を{加|くわ}えることを「komplettera」と{言|い}います。')])
conv = ('Ni pratar om betyg och om att ta examen.',
 ['Vad tycker du om att skriva en anonymkod i stället för sitt namn?', 'Vill du hellre ha en muntlig tenta eller en inlämningsuppgift? Varför?',
  'Är det bra att man kan skriva en omtenta? Varför eller varför inte?', 'Vilken examen skulle du vilja ta i Sverige?'])
gk(38, 'betyg-omtentor-och-examen', 'Betyg, omtentor och examen', '{成績|せいせき}、{再試験|さいしけん}と{学位|がくい}',
   'Lär dig hur studenterna bedöms på en kurs, vilka betyg som finns, vad man gör om man inte klarar en tenta och vad det betyder att ta examen.',
   '{科目|かもく}で{学生|がくせい}がどのように{評価|ひょうか}されるか、どんな{成績|せいせき}があるか、{試験|しけん}に{落|お}ちたらどうするか、そして{卒業|そつぎょう}するとはどういうことかを{学|まな}びます。',
   'B1', reading, conv, tags=['utbildning', 'universitet', 'examen'])

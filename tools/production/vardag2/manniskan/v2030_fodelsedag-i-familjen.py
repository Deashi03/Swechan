import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.fiskdamm.1', explanation={'sv': 'Fiskdamm är en gammal och mycket vanlig lek på svenska barnkalas. En vuxen sitter bakom en filt eller en soffa. Barnen håller ett snöre över filten, och den vuxna sätter fast en liten present eller lite godis i snöret. Alla barn får något, så ingen blir ledsen.',
    'ja': '「fiskdamm」は、スウェーデンの{子|こ}どもの{誕生日会|たんじょうびかい}でとてもよく{行|おこな}われる{昔|むかし}からの{遊|あそ}びです。{大人|おとな}が{布|ぬの}やソファの{後|うし}ろに{隠|かく}れていて、{子|こ}どもがひもを{布|ぬの}の{向|む}こうに{垂|た}らすと、{大人|おとな}がひもに{小|ちい}さなプレゼントやお{菓子|かし}をつけてくれます。{子|こ}ども{全員|ぜんいん}が{何|なに}かをもらえるので、{誰|だれ}も{悲|かな}しい{思|おも}いをしません。'})

reading = ('Mormor fyller åttio', [
 'I lördags fyllde Saras mormor Ingrid åttio år. Hela familjen kom till hennes hus på landet, både barn, barnbarn och barnbarnsbarn.',
 'På morgonen fick Ingrid frukost på sängen av Sara och hennes dotter Elin. Elin hade gjort ett kort själv, och Ingrid blev mycket glad.',
 'På eftermiddagen satt alla vid ett långt bord i trädgården. När tårtan kom sjöng de födelsedagssången och hurrade fyra gånger. Ingrid blåste ut ljusen, men det tog tre försök. Alla skrattade.',
 'Barnen lekte fiskdamm bakom soffan, och alla fick godis. Saras bröder brukar bråka om politik, men i dag lovade de att hålla sams. – Inget familjebråk på mormors dag, sa Sara.',
 'Till sist tog de ett stort familjefoto på trappan. Innan gästerna åkte hem gick de runt och tackade för maten. – Vilken sammanhållning ni har, sa grannen, som också var bjuden. Ingrid log. – Ja, det är det finaste jag har.',
 ], [
  ch('q1', 'detail', 'Hur gammal blev Ingrid?', ['Åttio år', 'Sjuttio år', 'Nittio år', 'Sextio år'],
     'I lördags fyllde Saras mormor Ingrid åttio år.', 'サラの{祖母|そぼ}イングリッドは80{歳|さい}になりました。'),
  tf('q2', 'detail', 'Ingrid blåste ut alla ljus på en gång.', False,
     'Ingrid blåste ut ljusen, men det tog tre försök.', 'イングリッドは3{回|かい}{目|め}でやっとろうそくを{吹|ふ}き{消|け}しました。'),
  ch('q3', 'usage', 'Vad betyder det att bröderna lovade att ”hålla sams”?', ['De skulle inte bråka.', 'De skulle laga maten.', 'De skulle sitta bredvid varandra.', 'De skulle åka hem tidigt.'],
     'Saras bröder brukar bråka om politik, men i dag lovade de att hålla sams.', '{兄弟|きょうだい}は、{今日|きょう}はけんかをしないと{約束|やくそく}しました。'),
  ch('q4', 'detail', 'Var lekte barnen fiskdamm?', ['Bakom soffan', 'I trädgården', 'Under bordet', 'På trappan'],
     'Barnen lekte fiskdamm bakom soffan, och alla fick godis.', '{子|こ}どもたちはソファの{後|うし}ろで{魚釣|さかなつ}りゲームをしました。'),
  tf('q5', 'inference', 'Familjen betyder mycket för Ingrid.', True,
     '– Ja, det är det finaste jag har.', 'イングリッドは、{家族|かぞく}のまとまりが{自分|じぶん}のいちばん{大切|たいせつ}なものだと{言|い}っています。'),
 ])
conv = ('Ni pratar om födelsedagar och om när familjen träffas.',
 ['Hur firar man födelsedagar i din familj?', 'Vilken sång sjunger man på födelsedagar i Japan?', 'Vad säger man i Japan när man har ätit? Jämför med tack för maten.', 'Hur gör man i din familj för att hålla sams när man tycker olika?'])
v2(30, 'fodelsedag-i-familjen', 'Födelsedag i familjen', '{家族|かぞく}の{誕生日|たんじょうび}',
   'Lär dig berätta hur en födelsedag firas i Sverige och vad man säger och gör när familjen träffas.',
   'スウェーデンで{誕生日|たんじょうび}をどう{祝|いわ}うか、{家族|かぞく}が{集|あつ}まるときに{何|なに}を{言|い}い、{何|なに}をするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'familj', 'högtider'])

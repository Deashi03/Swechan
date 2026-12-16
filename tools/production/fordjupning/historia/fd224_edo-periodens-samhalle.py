import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Lång fred i Edo', [
 'Under 1500-talet krigade länsfurstarna i Japan mot varandra. År 1543 kom de första eldvapnen till Japan med sjömän från Portugal, och snart användes de i stora slag. År 1603 blev Tokugawa Ieyasu shogun, och shogunatet i Edo styrde Japan i mer än 250 år. Det var en lång fredstid utan stora krig. Edo, som i dag heter Tokyo, växte snabbt och hade på 1700-talet mer än en miljon invånare.',
 'Japan var ett ståndssamhälle. Överst stod samurajerna, som var krigarklassen. Sedan kom bönderna, hantverkarna och köpmännen. Det var svårt att byta stånd. Bönderna betalade skatt i ris, och samurajerna fick sin lön i ris. I verkligheten blev många köpmän rika, medan många samurajer hade ont om pengar.',
 'Länsfurstarna måste bo vartannat år i Edo, och deras fruar och barn måste alltid bo kvar där, nästan som gisslan. När länsfurstarna reste mellan Edo och sina områden följde hundratals samurajer med. Därför fanns det många värdshus längs landsvägarna. Runt länsfurstarnas borgar växte borgstäder fram.',
 'På 1600-talet stängde Japan nästan helt sina gränser. Kristendomen blev förbjuden, och förbudet var mycket strängt. Japaner fick inte resa utomlands. Av alla människor från Europa fick bara holländarna handla med Japan, och de fick bo på en liten handelsstation på ön Dejima i Nagasaki. Handeln med Kina och Korea fortsatte i mindre skala.',
 'I städerna växte en ny kultur fram bland köpmän och hantverkare. Man gick på teater, och färgglada träsnitt blev populära. Hokusais bild av en stor våg är ett känt träsnitt från den här tiden. Många barn gick i en tempelskola, och en stor del av befolkningen var läskunnig.',
 ], [
  ch('q1', 'detail', 'Hur länge styrde shogunatet i Edo?', ['Mer än 250 år', 'Ungefär 50 år', 'Mer än 1 000 år', 'Bara tio år'],
     'År 1603 blev Tokugawa Ieyasu shogun, och shogunatet i Edo styrde Japan i mer än 250 år.', '{江戸幕府|えどばくふ}は250{年|ねん}{以上|いじょう}{日本|にほん}を{治|おさ}めました。', correct=1),
  ch('q2', 'detail', 'Vilka stod överst i ståndssamhället?', ['Samurajerna', 'Köpmännen', 'Bönderna', 'Hantverkarna'],
     'Överst stod samurajerna, som var krigarklassen.', '{一番|いちばん}{上|うえ}は{武士|ぶし}でした。', correct=2),
  ch('q3', 'inference', 'Varför fanns det många värdshus längs landsvägarna?', ['Länsfurstarna reste ofta med många samurajer', 'Bönderna sålde sitt ris där', 'Holländarna byggde dem', 'Japaner reste ofta utomlands'],
     'När länsfurstarna reste mellan Edo och sina områden följde hundratals samurajer med.', '{大名|だいみょう}が{大勢|おおぜい}の{武士|ぶし}を{連|つ}れて{旅|たび}をしたからです（{参勤交代|さんきんこうたい}）。', correct=0),
  tf('q4', 'usage', 'Förbudet mot kristendomen var mycket strängt.', True,
     'Kristendomen blev förbjuden, och förbudet var mycket strängt.', 'キリスト{教|きょう}は{禁止|きんし}され、その{禁止|きんし}はとても{厳|きび}しいものでした。'),
  tf('q5', 'inference', 'Under Edoperioden kunde nästan ingen i Japan läsa.', False,
     'Många barn gick i en tempelskola, och en stor del av befolkningen var läskunnig.', '{寺子屋|てらこや}に{通|かよ}う{子|こ}どもが{多|おお}く、{読|よ}み{書|か}きのできる{人|ひと}がたくさんいました。'),
 ])
conv = ('Ni pratar om livet i Japan under Edoperioden.',
 ['I vilket stånd skulle du helst ha levt under Edoperioden, och varför?', 'Vad var bra och dåligt med att Japan stängde sina gränser?', 'Har du sett träsnitt av Hokusai eller andra konstnärer?', 'Varför tror du att så många kunde läsa i Japan redan då?'])
fd(224, 'edo-periodens-samhalle', 'Edo-periodens samhälle', '{江戸時代|えどじだい}の{社会|しゃかい}',
   'Lär dig hur samhället fungerade i Japan under den långa fredstiden i Edoperioden. Du får veta hur ståndssamhället var ordnat, varför länsfurstarna reste till Edo, hur Japan stängde sina gränser och vilken kultur som växte fram i städerna.',
   '{江戸時代|えどじだい}の{長|なが}い{平和|へいわ}な{時代|じだい}に、{日本|にほん}の{社会|しゃかい}がどのように{成|な}り{立|た}っていたかを{学|まな}びます。{身分制|みぶんせい}{社会|しゃかい}のしくみ、{大名|だいみょう}が{江戸|えど}へ{旅|たび}をした{理由|りゆう}、{日本|にほん}が{国|くに}を{閉|と}ざした{経緯|けいい}、そして{町|まち}で{生|う}まれた{文化|ぶんか}がわかります。',
   'B2', reading, conv, tags=['historia', 'Östasien', 'Japan'])

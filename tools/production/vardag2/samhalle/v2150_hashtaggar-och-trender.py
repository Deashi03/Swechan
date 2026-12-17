import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Dansen som alla gjorde', [
 'En kväll i maj lade en tjej i Göteborg ut ett kort videoklipp. Hon dansade en enkel dans till en ny låt och skrev hashtaggen #vårdans under filmen.',
 'Hon utmanade tre vänner att göra samma dans. De ville gärna delta, och snart filmade de sig själva och lade ut sina egna filmer. Många härmade dansen, men vissa var kreativa och gjorde den på cykel eller i snön.',
 'Efter en vecka hade filmen blivit viral. Utmaningen spred sig till hela Sverige och sedan till andra länder. Hashtaggen trendade i flera dagar, och den blev ett vanligt sökord.',
 'Plötsligt var det trendigt att dansa i köket, på bussen och i skolan. Även föräldrar och farföräldrar var med. Trenden fanns i alla generationer.',
 'Men i juni var det nästan ingen som dansade längre. – Sådana trender är ofta övergående, säger en lärare. Men det var roligt så länge det varade.',
 ], [
  ch('q1', 'detail', 'Vad skrev tjejen under filmen?', ['En hashtagg', 'Sitt telefonnummer', 'En lång text om låten', 'Namnet på sin skola'],
     'Hon dansade en enkel dans till en ny låt och skrev hashtaggen #vårdans under filmen.', '{彼女|かのじょ}は{動画|どうが}の{下|した}に「#vårdans」というハッシュタグを{書|か}きました。'),
  ch('q2', 'usage', 'Vad gjorde de kreativa personerna?', ['De gjorde dansen på ett nytt sätt.', 'De gjorde exakt samma dans.', 'De slutade dansa.', 'De tog bort filmen.'],
     'Många härmade dansen, men vissa var kreativa och gjorde den på cykel eller i snön.', '{創造的|そうぞうてき}な{人|ひと}たちは、{自転車|じてんしゃ}の{上|うえ}や{雪|ゆき}の{中|なか}など、{新|あたら}しいやり{方|かた}で{踊|おど}りました。'),
  tf('q3', 'detail', 'Utmaningen stannade i Göteborg.', False,
     'Utmaningen spred sig till hela Sverige och sedan till andra länder.', 'チャレンジはスウェーデン{中|じゅう}に、そしてほかの{国|くに}にも{広|ひろ}がりました。'),
  tf('q4', 'inference', 'Både unga och gamla dansade.', True,
     'Även föräldrar och farföräldrar var med.', '{親|おや}や{祖父母|そふぼ}も{参加|さんか}しました。'),
  ch('q5', 'usage', 'Vad menar läraren med att trender ofta är övergående?', ['De är populära bara en kort tid.', 'De går över gränsen till andra länder.', 'De är farliga.', 'De kommer att finnas för alltid.'],
     '– Sådana trender är ofta övergående, säger en lärare.', '「övergående」は、{流行|りゅうこう}が{短|みじか}い{間|あいだ}だけで{終|お}わるという{意味|いみ}です。'),
 ])
conv = ('Ni pratar om trender och utmaningar på sociala medier.',
 ['Har du sett en utmaning som blev viral? Vad gick den ut på?', 'Använder du hashtaggar när du lägger ut något?',
  'Vad är trendigt i Japan just nu?', 'Varför tror du att vissa videoklipp sprider sig så snabbt?'])
v2(150, 'hashtaggar-och-trender', 'Hashtaggar och trender', 'ハッシュタグとトレンド',
   'Lär dig berätta om trender och utmaningar på sociala medier och förstå hur något sprider sig på nätet.',
   'SNSのトレンドやチャレンジについて{話|はな}し、ネットで{何|なに}かが{広|ひろ}まるしくみがわかるようになります。',
   'B1', reading, conv, tags=['sociala medier', 'medier', 'internet'])

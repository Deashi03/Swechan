import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Växtens dolda halva', [
 'När vi tittar på en växt ser vi stjälken och bladen. Men under jorden finns en lika viktig del: rötterna. De håller fast växten i marken, tar upp vatten och näring och kan spara mat till senare.',
 'Allt börjar med fröet. Många frön gror inte direkt, även om de har vatten och värme. De har frövila, och väntar tills de har fått en kall vinter. På så sätt gror de på våren, när plantan har en hel sommar på sig att växa.',
 'När fröet gror, växer först en rot ner i jorden. Längst ut sitter rotspetsen, där roten växer och tränger ner mellan jordkornen. Från den stora roten växer sidorötter ut åt sidan. Vissa växter, till exempel gräs, har inte en stor rot i mitten, utan många tunna trådrötter som växer åt alla håll. De håller fast jorden bra, och därför används gräs för att stoppa erosion.',
 'Nära rotspetsen finns tusentals mycket tunna rothår. De gör att rotens yta blir mycket större, och genom dem tar växten in vatten. Med vattnet följer också näringsämnen som kväve, fosfor och kalium. Näringsupptaget går bäst när jorden är fuktig och lagom varm.',
 'Om jorden saknar något av näringsämnena, får växten näringsbrist. Bladen kan då bli gula eller bruna, och växten växer sämre. Vissa växter sparar näring i en rotknöl, en tjock del av roten. Där finns mat som växten kan använda nästa vår, innan den har fått nya blad.'],
 [ch('q1', 'detail', 'Varför gror vissa frön inte direkt?', ['De har frövila', 'De saknar fröskal', 'De har för mycket vatten', 'De är för gamla'],
     'De har frövila, och väntar tills de har fått en kall vinter.', 'それらの{種|たね}は{休眠|きゅうみん}していて、{寒|さむ}い{冬|ふゆ}を{過|す}ごすまで{待|ま}ちます。'),
  ch('q2', 'usage', 'Vilken sorts rötter har gräs?', ['Trådrötter', 'Rotknölar', 'En enda stor rot', 'Inga rötter'],
     'Vissa växter, till exempel gräs, har inte en stor rot i mitten, utan många tunna trådrötter som växer åt alla håll.', '{草|くさ}には{中心|ちゅうしん}の{太|ふと}い{根|ね}がなく、たくさんの{細|ほそ}いひげ{根|ね}があります。'),
  tf('q3', 'detail', 'Genom rothåren tar växten in vatten.', True,
     'De gör att rotens yta blir mycket större, och genom dem tar växten in vatten.', '{根毛|こんもう}によって{根|ね}の{表面積|ひょうめんせき}が{大|おお}きくなり、{植物|しょくぶつ}はそこから{水|みず}を{吸|す}い{上|あ}げます。'),
  ch('q4', 'inference', 'Vad kan man se på en växt som har näringsbrist?', ['Gula eller bruna blad', 'Fler blommor', 'Längre rötter', 'Gröna och stora blad'],
     'Bladen kan då bli gula eller bruna, och växten växer sämre.', '{葉|は}が{黄色|きいろ}や{茶色|ちゃいろ}になり、よく{育|そだ}たなくなります。'),
  tf('q5', 'detail', 'I en rotknöl sparar växten näring.', True,
     'Vissa växter sparar näring i en rotknöl, en tjock del av roten.', '{塊根|かいこん}という{根|ね}の{太|ふと}い{部分|ぶぶん}に{養分|ようぶん}をためる{植物|しょくぶつ}があります。')])
conv = ('Ni pratar om växter och om att odla.',
 ['Har du odlat något i en kruka eller en trädgård?', 'Vilka växter i Japan äter man rötterna av?',
  'Hur ser man att en växt inte mår bra?', 'Varför tror du att rötterna ofta glöms bort när man tänker på växter?'])
fd(506, 'rotter-och-naringsupptag', 'Rötter och näringsupptag', '{根|ね}と{養分|ようぶん}の{吸収|きゅうしゅう}',
   'Lär dig beskriva hur rötterna växer, hur de tar upp vatten och näring och vad som händer när en växt saknar näring.',
   '{根|ね}がどう{伸|の}びるか、どうやって{水|みず}や{養分|ようぶん}を{吸収|きゅうしゅう}するか、そして{植物|しょくぶつ}に{養分|ようぶん}が{足|た}りないと{何|なに}が{起|お}きるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['botanik', 'växter'])

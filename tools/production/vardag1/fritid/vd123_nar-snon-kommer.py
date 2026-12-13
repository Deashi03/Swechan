import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.töa.1', examples=[{'sv': 'Det töade i natt, och nu är gatorna blöta.', 'ja': '{昨夜|さくや}{雪|ゆき}が{解|と}けて、{今|いま}は{道|みち}がぬれています。'}])
reading = ('Den första snön', [
 'I november vaknar Yuki i Uppsala och ser att det har snöat. Hela gården är vit av nysnö. Det är hennes första vinter i Sverige, och hon springer ut för att känna snöflingorna i ansiktet.',
 'Grannen Per skottar snö framför huset. – Det här är riktig kramsnö, säger han. Bygg en snögubbe! Yuki och Pers barn bygger en stor snögubbe med en morot som näsa.',
 'Vid vägen har vinden gjort höga snödrivor. Snöplogen kör förbi och tar bort snön från gatan. – Nu är det vinterväder på riktigt, säger Per.',
 'Men två dagar senare blir det varmare. Det töar, och snön börjar smälta. Gatorna blir blöta och grå, och på eftermiddagen faller regn från en grå himmel. Snögubben ser trött ut.',
 'På natten blir det kallt igen. Vattnet på gatorna fryser till is. – Akta dig, det är halt! ropar Per på morgonen. Yuki går mycket långsamt. Hon har lärt sig att is på gatorna är en stor del av den svenska vintern.'],
 [ch('q1', 'detail', 'Hur såg gården ut när Yuki vaknade?', ['Den var vit av nysnö', 'Den var blöt och grå', 'Den var grön', 'Den var full av vattenpölar'],
     'Hela gården är vit av nysnö.', '{庭|にわ}は{新雪|しんせつ}で{真|ま}っ{白|しろ}でした。'),
  ch('q2', 'inference', 'Varför var det lätt att bygga en snögubbe?', ['Det var kramsnö', 'Det var mycket kallt', 'Snöplogen hjälpte till', 'Det var halt'],
     '– Det här är riktig kramsnö, säger han.', '{丸|まる}めやすい、しっとりした{雪|ゆき}だったからです。'),
  ch('q3', 'usage', 'Vad händer när det töar?', ['Snön och isen börjar smälta', 'Det börjar snöa mycket', 'Vägarna blir torra och kalla', 'Vinden gör snödrivor'],
     'Det töar, och snön börjar smälta.', '{気温|きおん}が{上|あ}がって、{雪|ゆき}や{氷|こおり}が{解|と}け{始|はじ}めます。'),
  tf('q4', 'detail', 'Det regnade på eftermiddagen.', True,
     'Gatorna blir blöta och grå, och på eftermiddagen faller regn från en grå himmel.', '{午後|ごご}、{灰色|はいいろ}の{空|そら}から{雨|あめ}が{降|ふ}りました。'),
  tf('q5', 'inference', 'Det var halt eftersom vattnet på gatorna hade frusit.', True,
     'Vattnet på gatorna fryser till is.', '{道|みち}の{水|みず}が{夜|よる}に{凍|こお}って{氷|こおり}になったので、すべりやすくなりました。')])
conv = ('Ni pratar om snö och om vintern.',
 ['Vad tycker du om snö?', 'Har du byggt en snögubbe någon gång?', 'Har du någon gång skottat snö? Hur var det?', 'Hur gör man för att inte ramla när det är halt?'])
vd(123, 'nar-snon-kommer', 'När snön kommer', '{雪|ゆき}が{降|ふ}ると',
   'Lär dig att prata om snö i olika former, om vad man gör när det har snöat och om vad som händer när det blir varmare igen.',
   'いろいろな{雪|ゆき}の{言|い}い{方|かた}、{雪|ゆき}が{降|ふ}ったあとにすること、そしてまた{暖|あたた}かくなったときに{起|お}こることについて{話|はな}せるようになります。',
   'A2', reading, conv, tags=['natur', 'väder'])

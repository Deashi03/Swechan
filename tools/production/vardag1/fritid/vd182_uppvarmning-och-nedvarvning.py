import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.idrott.1', defSv='Träning och tävlingar där man rör på kroppen, ofta med regler, till exempel fotboll, löpning eller skidor.',
    defJa='{体|からだ}を{動|うご}かすトレーニングや{競技|きょうぎ}で、{多|おお}くの{場合|ばあい}ルールがあるもの。サッカー、ランニング、スキーなど。')
fix('s.sport.1', defSv='Träning och tävlingar där man rör på kroppen och följer regler.',
    defJa='ルールに{従|したが}って{体|からだ}を{動|うご}かす、トレーニングや{競技|きょうぎ}。')
fix('s.sport.2', defSv='Nyheter om sport i tv, radio och tidningar.',
    defJa='テレビ、ラジオ、{新聞|しんぶん}のスポーツのニュース。')
fix('s.mjuka-upp.1', examples=[{'sv': 'Ett tack kan mjuka upp ett kort svar.',
    'ja': '「ありがとう」の{一言|ひとこと}で、{短|みじか}い{返事|へんじ}を{和|やわ}らげることができます。'}])
reading = ('Kenjis första pass', [
 'Kenji är fyrtiotvå år och har inte hållit på med någon idrott sedan skolan. Han tittar gärna på sport på tv, men nu vill han själv röra på sig. I januari börjar han träna två kvällar i veckan. Den första kvällen möter han tränaren Sara.',
 '– Vi börjar alltid med uppvärmning, säger Sara. Kenji ler. När Kenji var barn i Japan gjorde han rajio taiso på sommarlovet, korta övningar till musik från radion. Det var också ett sätt att värma upp kroppen.',
 'Den första övningen är enkel. De joggar på stället och höjer pulsen lite i taget. Efter några minuter blir kroppen varm och Kenji börjar svettas. Sedan ska de mjuka upp axlar, rygg och knän med lugna rörelser.',
 '– Öka tempot lite i taget, säger Sara. En bra uppvärmning gör kroppen klar för träningen och kan hjälpa till att förebygga skador. Musklerna blir varma och mjuka, och man blir mer koncentrerad.',
 'I slutet av passet är det dags för nedvarvning. De går lugnt runt i rummet en stund. – Det är lika viktigt att varva ner som att värma upp, säger Sara. Kenji känner sig trött men glad när han går hem.'],
 [ch('q1', 'detail', 'Vad tittar Kenji gärna på i tv?', ['Sport', 'Nyheter om Japan', 'Filmer om Sverige', 'Dans till musik'],
     'Han tittar gärna på sport på tv, men nu vill han själv röra på sig.', 'テレビでスポーツを{見|み}るのが{好|す}きです。'),
  ch('q2', 'detail', 'Vad var rajio taiso?', ['Övningar till musik från radion', 'En sport med boll', 'Nyheter om sport i radion', 'En sorts nedvarvning'],
     'När Kenji var barn i Japan gjorde han rajio taiso på sommarlovet, korta övningar till musik från radion.', 'ラジオの{音楽|おんがく}に{合|あ}わせてする{短|みじか}い{体操|たいそう}です。'),
  ch('q3', 'inference', 'Varför börjar Kenji svettas?', ['Kroppen blir varm av övningen', 'Rummet är för varmt', 'Han är nervös', 'Han dricker kaffe'],
     'Efter några minuter blir kroppen varm och Kenji börjar svettas.', 'その{場|ば}でのジョギングで{体|からだ}が{温|あたた}まったからです。'),
  tf('q4', 'detail', 'Sara säger att man ska öka tempot snabbt i början.', False,
     '– Öka tempot lite i taget, säger Sara.', 'サラは「{少|すこ}しずつペースを{上|あ}げて」と{言|い}っています。'),
  tf('q5', 'usage', 'När man varvar ner i slutet av ett pass, rör man sig lugnare.', True,
     'De går lugnt runt i rummet en stund.', 'クールダウンでは、ゆっくり{歩|ある}いて{体|からだ}を{落|お}ち{着|つ}かせます。')])
conv = ('Ni pratar om hur ni brukar börja och avsluta träning eller annan motion.',
 ['Håller du på med någon idrott, eller har du gjort det tidigare?', 'Hur brukar du värma upp, och hur länge?',
  'Har du gjort rajio taiso eller andra övningar till musik som barn?', 'Brukar du varva ner efter träningen, eller går du direkt hem?'])
vd(182, 'uppvarmning-och-nedvarvning', 'Uppvärmning och nedvarvning', 'ウォーミングアップとクールダウン',
   'Lär dig att berätta hur man börjar och avslutar ett träningspass, och varför det är bra för kroppen.',
   'トレーニングの{始|はじ}め{方|かた}と{終|お}わり{方|かた}、そしてそれがなぜ{体|からだ}によいのかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'träning'])

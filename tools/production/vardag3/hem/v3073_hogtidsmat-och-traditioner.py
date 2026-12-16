import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.midsommarafton.1', defSv='Fredagen mellan den 19 och den 25 juni, då svenskar firar midsommar.',
    defJa='スウェーデン{人|じん}が{夏至祭|げしさい}を{祝|いわ}う、6{月|がつ}19{日|にち}から25{日|にち}までの{間|あいだ}の{金曜日|きんようび}。')
reading = ('Ett år av högtider', [
 'Yuki har bott i Sverige i ett år. Hon har firat alla stora högtider med sin kollega Karin och hennes familj, och varje högtid har sin egen mat.',
 'I december var det lucia. Tidigt på morgonen kom barn med ljus och sjöng, och alla åt lussekatter och drack glögg. Barnen bakade pepparkakor.',
 'På julafton åt Yuki julbord hos Karins familj: skinka, sill, köttbullar och mycket mer. Till efterrätt fanns julgröt. Yuki hittade mandeln och fick önska något.',
 'På påsk fick barnen påskägg med godis. På midsommarafton åt de sill och färskpotatis med dill, och jordgubbar till efterrätt.',
 'När Karins son tog studenten firade de på en restaurang. Servitören bar in en stor smörgåstårta, och alla klappade händerna.',
 '– Svenska högtider är inte så högtidliga, säger Yuki. Det handlar mest om god mat och att vara tillsammans.'],
 [ch('q1', 'detail', 'Vad åt man på lucia?', ['Lussekatter', 'Julgröt', 'Smörgåstårta', 'Påskägg'],
     'Tidigt på morgonen kom barn med ljus och sjöng, och alla åt lussekatter och drack glögg.', 'ルシア{祭|さい}には、みんなでサフランパンを{食|た}べ、グロッグを{飲|の}みました。'),
  ch('q2', 'inference', 'Varför fick Yuki önska något på julafton?', ['Hon hittade mandeln i julgröten.', 'Hon bakade pepparkakor.', 'Hon var Lucia.', 'Hon åt mest sill.'],
     'Yuki hittade mandeln och fick önska något.', 'クリスマスのおかゆに{隠|かく}されたアーモンドを{見|み}つけた{人|ひと}は、{願|ねが}い{事|ごと}ができるからです。'),
  tf('q3', 'detail', 'På midsommarafton åt de färskpotatis med dill.', True,
     'På midsommarafton åt de sill och färskpotatis med dill, och jordgubbar till efterrätt.', '{夏至祭|げしさい}イブには、ニシンと{新|しん}じゃがのディル{添|ぞ}えを{食|た}べました。'),
  ch('q4', 'usage', 'Vad gör en servitör?', ['Serverar mat på en restaurang', 'Bakar pepparkakor hemma', 'Sjunger på lucia', 'Lagar julbord hemma'],
     'Servitören bar in en stor smörgåstårta, och alla klappade händerna.', 'ウェイターはレストランで{注文|ちゅうもん}を{受|う}けて、{料理|りょうり}を{運|はこ}ぶ{人|ひと}です。'),
  tf('q5', 'inference', 'Yuki tycker att svenska högtider mest handlar om allvarliga ceremonier.', False,
     'Det handlar mest om god mat och att vara tillsammans.', 'ユキは、スウェーデンの{祝祭日|しゅくさいじつ}はおいしい{食|た}べ{物|もの}とみんなでいることが{中心|ちゅうしん}だと{言|い}っています。')])
conv = ('Ni pratar om högtider och traditionell mat: svensk jul, lucia, påsk och midsommar, och japanska högtider som nyår och vad man äter då.',
 ['Vilken svensk högtid vill du helst fira? Varför?', 'Vad äter man på nyår i Japan?', 'Jämför julen i Sverige och i Japan.', 'Vilken högtidsmat tycker du bäst om?'])
v3(73, 'hogtidsmat-och-traditioner', 'Högtidsmat och traditioner', '{祝祭日|しゅくさいじつ}の{料理|りょうり}と{伝統|でんとう}',
   'Du lär dig vad svenskar äter och dricker vid årets högtider, från lucia och jul till påsk, midsommar och studenten.',
   'スウェーデンの{一年|いちねん}の{祝祭日|しゅくさいじつ}に{何|なに}を{食|た}べ、{何|なに}を{飲|の}むかを{学|まな}びます。ルシア{祭|さい}やクリスマスから、イースター、{夏至祭|げしさい}、{高校|こうこう}の{卒業祝|そつぎょういわ}いまでです。',
   'B1', reading, conv, tags=['mat'],
   factSources=[{'text': 'Lucia firas den 13 december.', 'source': 'Nordiska museet, ”Lucia”', 'checked': '2026-11-28', 'recheck': 'aldrig'}, {'text': 'Midsommarafton är alltid fredagen mellan den 19 och den 25 juni.', 'source': 'Lag (1989:253) om allmänna helgdagar (midsommardagen är lördagen mellan den 20 och den 26 juni)', 'checked': '2026-11-28', 'recheck': 'aldrig'}])

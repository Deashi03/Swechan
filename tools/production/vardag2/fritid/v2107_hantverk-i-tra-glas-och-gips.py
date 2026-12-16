import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.tälja.1', usageNote={'sv': 'Att tälja är populärt på fritiden i Sverige. Man täljer oftast i färskt trä, som är mjukare.',
    'ja': 'スウェーデンでは、ナイフで{木|き}を{削|けず}るのは{人気|にんき}のある{趣味|しゅみ}です。やわらかい{生木|なまき}を{削|けず}ることが{多|おお}いです。'})

reading = ('En vecka med händerna', [
 'Hiroshi går en sommarkurs i hantverk. Varje dag får gruppen prova ett nytt material. Den första dagen är det trä. Läraren Ingrid visar hur man täljer med en täljkniv. – Kniven måste vara vass, säger hon. En slö kniv är farligare, eftersom man måste trycka hårdare.',
 'Hiroshi täljer en smörkniv av en färsk gren. Sedan visar Ingrid hur man snidar ett mönster i en bit trä. Träsnideri har en lång tradition i Sverige. Till sist får alla måla en liten dalahäst, röd med blommor.',
 'Den andra dagen besöker gruppen en glasblåsare. Han tar upp lite varmt glas på ett långt rör och blåser i det. Glasblåsningen går fort, och snart står det en blå vas på bordet. – Det här glaset är kristall, säger han och håller upp ett tungt glas mot ljuset. Det skiner som is.',
 'Den tredje dagen gör de skulpturer i lera. Läraren visar en avgjutning: hon gör en form runt en liten skulptur och häller gips i den. När gipset är hårt får hon en vit kopia.',
 'På kvällen packar Hiroshi sina saker: en smörkniv, en dalahäst och ett litet huvud av gips. – Allt har jag gjort själv, säger han stolt.',
 ], [
  ch('q1', 'usage', 'Varför är en slö kniv farligare än en vass?', ['Man måste trycka hårdare', 'Den är tyngre', 'Den är längre', 'Den går lätt sönder'],
     'En slö kniv är farligare, eftersom man måste trycka hårdare.', '{切|き}れないナイフは{強|つよ}く{押|お}さなければならないので、かえって{危|あぶ}ないです。'),
  ch('q2', 'detail', 'Hur formar glasblåsaren glaset?', ['Han blåser i ett långt rör', 'Han snidar det med en kniv', 'Han häller det i en form av gips', 'Han slår på det med en hammare'],
     'Han tar upp lite varmt glas på ett långt rör och blåser i det.', '{熱|あつ}いガラスを{長|なが}い{管|くだ}の{先|さき}に{取|と}り、{息|いき}を{吹|ふ}き{込|こ}みます。'),
  ch('q3', 'detail', 'Vad gör de den tredje dagen?', ['Skulpturer i lera', 'Dalahästar', 'Glas', 'Smörknivar'],
     'Den tredje dagen gör de skulpturer i lera.', '{三日目|みっかめ}は{粘土|ねんど}で{彫刻|ちょうこく}を{作|つく}ります。'),
  tf('q4', 'detail', 'Kristallglaset är lätt och tunt.', False,
     '– Det här glaset är kristall, säger han och håller upp ett tungt glas mot ljuset.', 'クリスタルガラスは{重|おも}いです。'),
  tf('q5', 'inference', 'Hiroshi är nöjd med det han har gjort.', True,
     '– Allt har jag gjort själv, säger han stolt.', 'ヒロシは{全部|ぜんぶ}{自分|じぶん}で{作|つく}ったと、{誇|ほこ}らしげに{言|い}います。'),
 ])
conv = ('Ni pratar om hantverk och om att göra saker själv.',
 ['Har du täljt, snidat eller gjort något annat med händerna?', 'Vilka hantverk är kända i Japan?', 'Har du sett en glasblåsare arbeta?', 'Vilket material skulle du helst vilja arbeta med: trä, glas eller lera?'])
v2(107, 'hantverk-i-tra-glas-och-gips', 'Hantverk i trä, glas och gips', '{木|き}・ガラス・{石膏|せっこう}の{手仕事|てしごと}',
   'Lär dig berätta om olika hantverk, vilka verktyg och material man använder och hur man gör enkla saker själv.',
   'さまざまな{手仕事|てしごと}について、どんな{道具|どうぐ}や{材料|ざいりょう}を{使|つか}うか、{簡単|かんたん}なものを{自分|じぶん}でどう{作|つく}るかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'hantverk'])

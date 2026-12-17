import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Sitter den bra?', [
 'Erik ska köpa en ny kavaj till jobbet. Han vill ha en bra passform, men det är svårt att hitta.',
 'Den första kavajen är slimmad. Den sitter åt när han knäpper den, och den stramar över ryggen när han lyfter armarna. ”Jag har ingen rörelsefrihet”, säger han. ”Ta en storlek större”, säger försäljaren.',
 'Den andra är för stor. Den glappar vid halsen och hänger löst vid magen. ”Den ser säckig ut”, säger Aiko.',
 'Mia provar också. Hon gillar oversize tröjor som sitter löst, men Aiko tycker om figurnära och åtsittande kläder.',
 '”Tajt eller löst, det är en fråga om stil”, säger försäljaren.',
 'Till sist hittar Erik en kavaj i rätt storlek. ”Den sitter som gjuten!” säger Aiko.'],
 [ch('q1', 'detail', 'Vad är problemet med den första kavajen?', ['Den sitter åt och stramar.', 'Den är för stor.', 'Den har fel färg.', 'Den är för dyr.'],
     'Den sitter åt när han knäpper den, och den stramar över ryggen när han lyfter armarna.', '{最初|さいしょ}のジャケットはボタンを{留|と}めるときつく、{腕|うで}を{上|あ}げると{背中|せなか}がつっぱります。'),
  ch('q2', 'usage', 'Vad betyder det att den andra kavajen ser säckig ut?', ['Den är för stor och har ingen form.', 'Den är för tajt.', 'Den är slimmad.', 'Den följer kroppens form.'],
     '”Den ser säckig ut”, säger Aiko.', '「säckig」は、{大|おお}きすぎて{形|かたち}がなく、だぶだぶに{見|み}えるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Mia gillar kläder som sitter löst.', True,
     'Hon gillar oversize tröjor som sitter löst, men Aiko tycker om figurnära och åtsittande kläder.', 'ミアはゆったりしたオーバーサイズのセーターが{好|す}きです。'),
  ch('q4', 'detail', 'Vad tycker Aiko om?', ['Figurnära och åtsittande kläder', 'Oversize tröjor', 'Säckiga kläder', 'Kavajer'],
     'Hon gillar oversize tröjor som sitter löst, men Aiko tycker om figurnära och åtsittande kläder.', 'アイコは{体|からだ}の{線|せん}に{沿|そ}った、ぴったりした{服|ふく}が{好|す}きです。'),
  tf('q5', 'inference', 'Erik hittar en kavaj som passar perfekt.', True,
     '”Den sitter som gjuten!” säger Aiko.', '「sitta som gjuten」は、{服|ふく}が{完璧|かんぺき}に{合|あ}っているという{意味|いみ}です。')])
conv = ('Ni pratar om hur kläder sitter: tajt eller löst, passform och vad som känns skönt.',
 ['Tycker du om kläder som sitter tajt eller löst?', 'Har du köpt något som inte satt bra?', 'Vad är viktigast för dig: att ett plagg är snyggt eller skönt?', 'Är oversize kläder populära i Japan?'])
v4(154, 'plagg-som-sitter-lost-eller-tajt', 'Plagg som sitter löst eller tajt', 'ゆったりした{服|ふく}とぴったりした{服|ふく}',
   'Lär dig beskriva hur ett plagg sitter på kroppen, om det är för trångt eller för stort, och säga vad du tycker om passformen.',
   '{服|ふく}が{体|からだ}にどう{合|あ}っているか、きつすぎるか{大|おお}きすぎるかを{説明|せつめい}し、フィット{感|かん}について{意見|いけん}を{言|い}えるようになります。',
   'B1', reading, conv, tags=['kläder'])

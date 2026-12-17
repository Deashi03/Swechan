import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ord mot ord', [
 'I många brottmål står det ord mot ord. Målsäganden berättar en sak, och den tilltalade berättar något annat. Då letar domstolen efter stödbevisning, alltså bevis som stärker en av berättelserna. Det kan vara ett sms som skickades samma kväll, eller en person som såg att målsäganden var ledsen efteråt.',
 'Ofta finns det också teknisk bevisning, till exempel dna-spår, fingeravtryck eller film från en kamera. Den kan vara mycket stark, men den visar sällan allt. Ett fingeravtryck på en dörr visar att någon har rört dörren, men inte när det hände.',
 'Om någon har blivit skadad kan polisen be en läkare skriva ett rättsintyg. Läkaren undersöker skadorna och skriver om de passar ihop med det som personen har berättat. Ibland kallas också en sakkunnig till rättegången, till exempel en forskare som kan förklara något svårt. Till sist gör domstolen en samlad bedömning. Inget enskilt bevis behöver räcka, men allt tillsammans ska peka åt samma håll.',
 'Bevis är viktiga även när två parter är oense om ett avtal. I Sverige råder avtalsfrihet. Människor och företag får själva bestämma om de vill ingå avtal, med vem och om vad. Men lagen sätter vissa gränser, till exempel för att skydda konsumenter.',
 'Enligt avtalslagen börjar ett avtal ofta med ett anbud. Om Per skriver till Sofia att hon får köpa hans båt för 20 000 kronor, är det ett anbud. Om Sofia svarar ja i tid är det en accept, och då är avtalet klart. Ett muntligt avtal gäller i regel lika mycket som ett skriftligt. Problemet är att det kan vara svårt att visa vad man har sagt. Därför är det klokt att skriva ner viktiga avtal, eller åtminstone skicka ett sms.'],
 [ch('q1', 'detail', 'Vad visar ett fingeravtryck på en dörr, enligt texten?', ['Att någon har rört dörren', 'När någon rörde dörren', 'Vem som öppnade dörren sist', 'Att ett brott har hänt'],
     'Ett fingeravtryck på en dörr visar att någon har rört dörren, men inte när det hände.', 'ドアの{指紋|しもん}は、{誰|だれ}かがドアに{触|さわ}ったことを{示|しめ}しますが、それがいつかは{示|しめ}しません。'),
  tf('q2', 'detail', 'Ett muntligt avtal gäller inte i Sverige.', False,
     'Ett muntligt avtal gäller i regel lika mycket som ett skriftligt.', '{口頭|こうとう}の{契約|けいやく}も、ふつうは{書面|しょめん}の{契約|けいやく}と{同|おな}じように{有効|ゆうこう}です。'),
  ch('q3', 'usage', 'Sofia svarar ja på Pers erbjudande. Vad kallas hennes svar?', ['En accept', 'Ett anbud', 'Ett rättsintyg', 'En samlad bedömning'],
     'Om Sofia svarar ja i tid är det en accept, och då är avtalet klart.', '{期限内|きげんない}に「はい」と{答|こた}えることを「accept（{承諾|しょうだく}）」と{言|い}います。'),
  ch('q4', 'inference', 'Vad kan ett sms vara i ett mål där det står ord mot ord?', ['Stödbevisning', 'Teknisk bevisning', 'Ett rättsintyg', 'En accept'],
     'Det kan vara ett sms som skickades samma kväll, eller en person som såg att målsäganden var ledsen efteråt.', 'その{晩|ばん}に{送|おく}られたメッセージは、{話|はなし}を{裏付|うらづ}ける{補強証拠|ほきょうしょうこ}になり{得|え}ます。'),
  tf('q5', 'inference', 'Domstolen kan döma någon även om inget enskilt bevis räcker.', True,
     'Inget enskilt bevis behöver räcka, men allt tillsammans ska peka åt samma håll.', '{一|ひと}つの{証拠|しょうこ}だけで{十分|じゅうぶん}である{必要|ひつよう}はなく、すべてを{合|あ}わせて{同|おな}じ{方向|ほうこう}を{指|さ}していればよいのです。')])
conv = ('Ni pratar om bevis och om avtal i vardagen.',
 ['Har du någon gång gjort ett muntligt avtal? Hur gick det?', 'Vilken sorts bevis tycker du är starkast i en rättegång?',
  'Är det bra att det råder avtalsfrihet, eller borde lagen bestämma mer?', 'Hur gör man när man köper något begagnat av en privatperson i Japan?'])
fd(167, 'bevisning-och-avtal', 'Bevisning och avtal', '{証拠|しょうこ}と{契約|けいやく}',
   'Lär dig förstå hur en domstol väger ihop olika bevis och hur ett avtal blir till, och varför det är klokt att kunna visa vad man har kommit överens om.',
   '{裁判所|さいばんしょ}がさまざまな{証拠|しょうこ}をどのように{総合|そうごう}して{判断|はんだん}するか、{契約|けいやく}がどのように{成立|せいりつ}するかを{理解|りかい}し、{約束|やくそく}した{内容|ないよう}を{示|しめ}せることがなぜ{大切|たいせつ}かがわかるようになります。',
   'C1', reading, conv, tags=['samhälle', 'juridik'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.pollenanalys.1', explanation={'sv': 'Pollen är mycket små, men de är hårda och kan bevaras länge i blöt jord, till exempel på botten av en gammal sjö. Varje växt har pollen med sin egen form. I ett mikroskop kan man räkna pollen från olika träd, gräs, korn och vete. På så sätt ser man hur landskapet förändrades, till exempel när människor började odla.',
    'ja': '{花粉|かふん}はとても{小|ちい}さいですが{硬|かた}く、たとえば{古|ふる}い{湖|みずうみ}の{底|そこ}のような{湿|しめ}った{土|つち}の{中|なか}で{長|なが}く{残|のこ}ります。{植物|しょくぶつ}ごとに{花粉|かふん}の{形|かたち}が{違|ちが}うので、{顕微鏡|けんびきょう}で{木|き}、{草|くさ}、{穀物|こくもつ}の{花粉|かふん}を{数|かぞ}えることができます。そうすると、たとえば{人|ひと}が{農業|のうぎょう}を{始|はじ}めたときに、{景色|けしき}がどう{変|か}わったかがわかります。'})
reading = ('I laboratoriet', [
 'När fältarbetet är slut börjar nästa del av arbetet. Arkeologerna har grävt ut lämningarna av en gård från järnåldern: spår av ett långhus, en grav och en gammal sjö. Prover och fynd skickas till ett laboratorium. – Mycket av det vi vet om tiden innan människor kunde skriva kommer faktiskt härifrån, säger osteologen Maria.',
 'Maria undersöker skelettet från graven. Hon ser att det var en kvinna på omkring fyrtio år. Röntgen visar att hon bröt armen som barn. Sedan tar Maria ett prov från en tand för DNA-analys. Hon har handskar och mask, eftersom man lätt kan kontaminera provet med sitt eget DNA.',
 'Laboratoriet gör också en isotopanalys av tanden. Den kan säga något om vad kvinnan åt och var hon växte upp. Svaret är spännande: hon växte troligen upp långt från gården. Kanske gifte hon sig och flyttade dit som ung.',
 'I ett annat rum analyserar Johan jord. Arkeologerna tog jord från varje lager när de grävde. Johan letar efter förkolnade frön och andra makrofossil. Han hittar mest korn, och det visar vad människorna på gården odlade. I jorden från den gamla sjön finns också pollen. En pollenanalys visar vilka växter som fanns runt gården. När pollen från träd minskar och pollen från gräs och korn ökar, vet man att människorna har börjat odla mer.',
 'Till sist ser forskarna på den materiella kulturen: krukor, redskap och smycken från gården. Ett smycke av glas från södra Europa vittnar om att familjen hade kontakt med andra länder. Tillsammans ger fynden och analyserna en bild av livet på gården för länge sedan.',
 ], [
  ch('q1', 'detail', 'Vad kunde man se om kvinnan med röntgen?', ['Att hon bröt armen som barn', 'Att hon var mycket ung', 'Att hon åt mycket fisk', 'Att hon växte upp på gården'],
     'Röntgen visar att hon bröt armen som barn.', 'レントゲンで、{子|こ}どものころに{腕|うで}を{折|お}ったことがわかりました。', correct=3),
  ch('q2', 'inference', 'Varför har Maria handskar och mask?', ['För att hon inte ska kontaminera provet', 'För att det är kallt i rummet', 'För att benen är giftiga', 'För att hon är förkyld'],
     'Hon har handskar och mask, eftersom man lätt kan kontaminera provet med sitt eget DNA.', '{自分|じぶん}のDNAでサンプルを{汚染|おせん}しないためです。', correct=1),
  ch('q3', 'usage', 'Vad kan en isotopanalys säga något om?', ['Vad kvinnan åt och var hon växte upp', 'Vad kvinnan hette', 'Vilken färg hennes kläder hade', 'Hur gammalt huset var'],
     'Den kan säga något om vad kvinnan åt och var hon växte upp.', '{何|なに}を{食|た}べていたか、どこで{育|そだ}ったかがわかります。', correct=3),
  tf('q4', 'detail', 'Johan letar efter förkolnade frön i jorden.', True,
     'Johan letar efter förkolnade frön och andra makrofossil.', 'ヨハンは{炭化|たんか}した{種|たね}などを{探|さが}しています。'),
  tf('q5', 'inference', 'Glassmycket visar att familjen bara hade kontakt med sina grannar.', False,
     'Ett smycke av glas från södra Europa vittnar om att familjen hade kontakt med andra länder.', '{南|みなみ}ヨーロッパのガラスの{装飾品|そうしょくひん}は、{家族|かぞく}が{外国|がいこく}と{交流|こうりゅう}していたことを{物語|ものがた}っています。'),
 ])
conv = ('Ni pratar om hur forskare i ett laboratorium kan berätta om människor som levde för länge sedan.',
 ['Vilken av analyserna i texten tycker du är mest spännande? Varför?', 'Vad skulle du vilja veta om en människa som levde för tusen år sedan?', 'Vad tror du att din egen materiella kultur kommer att vittna om i framtiden?', 'Är det rätt att undersöka skelett från gamla gravar? Varför eller varför inte?'])
fd(204, 'laboratorieanalyser', 'Laboratorieanalyser', '{研究室|けんきゅうしつ}での{分析|ぶんせき}',
   'Lär dig hur arkeologer använder laboratoriet för att förstå människor som levde förr. Du kan förklara vad olika analyser av ben, jord och växter kan visa, och hur fynd tillsammans ger en bild av livet för länge sedan.',
   '{考古学者|こうこがくしゃ}が{研究室|けんきゅうしつ}を{使|つか}って、{昔|むかし}の{人々|ひとびと}をどのように{理解|りかい}するかを{学|まな}びます。{骨|ほね}、{土|つち}、{植物|しょくぶつ}のさまざまな{分析|ぶんせき}で{何|なに}がわかるか、そして{発見物|はっけんぶつ}を{合|あ}わせると{昔|むかし}の{暮|く}らしがどう{見|み}えてくるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['arkeologi', 'metod', 'naturvetenskap'])

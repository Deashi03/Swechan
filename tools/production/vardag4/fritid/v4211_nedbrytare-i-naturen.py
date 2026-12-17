import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Exkursion i september', [
 'I september ordnar naturföreningen en exkursion till skogen utanför Umeå. Det är mitt i svampsäsongen, och många har tagit med sig korgar. Ledaren Per vill ändå visa något annat än matsvampar: svampar som bryter ner död ved.',
 'Vid en gammal björk stannar gruppen. På stammen sitter flera stora tickor som ser ut som hyllor. – Det är rötsvampar, säger Per. Svampen växer inne i träet, och rötan gör det mjukt. Ida trycker på stammen. Den är så murken att den nästan går sönder.',
 '– Utan rötsvamparna skulle skogen bli full av döda träd, förklarar Per. Svamparna bryter ner träet, och näringen går tillbaka till jorden. Där kan nya växter ta upp den.',
 'På vägen tillbaka går de över en äng. Ida plockar en prästkrage och tittar på den med lupp. – Det som ser ut som en blomma är en blomkorg, säger Per. Den består av många små blommor. Han visar också ett gräs, där blomställningen sitter högst upp.',
 'Hemma lägger Ida prästkragen mellan två tidningar och ställer tunga böcker ovanpå. Hon ska pressa den i två veckor. Sedan sätter hon den i sitt herbarium, tillsammans med namnet, platsen och datumet.',
 ],
 [
  ch('q1', 'detail', 'Vad vill Per visa på exkursionen?', ['Svampar som bryter ner död ved', 'Svampar som man kan äta', 'Fåglar i skogen', 'Blommor som är giftiga'],
     'Ledaren Per vill ändå visa något annat än matsvampar: svampar som bryter ner död ved.', 'ペールは{食用|しょくよう}きのこではなく、{枯|か}れた{木|き}を{分解|ぶんかい}するきのこを{見|み}せたいと{思|おも}っています。'),
  ch('q2', 'usage', 'Vad betyder det att björken är ”murken”?', ['Träet är mjukt och går lätt sönder', 'Trädet är mycket högt', 'Trädet har många löv', 'Trädet är nyss fällt'],
     'Den är så murken att den nästan går sönder.', '「murken」は{木|き}が{朽|く}ちてやわらかくなり、すぐに{壊|こわ}れる{状態|じょうたい}のことです。'),
  tf('q3', 'inference', 'Rötsvamparna är viktiga för att nya växter ska kunna växa i skogen.', True,
     'Svamparna bryter ner träet, och näringen går tillbaka till jorden.', 'きのこが{木|き}を{分解|ぶんかい}すると、{栄養|えいよう}が{土|つち}に{戻|もど}り、{新|あたら}しい{植物|しょくぶつ}がそれを{吸収|きゅうしゅう}できます。'),
  tf('q4', 'detail', 'En prästkrage är en enda stor blomma.', False,
     'Den består av många små blommor.', 'フランスギクの「{花|はな}」は、{実|じつ}は{小|ちい}さな{花|はな}がたくさん{集|あつ}まった{頭状花序|とうじょうかじょ}です。'),
  ch('q5', 'detail', 'Hur länge ska Ida pressa blomman?', ['I två veckor', 'I två dagar', 'I en månad', 'En natt'],
     'Hon ska pressa den i två veckor.', '{二週間|にしゅうかん}、{押|お}し{花|ばな}にします。'),
 ])
conv = ('Ni pratar om att vara ute i naturen på hösten.',
 ['Har du plockat svamp under svampsäsongen?', 'Har du sett tickor eller murkna träd i skogen?', 'Har du pressat blommor någon gång?', 'Vad skulle du vilja lära dig på en exkursion?'])
fs = [{'text': 'Tickor är fleråriga eller ettåriga vedsvampar; de flesta är rötsvampar.', 'source': 'Nationalencyklopedin, ”tickor”', 'checked': '2026-12-03', 'recheck': 'aldrig'}, ('Prästkragen hör till de korgblommiga växterna: det som ser ut som en blomma är en blomkorg med många små blommor.', 'Nationalencyklopedin, ”korgblommiga”', 'aldrig')]
v4(211, 'nedbrytare-i-naturen', 'Exkursion i skog och äng', '{森|もり}と{草原|そうげん}の{野外観察会|やがいかんさつかい}',
   'Lär dig berätta om en utflykt i naturen: hur svampar gör döda träd mjuka och vad som händer med dem, hur en blomma är byggd och hur man sparar växter man har plockat.',
   '{自然|しぜん}の{中|なか}への{外出|がいしゅつ}について{話|はな}せるようになります。きのこが{枯|か}れた{木|き}をどのようにやわらかくするか、{花|はな}のつくり、そして{摘|つ}んだ{植物|しょくぶつ}を{保存|ほぞん}する{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['natur', 'svampar', 'växter'], factSources=fs)

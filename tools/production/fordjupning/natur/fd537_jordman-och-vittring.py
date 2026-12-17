import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.vegetation.1',
    examples=[{'sv': 'Där vegetationen försvinner, blåser jorden lätt bort.', 'ja': '{植物|しょくぶつ}がなくなった{場所|ばしょ}では、{土|つち}が{風|かぜ}で{飛|と}ばされやすくなります。'},
              {'sv': 'I fjällen är vegetationen låg, och det växer inte särskilt mycket.', 'ja': '{山|やま}の{植生|しょくせい}は{低|ひく}く、{植物|しょくぶつ}はあまり{多|おお}くありません。'}],
    explanation={'sv': 'Vegetation är ett samlande ord för alla växter i ett område: träd, gräs och blommor. Man talar om tät vegetation och om att vegetationen skiljer sig mellan olika klimat. Vegetationen skyddar marken mot erosion.',
                 'ja': '「vegetation（{植生|しょくせい}）」は、ある{地域|ちいき}の{木|き}・{草|くさ}・{花|はな}など、すべての{植物|しょくぶつ}をまとめて{言|い}う{言葉|ことば}です。「{植生|しょくせい}が{密|みつ}だ」と{言|い}ったり、{気候|きこう}によって{植生|しょくせい}が{違|ちが}うと{言|い}ったりします。{植生|しょくせい}は{地面|じめん}を{浸食|しんしょく}から{守|まも}ります。'})
reading = ('Hur berg blir till jord', [
 'All jord har en gång varit berg. Att berg och sten långsamt går sönder på samma plats kallas vittring. Det kan hända på flera sätt. Vid frostsprängning rinner vatten in i en spricka och fryser till is. Isen tar mer plats än vattnet och spränger berget lite i taget. I Sverige, där det ofta växlar mellan plus och minus på hösten och våren, är frostsprängning mycket vanlig.',
 'Vatten kan också långsamt urholka berg och sten. En bäck kan göra en djup ränna, och havets vågor kan nöta en grotta i en klippa. Till slut kan berget ovanför inte bära sin egen tyngd. Då kommer ett ras, när sten och jord plötsligt faller ner. Därför ser man ibland nät på bergväggar längs vägar.',
 'Ovanpå de lösa jordarterna bildas sedan en jordmån. Den påverkas av klimatet, av djuren och framför allt av vegetationen. I de svenska barrskogarna är podsol den vanligaste jordmånen. Barren gör marken sur. När regnvattnet sjunker ner genom marken, urlakar det de översta lagren och för med sig järn och andra ämnen nedåt.',
 'Om man gräver en grop i en podsol, ser man därför tydliga lager. Under ett tunt lager av barr och mossa ligger blekjorden, som är grå eftersom ämnena har försvunnit. Under den ligger rostjorden, som är brun av järnet som har samlats där.',
 'I lövskogar i södra Sverige är det annorlunda. Där finns ofta brunjord, en mörk och bördig jordmån utan tydliga lager. Löven bryts snabbt ner, och maskarna blandar jorden. Därför är brunjord mycket bra att odla på.'],
 [ch('q1', 'usage', 'Vad händer vid frostsprängning?', ['Vatten i en spricka fryser och spränger berget', 'Solen värmer berget så att det smälter', 'Vågor nöter en grotta', 'Regnvatten för järn nedåt'],
     'Vid frostsprängning rinner vatten in i en spricka och fryser till is.', '{凍結破砕|とうけつはさい}では、{割|わ}れ{目|め}に{入|はい}った{水|みず}が{凍|こお}って{氷|こおり}になります。'),
  tf('q2', 'detail', 'Man sätter nät på bergväggar längs vägar för att skydda mot ras.', True,
     'Därför ser man ibland nät på bergväggar längs vägar.', 'そのため、{道路沿|どうろぞ}いの{岩壁|がんぺき}に{網|あみ}が{張|は}られていることがあります。'),
  ch('q3', 'detail', 'Vilken jordmån är vanligast i svenska barrskogar?', ['Podsol', 'Brunjord', 'Lerjord', 'Rostjord'],
     'I de svenska barrskogarna är podsol den vanligaste jordmånen.', 'スウェーデンの{針葉樹林|しんようじゅりん}でもっとも{多|おお}い{土壌|どじょう}はポドゾルです。'),
  tf('q4', 'inference', 'Blekjorden är grå eftersom järnet har samlats där.', False,
     'Under ett tunt lager av barr och mossa ligger blekjorden, som är grå eftersom ämnena har försvunnit.', '{漂白層|ひょうはくそう}が{灰色|はいいろ}なのは、{物質|ぶっしつ}がなくなったからです。{鉄|てつ}がたまるのはその{下|した}の{層|そう}です。'),
  ch('q5', 'inference', 'Varför är brunjord bra att odla på?', ['Löven bryts ner snabbt och maskarna blandar jorden', 'Den är sur av barren', 'Den har tydliga lager', 'Den innehåller mycket järn'],
     'Löven bryts snabbt ner, och maskarna blandar jorden.', '{落|お}ち{葉|ば}がすぐに{分解|ぶんかい}され、ミミズが{土|つち}を{混|ま}ぜるからです。')])
conv = ('Ni pratar om berg, sten och jord i naturen.',
 ['Har du sett ett ras eller nät på en bergvägg? Var?', 'Vilken sorts skog finns det där du bor: barrskog eller lövskog?',
  'Varför tror du att det är viktigt att veta vilken jordmån det finns på en plats?', 'Hur ser jorden ut i Japan, tror du? Är den sur eller bördig?'])
fd(537, 'jordman-och-vittring', 'Jordmån och vittring', '{土壌|どじょう}と{風化|ふうか}',
   'Lär dig förklara hur berg vittrar sönder och blir till jord, och beskriva hur de vanligaste svenska jordmånerna ser ut och varför.',
   '{岩|いわ}がどのように{風化|ふうか}して{土|つち}になるかを{説明|せつめい}し、スウェーデンのおもな{土壌|どじょう}がどんな{様子|ようす}で、なぜそうなるのかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['geologi', 'jord'])

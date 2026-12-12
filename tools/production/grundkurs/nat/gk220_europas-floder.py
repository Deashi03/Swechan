import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.flod.2', defSv='När vattnet i havet blir högre vid tidvatten.',
    defJa='{潮|しお}の{満|み}ち{引|ひ}きで、{海|うみ}の{水|みず}が{高|たか}くなること。')
fix('s.flod.3', examples=[{'sv': 'Efter filmen kom en flod av brev.', 'ja': 'その{映画|えいが}のあと、{手紙|てがみ}が{殺到|さっとう}しました。'}])
fix('s.mynning.2',
    examples=[{'sv': 'Staden ligger vid flodens mynning.', 'ja': 'その{町|まち}は{川|かわ}の{河口|かこう}にあります。'},
              {'sv': 'Vid mynningen blandas vattnet från floden med vattnet i havet.', 'ja': '{河口|かこう}では、{川|かわ}の{水|みず}と{海|うみ}の{水|みず}が{混|ま}ざります。'}],
    explanation={'sv': 'En flods mynning är platsen där floden rinner ut i havet eller i en sjö. Där blir strömmen lugnare, och vattnet från floden blandas med vattnet i havet. Ordet mynning kommer från mun: floden har en öppning mot havet, som en mun. Ordet används också om den öppna änden på ett vapen.',
                 'ja': '「mynning」は、{川|かわ}が{海|うみ}や{湖|みずうみ}に{流|なが}れ{込|こ}む{所|ところ}、つまり「{河口|かこう}」です。そこでは{流|なが}れがゆるやかになり、{川|かわ}の{水|みず}と{海|うみ}の{水|みず}が{混|ま}ざります。「mun（{口|くち}）」から{来|き}た{言葉|ことば}で、{川|かわ}が{口|くち}のように{海|うみ}に{開|ひら}いているという{意味|いみ}です。{銃|じゅう}の{口|くち}（{銃口|じゅうこう}）にも{使|つか}います。'})
fix('s.mynning.1', defSv='Den öppna änden på ett vapen eller en kanon, där kulan kommer ut.',
    defJa='{銃|じゅう}や{大砲|たいほう}の、{弾|たま}が{出|で}てくる{開|ひら}いた{端|はし}。',
    examples=[{'sv': 'Det kom rök ur mynningen när han sköt.', 'ja': '{彼|かれ}が{撃|う}つと、{銃口|じゅうこう}から{煙|けむり}が{出|で}ました。'},
              {'sv': 'Han tittade in i mynningen på den gamla kanonen.', 'ja': '{彼|かれ}は{古|ふる}い{大砲|たいほう}の{砲口|ほうこう}をのぞきこみました。'}])
fix('s.delta-noun.1',
    defSv='Ett område av land som en flod har byggt upp med jord och sand vid sin mynning. Floden delar sig där i många delar.',
    defJa='{川|かわ}が{河口|かこう}に{運|はこ}んできた{土|つち}や{砂|すな}でできた{土地|とち}。そこで{川|かわ}はいくつにも{分|わ}かれる。',
    explanation={'sv': 'Ett delta blir till när en flod rinner ut i ett hav eller en sjö och strömmen blir lugn. Då sjunker jord och sand till botten, och under lång tid bildas nytt land. Floden delar sig i många mindre delar över deltat. Ordet kommer från den grekiska bokstaven delta, Δ, som har formen av en triangel.',
                 'ja': '「delta」は、{川|かわ}が{海|うみ}や{湖|みずうみ}に{注|そそ}いで{流|なが}れがゆるやかになったときにできます。{土|つち}や{砂|すな}が{底|そこ}に{沈|しず}み、{長|なが}い{時間|じかん}をかけて{新|あたら}しい{土地|とち}になるのです。{川|かわ}はその{上|うえ}で{何本|なんぼん}にも{分|わ}かれます。{名前|なまえ}は、{三角形|さんかくけい}の{形|かたち}をしたギリシャ{文字|もじ}の「デルタ（Δ）」から{来|き}ています。'})
reading = ('Europas stora floder', [
 'Europas längsta flod är Volga i Ryssland. Den är ungefär 3 500 kilometer lång och rinner ut i Kaspiska havet. Volga har ett mycket stort avrinningsområde och många bifloder.',
 'Den näst längsta floden är Donau. Källan ligger i Tyskland, och sedan rinner floden genom eller längs tio länder. På vägen passerar den fyra huvudstäder: Wien, Bratislava, Budapest och Belgrad. Donau rinner ut i Svarta havet, och vid mynningen har floden byggt upp ett stort delta.',
 'Rhen börjar i Alperna i Schweiz och rinner ut i Nordsjön. Rhen är en av de viktigaste vägarna för båtar i Europa. Varje dag åker långa båtar med varor på floden.',
 'Donau och Rhen har sina källor ganska nära varandra, men en vattendelare skiljer dem åt. Regn som faller på ena sidan hamnar till slut i Nordsjön, och regn som faller på andra sidan hamnar i Svarta havet.',
 'Floder har ofta varit naturliga gränser mellan länder. En del av Rhen är gränsen mellan Tyskland och Frankrike, och en del av Donau är gränsen mellan Serbien och Rumänien. Turister åker gärna båt där floden slingrar sig mellan berg och små byar.'],
 [ch('q1', 'detail', 'Vilken är Europas längsta flod?', ['Volga', 'Donau', 'Rhen', 'Elbe'],
     'Europas längsta flod är Volga i Ryssland.', 'ヨーロッパでいちばん{長|なが}い{川|かわ}は、ロシアのヴォルガ{川|がわ}です。'),
  ch('q2', 'detail', 'Var rinner Donau ut?', ['I Svarta havet', 'I Nordsjön', 'I Kaspiska havet', 'I Medelhavet'],
     'Donau rinner ut i Svarta havet, och vid mynningen har floden byggt upp ett stort delta.', 'ドナウ{川|がわ}は{黒海|こっかい}に{注|そそ}ぎます。'),
  tf('q3', 'inference', 'Regn som faller nära källorna till Donau och Rhen kan hamna i olika hav.', True,
     'Regn som faller på ena sidan hamnar till slut i Nordsjön, och regn som faller på andra sidan hamnar i Svarta havet.', '{分水嶺|ぶんすいれい}のどちら{側|がわ}に{降|ふ}るかで、{北海|ほっかい}にも{黒海|こっかい}にも{行|い}きます。'),
  ch('q4', 'usage', 'Vilket ord passar? ”En mindre flod som rinner ut i en större flod kallas en …”', ['biflod', 'källa', 'mynning', 'delta'],
     'Volga har ett mycket stort avrinningsområde och många bifloder.', '{大|おお}きな{川|かわ}に{流|なが}れ{込|こ}む{小|ちい}さな{川|かわ}は「biflod（{支流|しりゅう}）」です。'),
  tf('q5', 'detail', 'En del av Rhen är gränsen mellan Serbien och Rumänien.', False,
     'En del av Rhen är gränsen mellan Tyskland och Frankrike, och en del av Donau är gränsen mellan Serbien och Rumänien.', 'セルビアとルーマニアの{国境|こっきょう}になっているのはドナウ{川|がわ}で、ライン{川|がわ}はドイツとフランスの{国境|こっきょう}の{一部|いちぶ}です。')])
conv = ('Ni pratar om floder i Europa och i ert eget land.',
 ['Vilken är den längsta floden i ditt land? Var rinner den ut?', 'Har du åkt båt på en flod? Var var det?',
  'Finns det naturliga gränser i ditt land, till exempel berg eller floder?', 'Vilken europeisk flod skulle du vilja se? Varför?'])
facts = [
 {'text': 'Volga är Europas längsta flod, ungefär 3 530 kilometer, och rinner ut i Kaspiska havet. Donau är ungefär 2 850 kilometer, har sin källa i Schwarzwald i Tyskland, rinner genom eller längs tio länder och passerar Wien, Bratislava, Budapest och Belgrad innan den bildar ett delta vid Svarta havet.', 'source': 'Encyclopaedia Britannica, ”Volga River”, ”Danube River”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 {'text': 'Rhen börjar i de schweiziska Alperna och rinner ut i Nordsjön. Den är en av Europas mest trafikerade vattenvägar.', 'source': 'Encyclopaedia Britannica, ”Rhine River”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 ('Den europeiska huvudvattendelaren skiljer Rhens avrinningsområde (Nordsjön) från Donaus (Svarta havet) i södra Tyskland. Övre Rhen bildar en del av gränsen mellan Tyskland och Frankrike, och Donau bildar en del av gränsen mellan Serbien och Rumänien (vid Järnporten).', 'Encyclopaedia Britannica, ”Rhine River”, ”Danube River”, ”Iron Gate”', 'aldrig'),
]
gk(220, 'europas-floder', 'Europas floder', 'ヨーロッパの{川|かわ}',
   'Lär dig beskriva en flod från källan till mynningen och känna till några av Europas största floder och deras roll som gränser och vägar.',
   '{川|かわ}を{源流|げんりゅう}から{河口|かこう}まで{説明|せつめい}し、ヨーロッパの{大|おお}きな{川|かわ}と、それが{国境|こっきょう}や{交通路|こうつうろ}として{果|は}たす{役割|やくわり}を{知|し}ります。',
   'B1', reading, conv, tags=['natur', 'geografi', 'europa'], factSources=facts)

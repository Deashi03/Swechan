import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kullersten.1', examples=[{'sv': 'Det är svårt att dra en resväska på kullerstenarna.', 'ja': '{石畳|いしだたみ}の{上|うえ}でスーツケースを{引|ひ}くのは{大変|たいへん}です。'},
    {'sv': 'Cykeln skakade när vi cyklade på kullerstenarna.', 'ja': '{丸石|まるいし}の{上|うえ}を{自転車|じてんしゃ}で{走|はし}ると、ガタガタ{揺|ゆ}れました。'}])
fix('s.flanera.1', explanation={'sv': 'Att flanera betyder att promenera lugnt och utan stress, ofta i en stad, för att se sig omkring. Man har inte bråttom och inget särskilt mål. Ordet kommer från ett franskt ord och låter lite fint. I vardagen säger man oftare att man strosar eller går och tittar.',
    'ja': '「flanera」は、{急|いそ}がずにのんびりと、まわりを{眺|なが}めながら{歩|ある}くことです。{急|いそ}いでいないし、{特|とく}に{目的地|もくてきち}もありません。フランス{語|ご}から{来|き}た{言葉|ことば}で、{少|すこ}し{上品|じょうひん}に{聞|き}こえます。{日常|にちじょう}では「strosa」や「gå och titta」と{言|い}うことのほうが{多|おお}いです。'})
reading = ('En lördag på torget', [
 'Varje lördag cyklar Sara in till centrum. Hon låser cykeln vid ett gatuhörn och går till torget. Där är det torghandel hela förmiddagen. Vid marknadsstånden säljer bönder grönsaker, blommor och honung.',
 'Mitt på torget står en gammal staty av en kung, och bredvid den finns en fontän. Barnen leker vid vattnet, och duvorna letar efter smulor under borden. På torget ligger det kullersten, så Sara leder cykeln i stället för att cykla.',
 'Från torget går en lång gågata. Det är stadens största affärsgata, med kläder, skor och böcker i skyltfönstren. Sara köper en tidning i kiosken och sätter sig på en uteservering med en kopp kaffe.',
 'Det är mycket folkliv. En gatumusikant spelar och sjunger, och några turister flanerar förbi och stannar för att lyssna. Klockan två börjar en konsert på torget. Snart står en stor folkmassa framför musikerna, och det blir trängsel på gågatan.',
 'Sara tycker om att sitta och titta på människorna. – Det är som en levande teater, säger hon. Men när trängseln blir för stor tar hon sina grönsaker och cyklar hem.'],
 [ch('q1', 'detail', 'Vad säljer bönderna vid marknadsstånden?', ['Grönsaker, blommor och honung', 'Kläder och skor', 'Tidningar och godis', 'Kaffe och bullar'],
     'Vid marknadsstånden säljer bönder grönsaker, blommor och honung.', '{農家|のうか}の{人|ひと}たちは{野菜|やさい}、{花|はな}、はちみつを{売|う}っています。'),
  ch('q2', 'inference', 'Varför leder Sara cykeln över torget?', ['Det är svårt att cykla på kullersten.', 'Det är förbjudet att cykla på torget.', 'Cykeln är trasig.', 'Hon vill titta på marknadsstånden.'],
     'På torget ligger det kullersten, så Sara leder cykeln i stället för att cykla.', '{石畳|いしだたみ}の{上|うえ}は{自転車|じてんしゃ}に{乗|の}りにくいからです。'),
  ch('q3', 'usage', 'Vad betyder det att turisterna flanerar förbi?', ['De går lugnt förbi utan att ha bråttom.', 'De springer förbi.', 'De cyklar förbi.', 'De går förbi utan att se något.'],
     'En gatumusikant spelar och sjunger, och några turister flanerar förbi och stannar för att lyssna.', '{急|いそ}がずに、のんびり{歩|ある}いて{通|とお}り{過|す}ぎるという{意味|いみ}です。'),
  tf('q4', 'detail', 'Sara köper en tidning i kiosken.', True,
     'Sara köper en tidning i kiosken och sätter sig på en uteservering med en kopp kaffe.', 'サラはキオスクで{新聞|しんぶん}を{買|か}います。'),
  tf('q5', 'inference', 'Sara stannar kvar på torget hela dagen.', False,
     'Men när trängseln blir för stor tar hon sina grönsaker och cyklar hem.', '{人|ひと}が{多|おお}くなりすぎると、サラは{家|いえ}に{帰|かえ}ります。')])
conv = ('Ni berättar om torg och gågator i städer som ni känner till.',
 ['Finns det ett torg där du bor? Vad händer där?', 'Brukar du handla vid marknadsstånd eller i butiker?',
  'Tycker du om folkliv, eller blir du trött av trängsel?', 'Vilken stad är bäst att flanera i, tycker du?'])
v3(258, 'torg-och-gagator', 'Torg och gågator', '{広場|ひろば}と{歩行者|ほこうしゃ}{天国|てんごく}',
   'Här lär du dig att berätta om livet på torg och gågator. Du kan tala om marknadsstånd, uteserveringar och gatumusikanter och beskriva folkliv och trängsel i en stad.',
   '{広場|ひろば}や{歩行者|ほこうしゃ}{天国|てんごく}のようすについて{話|はな}せるようになります。{屋台|やたい}、テラス{席|せき}、ストリートミュージシャンについて{話|はな}し、{町|まち}のにぎわいや{混雑|こんざつ}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['stad', 'samhälle'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: skråorden (skrå, gesäll, mästare, monopol) hör inte längre till enheten; lästexten handlar om handeln.
# "import", "utländsk" och "paket" lärs inte ut före modulen.
fix('s.export.1', explanation={'sv': 'Export betyder att ett land säljer varor eller tjänster till andra länder. Sverige exporterar till exempel bilar, maskiner, trä och papper. Motsatsen är att ett land köper varor från andra länder.',
    'ja': '{輸出|ゆしゅつ}とは、{国|くに}がほかの{国|くに}に{商品|しょうひん}やサービスを{売|う}ることです。スウェーデンはたとえば{車|くるま}、{機械|きかい}、{木材|もくざい}、{紙|かみ}を{輸出|ゆしゅつ}しています。{反対|はんたい}は、{国|くに}がほかの{国|くに}から{商品|しょうひん}を{買|か}うこと（{輸入|ゆにゅう}）です。'})
fix('s.tull.2', explanation={'sv': 'Tull är här en avgift på varor som kommer från ett annat land. Tullen gör varan från det andra landet dyrare, så att varor från det egna landet blir lättare att sälja. Inom EU betalar man ingen tull mellan länderna, men varor från länder utanför EU kan kosta tull. Ordet tull betyder också myndigheten som kontrollerar varorna vid gränsen.',
    'ja': 'ここでの「tull」は、{外国|がいこく}から{来|く}る{商品|しょうひん}にかかるお{金|かね}、つまり{関税|かんぜい}です。{関税|かんぜい}によって{外国|がいこく}の{商品|しょうひん}が{高|たか}くなり、{自分|じぶん}の{国|くに}の{商品|しょうひん}が{売|う}れやすくなります。EUの{国|くに}どうしでは{関税|かんぜい}はかかりませんが、EUの{外|そと}から{来|く}る{商品|しょうひん}には{関税|かんぜい}がかかることがあります。「tull」は、{国境|こっきょう}で{商品|しょうひん}を{調|しら}べる{税関|ぜいかん}という{意味|いみ}でも{使|つか}います。'})
fix('s.tull.1', examples=[
    {'sv': 'Mina böcker har fastnat i tullen.', 'ja': '{私|わたし}の{本|ほん}が{税関|ぜいかん}で{止|と}まっています。'},
    {'sv': 'Vi gick genom tullen på flygplatsen.', 'ja': '{空港|くうこう}で{税関|ぜいかん}を{通|とお}りました。'}])

fix('s.örtagård.1', explanation={
 'sv': 'En örtagård är en trädgård med örter, alltså växter som luktar gott och som man kan använda som medicin eller krydda. Munkar och nunnor odlade många sådana växter och lärde sig hur de kunde användas mot sjukdomar.',
 'ja': '「örtagård」は、{香|かお}りがあって{薬|くすり}や{香辛料|こうしんりょう}に{使|つか}える{植物|しょくぶつ}、つまりハーブの{庭|にわ}です。{修道士|しゅうどうし}や{修道女|しゅうどうじょ}はそうした{植物|しょくぶつ}をたくさん{育|そだ}て、{病気|びょうき}にどう{使|つか}えるかを{学|まな}びました。'})
fix('s.marknad.1', examples=[
 {'sv': 'Marknaden för cyklar har vuxit snabbt.', 'ja': '{自転車|じてんしゃ}の{市場|しじょう}は{急速|きゅうそく}に{大|おお}きくなりました。'}])
reading = ('Staden vid havet', [
 'Under medeltiden växte nya städer fram i Sverige. De flesta låg vid vatten, eftersom det var lättast att skicka varor med båt. Visby på Gotland blev en av de rikaste handelsstäderna i hela norra Europa.',
 'Visby var en hansestad. Det betydde att staden samarbetade med städer i Tyskland om handeln på havet. Köpmännen seglade med stora koggar. De köpte salt, tyg och vin och sålde bland annat järn och smör. Järn var Sveriges viktigaste export.',
 'I staden bodde borgare, till exempel köpmän och hantverkare. Staden styrdes av borgmästare och ett råd, som möttes i rådhuset. Den som förde in varor från ett annat land måste ofta betala tull.',
 'Några gånger om året var det marknad. Då kom bönder från landet till staden för att sälja smör, kött och skinn och för att köpa salt och tyg.',
 'Men allt behövde man inte köpa. I klostrens örtagårdar odlade munkar och nunnor växter som de använde som medicin och i maten. Mycket av kunskapen om växterna kom från gamla böcker från antiken.'],
 [ch('q1', 'inference', 'Varför låg de flesta städer vid vatten?', ['Det var lättast att skicka varor med båt', 'Där var det varmast', 'Kungen bodde vid havet', 'Bönderna ville fiska'],
     'De flesta låg vid vatten, eftersom det var lättast att skicka varor med båt.', '{船|ふね}で{商品|しょうひん}を{運|はこ}ぶのがいちばん{簡単|かんたん}だったからです。'),
  ch('q2', 'detail', 'Vad var Sveriges viktigaste export?', ['Järn', 'Salt', 'Vin', 'Tyg'],
     'Järn var Sveriges viktigaste export.', '{鉄|てつ}がスウェーデンのもっとも{大切|たいせつ}な{輸出品|ゆしゅつひん}でした。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Den som förde in varor från ett annat land måste betala …”', ['tull', 'export', 'marknad', 'rådhus'],
     'Den som förde in varor från ett annat land måste ofta betala tull.', '{外国|がいこく}から{商品|しょうひん}を{持|も}ち{込|こ}むときに{払|はら}うお{金|かね}は「tull（{関税|かんぜい}）」です。'),
  tf('q4', 'detail', 'Stadens ledare möttes i rådhuset.', True,
     'Staden styrdes av borgmästare och ett råd, som möttes i rådhuset.', '{町|まち}は{市長|しちょう}と{参事会|さんじかい}によって{治|おさ}められ、{彼|かれ}らは{市庁舎|しちょうしゃ}に{集|あつ}まりました。'),
  tf('q5', 'inference', 'Munkarna köpte alla växter som de använde som medicin.', False,
     'I klostrens örtagårdar odlade munkar och nunnor växter som de använde som medicin och i maten.', '{修道士|しゅうどうし}や{修道女|しゅうどうじょ}は、{薬|くすり}にする{植物|しょくぶつ}を{修道院|しゅうどういん}の{薬草園|やくそうえん}で{自分|じぶん}たちで{育|そだ}てていました。')])
conv = ('Ni pratar om handel förr och nu.',
 ['Vilka varor köper och säljer ditt land mest i dag?', 'Har du varit på en marknad? Vad köpte du?',
  'Varför tror du att Visby blev så rikt under medeltiden?', 'Är tullar bra eller dåliga för ett land, tycker du?'])
gk(200, 'medeltidens-handelsstader', 'Medeltidens handelsstäder', '{中世|ちゅうせい}の{商業都市|しょうぎょうとし}',
   'Lär dig hur de medeltida städerna i Sverige växte fram, hur köpmännen handlade över havet, vem som bodde och bestämde i staden och var människorna fick tag på mat och medicin.',
   'スウェーデンの{中世|ちゅうせい}の{町|まち}がどのように{生|う}まれ、{商人|しょうにん}が{海|うみ}を{越|こ}えてどのように{交易|こうえき}したか、{町|まち}には{誰|だれ}が{住|す}み{誰|だれ}が{物事|ものごと}を{決|き}めていたか、そして{人々|ひとびと}がどこで{食|た}べ{物|もの}や{薬|くすり}を{手|て}に{入|い}れていたかを{学|まな}びます。',
   'B1', reading, conv, tags=['historia', 'medeltiden', 'handel'],
   factSources=[('Visby var en hansestad. Hansan, ett förbund av främst nordtyska städer och köpmän, dominerade handeln på Östersjön från 1200-talet till 1400-talet.', 'Nationalencyklopedin, artiklarna Hansan och Visby', 'aldrig'),
                ('Järn (osmundjärn) var Sveriges viktigaste exportvara under medeltiden; salt, tyg och vin var viktiga importvaror.', 'Nationalencyklopedin, artikeln Sverige (historia, medeltiden)', 'aldrig'),
                ('Medeltida svenska städer styrdes av borgmästare och råd.', 'Nationalencyklopedin, artikeln borgmästare', 'aldrig'),
                ('Medeltida klosters örtagårdar och läkekonst byggde till stor del på antika skrifter, till exempel Dioskorides.', 'Nationalencyklopedin, ”örtagård”, ”klostermedicin”', 'aldrig')])

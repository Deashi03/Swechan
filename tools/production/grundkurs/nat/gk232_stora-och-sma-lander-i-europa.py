import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.glesbefolkad.1', explanation={
    'sv': 'Glesbefolkad betyder att det bor få människor i ett område och att de bor långt från varandra. Där kan det vara långt till närmaste granne, affär eller skola. Motsatsen är tätbefolkad.',
    'ja': '「glesbefolkad」は、ある{地域|ちいき}に{住|す}む{人|ひと}が{少|すく}なく、{互|たが}いに{遠|とお}く{離|はな}れて{住|す}んでいるという{意味|いみ}です。{隣|となり}の{家|いえ}や{店|みせ}、{学校|がっこう}まで{遠|とお}いこともあります。{反対|はんたい}は「tätbefolkad」です。'})
fix('s.enklav.1', explanation={
    'sv': 'En enklav är ett land eller en del av ett land som ligger helt inne i ett annat land. San Marino och Vatikanstaten är enklaver i Italien, eftersom Italien finns runt dem på alla sidor. Ordet är ganska ovanligt och används mest i texter om länder och politik.',
    'ja': '「enklav」は、ほかの{国|くに}の{中|なか}に{完全|かんぜん}に{入|はい}っている{国|くに}や{領土|りょうど}のことです。サンマリノとバチカン{市国|しこく}は、まわりをすべてイタリアに{囲|かこ}まれているので「enklav」です。あまりふだんは{使|つか}わず、{主|おも}に{国|くに}や{政治|せいじ}についての{文章|ぶんしょう}で{使|つか}う{言葉|ことば}です。'})
fix('s.regeringssäte.1', explanation={
    'sv': 'Regeringssätet är den stad där landets regering finns. Oftast är det samma stad som huvudstaden, men inte alltid. I Nederländerna är Amsterdam huvudstad, men regeringen och parlamentet arbetar i Haag. Ordet är formellt och används mest i texter om politik och om olika länder.',
    'ja': '「regeringssäte」は、{国|くに}の{政府|せいふ}が{置|お}かれている{都市|とし}のことです。たいていは{首都|しゅと}と{同|おな}じですが、いつもそうとは{限|かぎ}りません。オランダの{首都|しゅと}はアムステルダムですが、{政府|せいふ}と{議会|ぎかい}はハーグにあります。かたい{言葉|ことば}で、{主|おも}に{政治|せいじ}やいろいろな{国|くに}についての{文章|ぶんしょう}で{使|つか}います。'})
reading = ('Stora och små länder', [
 'I Europa finns det både mycket stora och mycket små länder. Det största landet som ligger helt i Europa är Ukraina, med en areal på drygt 600 000 kvadratkilometer. Ryssland är ännu större, men den största delen av Ryssland ligger i Asien. Island är också ganska stort, men det är glesbefolkat och har bara knappt 400 000 invånare.',
 'Världens minsta land, Vatikanstaten, ligger mitt i Rom. Det har en areal på mindre än en halv kvadratkilometer och bara några hundra invånare. Vatikanstaten och San Marino är enklaver i Italien. Monaco är också en dvärgstat. Det är ett furstendöme vid Medelhavet, och invånarantalet är ungefär 38 000. Det gör Monaco till ett av världens mest tätbefolkade länder.',
 'Många länder i Europa är republiker, till exempel Frankrike, Tyskland och Italien. Men det finns också flera monarkier, som Sverige, Norge, Danmark, Storbritannien och Spanien.',
 'Oftast är huvudstaden också landets största stad, men inte alltid. Turkiets huvudstad är Ankara, men den största staden är Istanbul. I Nederländerna är Amsterdam huvudstad, men regeringssätet ligger i Haag.',
 'Vissa länder har mer än ett officiellt språk. Schweiz har fyra officiella språk, och Belgien har tre. Där är många människor flerspråkiga. I Finland är både finska och svenska officiella språk.'],
 [ch('q1', 'detail', 'Vilket är det största landet som ligger helt i Europa?', ['Ukraina', 'Ryssland', 'Island', 'Frankrike'],
     'Det största landet som ligger helt i Europa är Ukraina, med en areal på drygt 600 000 kvadratkilometer.', '{全体|ぜんたい}がヨーロッパにある{国|くに}でいちばん{大|おお}きいのはウクライナです。'),
  tf('q2', 'inference', 'I Monaco bor många människor på en liten yta.', True,
     'Det gör Monaco till ett av världens mest tätbefolkade länder.', 'モナコは{世界|せかい}で{最|もっと}も{人口密度|じんこうみつど}の{高|たか}い{国|くに}の{一|ひと}つです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Island har få invånare på en stor yta. Det är …”', ['glesbefolkat', 'tätbefolkat', 'officiellt', 'litet'],
     'Island är också ganska stort, men det är glesbefolkat och har bara knappt 400 000 invånare.', '{広|ひろ}い{土地|とち}に{少|すく}ない{人|ひと}が{住|す}んでいるので「glesbefolkat（{人口|じんこう}がまばら）」です。'),
  ch('q4', 'detail', 'Var ligger Nederländernas regeringssäte?', ['I Haag', 'I Amsterdam', 'I Ankara', 'I Rom'],
     'I Nederländerna är Amsterdam huvudstad, men regeringssätet ligger i Haag.', 'オランダの{政府所在地|せいふしょざいち}はハーグです。'),
  tf('q5', 'inference', 'Huvudstaden är alltid den största staden i ett land.', False,
     'Oftast är huvudstaden också landets största stad, men inte alltid.', 'トルコのように、{首都|しゅと}がいちばん{大|おお}きな{都市|とし}ではない{国|くに}もあります。')])
conv = ('Ni pratar om länder i Europa och om ert eget land.',
 ['Vilket litet land i Europa skulle du vilja besöka? Varför?', 'Är ditt land tätbefolkat eller glesbefolkat? Finns det skillnader mellan olika delar?',
  'Hur många officiella språk har ditt land? Vilka språk talas där?', 'Vet du vilka städer i ditt land som är störst? Är huvudstaden störst?'])
facts = [
 {'text': 'Ukraina är ungefär 603 500 kvadratkilometer och är det största landet som ligger helt i Europa; den största delen av Rysslands yta ligger i Asien.', 'source': 'Encyclopaedia Britannica, ”Ukraine”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 {'text': 'Island hade omkring 393 000 invånare hösten 2025.', 'source': 'Hagstofa Íslands (Statistics Iceland), 2025', 'checked': '2026-12-09', 'recheck': 'årligen'},
 {'text': 'Vatikanstaten är ungefär 0,44 kvadratkilometer och har några hundra invånare. Vatikanstaten och San Marino ligger helt inne i Italien. Monaco är ett furstendöme på ungefär 2 kvadratkilometer med omkring 38 000 invånare och ett av världens mest tätbefolkade länder.', 'source': 'Encyclopaedia Britannica, ”Vatican City”, ”San Marino”, ”Monaco”', 'checked': '2026-12-09', 'recheck': 'årligen'},
 {'text': 'Turkiets huvudstad är Ankara och dess största stad Istanbul. Nederländernas huvudstad är Amsterdam, men regeringen och parlamentet finns i Haag.', 'source': 'Encyclopaedia Britannica, ”Turkey”, ”Netherlands”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 ('Schweiz har fyra officiella språk (tyska, franska, italienska och rätoromanska) och Belgien tre (nederländska, franska och tyska). Finland har två nationalspråk, finska och svenska.', 'Encyclopaedia Britannica, ”Switzerland”, ”Belgium”; Finlands grundlag 17 §', 'aldrig'),
]
gk(232, 'stora-och-sma-lander-i-europa', 'Stora och små länder i Europa', 'ヨーロッパの{大|おお}きな{国|くに}と{小|ちい}さな{国|くに}',
   'Lär dig jämföra länder efter yta och invånare, och beskriva olika sorters stater, huvudstäder och officiella språk i Europa.',
   '{国|くに}を{面積|めんせき}や{人口|じんこう}で{比|くら}べ、ヨーロッパのさまざまな{国|くに}の{形|かたち}、{首都|しゅと}、{公用語|こうようご}について{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'geografi', 'europa'], factSources=facts)

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.kolonialmakt.1', explanation={'sv': 'De första stora kolonialmakterna var Spanien och Portugal. Senare blev Nederländerna, Frankrike och Storbritannien viktiga kolonialmakter. Under 1800-talet styrde Storbritannien över ungefär en fjärdedel av jordens befolkning. De flesta kolonier blev fria under 1900-talet.',
    'ja': '{最初|さいしょ}の{大|おお}きな{植民地大国|しょくみんちたいこく}はスペインとポルトガルでした。その{後|あと}、オランダ、フランス、イギリスが{重要|じゅうよう}な{植民地大国|しょくみんちたいこく}になりました。19{世紀|せいき}には、イギリスは{世界|せかい}の{人口|じんこう}のおよそ4{分|ぶん}の1を{支配|しはい}していました。ほとんどの{植民地|しょくみんち}は20{世紀|せいき}に{独立|どくりつ}しました。'})

reading = ('Från sjöväg till imperium', [
 'När Vasco da Gama år 1498 kom fram till Indien hade Portugal hittat en sjöväg till Asien. Resorna var långa. I månader såg sjömännen inget annat än horisonten, och många dog av skörbjugg, eftersom de inte fick frukt och grönsaker.',
 'Magellans expedition gjorde den första världsomseglingen åren 1519–1522. Den visade att alla hav hänger ihop och att man kan segla runt hela jorden.',
 'I Asien och Afrika ville länderna i Europa först bara handla. De landsteg på kusterna och byggde handelsstationer, ofta med ett fort och en hamn. Där köpte de kryddor, guld och tyger.',
 'I Amerika gick det annorlunda till. Spanien och Portugal koloniserade stora områden, och många människor från Europa flyttade dit. Sjukdomar från Europa dödade miljontals människor som redan bodde där. Många handelsstationer i Asien och Afrika blev också senare kolonier.',
 'Spanien och Portugal var de första stora kolonialmakterna. Senare byggde Storbritannien det största imperiet av alla. På 1800-talet styrde det över ungefär en fjärdedel av jordens befolkning. De flesta kolonier blev fria först under 1900-talet.',
 ], [
 ch('q1', 'detail', 'Vad hade Portugal hittat när da Gama kom till Indien?', ['En sjöväg till Asien', 'En ny ö i Karibien', 'Ett nytt imperium', 'En väg över land'],
    'När Vasco da Gama år 1498 kom fram till Indien hade Portugal hittat en sjöväg till Asien.',
    'ヴァスコ・ダ・ガマがインドに{着|つ}いたことで、ポルトガルはアジアへの{航路|こうろ}を{見|み}つけました。'),
 ch('q2', 'usage', 'Vad gjorde de när de landsteg på kusterna?', ['De gick i land från fartygen', 'De seglade hem', 'De byggde nya fartyg', 'De stannade på havet'],
    'De landsteg på kusterna och byggde handelsstationer, ofta med ett fort och en hamn.',
    '「landstiga」は{船|ふね}から{陸|りく}に{上|あ}がることです。'),
 tf('q3', 'detail', 'Sjömännen fick skörbjugg eftersom de inte fick frukt och grönsaker.', True,
    'I månader såg sjömännen inget annat än horisonten, och många dog av skörbjugg, eftersom de inte fick frukt och grönsaker.',
    '{果物|くだもの}や{野菜|やさい}が{食|た}べられなかったので、{多|おお}くの{船乗|ふなの}りが{壊血病|かいけつびょう}で{亡|な}くなりました。'),
 ch('q4', 'inference', 'Vad visar texten om hur kolonierna i Asien och Afrika började?', ['De började ofta som handelsstationer', 'De började som kyrkor', 'De började som skolor', 'De började med en världsomsegling'],
    'Många handelsstationer i Asien och Afrika blev också senare kolonier.',
    'アジアやアフリカでは、{交易所|こうえきじょ}がのちに{植民地|しょくみんち}になることが{多|おお}かったのです。'),
 tf('q5', 'inference', 'Storbritanniens imperium blev större än Spaniens.', True,
    'Senare byggde Storbritannien det största imperiet av alla.',
    'イギリスはすべての{中|なか}でいちばん{大|おお}きな{帝国|ていこく}を{築|きず}きました。'),
 ])
conv = ('Ni pratar om kolonialtiden och vad den betyder i dag.',
 ['Varför tror du att länderna i Europa ville ha kolonier?', 'Hur tror du att det var att bo i en koloni?',
  'Märks kolonialtiden fortfarande i världen i dag? Hur?', 'Har ditt land varit en kolonialmakt eller en koloni?'])
fo(121, 'koloniala-imperier', 'Koloniala imperier', '{植民地帝国|しょくみんちていこく}',
   'Lär dig förklara hur sjöresorna ledde till handel, kolonier och stora imperier, och vad det betydde för människorna i kolonierna.',
   '{航海|こうかい}がどのように{貿易|ぼうえき}、{植民地|しょくみんち}、そして{大|おお}きな{帝国|ていこく}につながったのか、それが{植民地|しょくみんち}の{人々|ひとびと}にとって{何|なに}を{意味|いみ}したのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'tidigmodern tid', 'kolonialism'],
   factSources=[('Vasco da Gama nådde Indien 1498; Magellans expedition seglade runt jorden 1519–1522.', 'Nationalencyklopedin, artiklarna Vasco da Gama och Ferdinand Magellan', 'aldrig'),
    ('Storbritanniens imperium omfattade omkring 1900 ungefär en fjärdedel av jordens befolkning; de flesta kolonier i Afrika och Asien blev självständiga under 1900-talet.', 'Nationalencyklopedin, artiklarna brittiska imperiet och avkolonisering', 'aldrig')])

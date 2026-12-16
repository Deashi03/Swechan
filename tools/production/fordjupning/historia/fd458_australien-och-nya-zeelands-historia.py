import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Australien och Nya Zeeland: från koloni till ursäkt', [
 'Människor har levt i Australien i minst femtiotusen år. Aboriginerna, de urfolk som har bott där hela den tiden, hade hundratals olika språk och en nära relation till sitt land. Men 1788 förändrades allt.',
 'Det året seglade elva fartyg från Storbritannien in i en stor naturlig hamn, där Sydney ligger i dag. Fartygen var fulla av fångar. Fängelserna i England var överfulla, och regeringen hade bestämt att deportera fångar till andra sidan jorden. Australien blev en straffkoloni. Fram till 1868 skickades omkring 160 000 fångar dit, många för små stölder.',
 'Snart kom också fria nybyggare. De ville ha mark, och stora fårfarmer bredde ut sig över landet. Ullen skeppades till fabrikerna i England. Också Nya Zeeland, längre österut, blev en koloni 1840, och även där blev fårfarmerna viktiga. På 1850-talet hittade man guld, och en guldrush började. Tiotusentals människor från hela världen gick längs långa landsvägar mot guldfälten, och nya städer växte upp på kort tid.',
 'För aboriginerna betydde detta att de förlorade sitt land. Nybyggarna sa att landet inte hade tillhört någon, och därför fick urfolken inga markrättigheter. Från början av 1900-talet fram till 1970-talet omhändertog myndigheterna dessutom tiotusentals barn från aboriginska familjer och lät vita familjer eller hem ta hand om dem. Barnen fick inte tala sitt eget språk.',
 'Först på 1990-talet bestämde Australiens högsta domstol att urfolk kunde ha rätt till mark som de hade levt på. År 2008 bad landets ledare om ursäkt i parlamentet till de barn som hade tagits från sina familjer. Han talade om sorg och ånger över det som staten hade gjort. Många såg det som ett viktigt steg, men debatten om vad staten mer måste göra fortsätter.'],
 [ch('q1', 'detail', 'Varför deporterade Storbritannien fångar till Australien?', ['Fängelserna i England var överfulla', 'Fångarna ville själva resa dit', 'Man behövde soldater i Australien', 'Man letade efter guld'],
     'Fängelserna i England var överfulla, och regeringen hade bestämt att deportera fångar till andra sidan jorden.', 'イングランドの{刑務所|けいむしょ}がいっぱいで、{政府|せいふ}は{囚人|しゅうじん}を{地球|ちきゅう}の{反対側|はんたいがわ}へ{送|おく}ることにしたからです。'),
  tf('q2', 'detail', 'Alla som skickades till Australien hade gjort mycket allvarliga brott.', False,
     'Fram till 1868 skickades omkring 160 000 fångar dit, många för små stölder.', '1868{年|ねん}までに{約|やく}16{万人|まんにん}の{囚人|しゅうじん}が{送|おく}られ、その{多|おお}くは{小|ちい}さな{盗|ぬす}みのためでした。'),
  ch('q3', 'usage', 'Vad hände under guldrushen?', ['Tiotusentals människor reste till guldfälten', 'Fångarna fick gå hem', 'Fårfarmerna stängdes', 'Aboriginerna fick sin mark tillbaka'],
     'Tiotusentals människor från hela världen gick längs långa landsvägar mot guldfälten, och nya städer växte upp på kort tid.', '{世界中|せかいじゅう}から{何万人|なんまんにん}もの{人|ひと}が{長|なが}い{道|みち}を{通|とお}って{金|きん}の{出|で}る{場所|ばしょ}へ{向|む}かい、{短|みじか}い{間|あいだ}に{新|あたら}しい{町|まち}ができました。'),
  ch('q4', 'inference', 'Varför fick aboriginerna inga markrättigheter?', ['Nybyggarna sa att landet inte hade tillhört någon', 'De ville inte ha någon mark', 'De hade flyttat därifrån', 'Domstolen hade bestämt det 1788'],
     'Nybyggarna sa att landet inte hade tillhört någon, och därför fick urfolken inga markrättigheter.', '{入植者|にゅうしょくしゃ}が「この{土地|とち}は{誰|だれ}のものでもなかった」と{言|い}ったため、{先住民|せんじゅうみん}には{土地|とち}の{権利|けんり}が{認|みと}められませんでした。'),
  tf('q5', 'detail', 'Landets ledare bad om ursäkt i parlamentet 2008.', True,
     'År 2008 bad landets ledare om ursäkt i parlamentet till de barn som hade tagits från sina familjer.', '2008{年|ねん}、{国|くに}の{指導者|しどうしゃ}は{議会|ぎかい}で、{家族|かぞく}から{引|ひ}き{離|はな}された{子|こ}どもたちに{謝罪|しゃざい}しました。')])
conv = ('Ni pratar om Australiens historia och om hur ett land kan be om ursäkt.',
 ['Vad tycker du om att skicka fångar till andra sidan jorden som straff?', 'Varför tror du att markrättigheter är så viktiga för urfolk?',
  'Kan en stat be om ursäkt för något som hände för länge sedan? Hur?', 'Finns det liknande frågor om urfolk i Japan eller Sverige?'])
fd(458, 'australien-och-nya-zeelands-historia', 'Australien och Nya Zeelands historia', 'オーストラリアとニュージーランドの{歴史|れきし}',
   'Lär dig förklara hur Australien blev en koloni och vad det betydde för urfolken där. Du kan också berätta om hur landet i dag försöker ta ansvar för sin historia.',
   'オーストラリアがどのように{植民地|しょくみんち}になり、それが{先住民|せんじゅうみん}にとって{何|なに}を{意味|いみ}したかを{説明|せつめい}できるようになります。また、この{国|くに}が{今|いま}、{自分|じぶん}たちの{歴史|れきし}にどう{向|む}き{合|あ}おうとしているかも{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'oceanien', 'urfolk'])

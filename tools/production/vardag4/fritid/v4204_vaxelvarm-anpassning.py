import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.kolonn.2', explanation={'sv': 'En kolonn är en rund pelare i en byggnad, särskilt i en stil som har förebild i antikens Grekland och Rom. Kolonnen har en fot, en lång rund del och en topp med vackra detaljer. Kolonner blev populära igen under renässansen och på 1700- och 1800-talet, och man ser dem ofta framför museer, banker och andra viktiga hus. Ordet kan också betyda en lång rad av soldater.',
  'ja': '「kolonn」は、{特|とく}に{古代|こだい}ギリシャ・ローマを{手本|てほん}にした{様式|ようしき}の、{建物|たてもの}の{丸|まる}い{柱|はしら}です。{柱|はしら}の{土台|どだい}、{長|なが}く{丸|まる}い{部分|ぶぶん}、{飾|かざ}りのある{頭部|とうぶ}からできています。ルネサンスや18〜19{世紀|せいき}に{再|ふたた}び{人気|にんき}になり、{博物館|はくぶつかん}や{銀行|ぎんこう}などの{大切|たいせつ}な{建物|たてもの}の{前|まえ}によく{見|み}られます。{兵士|へいし}の{長|なが}い{列|れつ}という{意味|いみ}もあります。'})

reading = ('Jonas morgonrunda', [
 'Jonas har börjat springa på morgnarna. Han har läst om framfotslöpning, där man landar längre fram på foten och inte på hälen. Det känns ovant, och efter en vecka gör det ont i benen.',
 'I sportaffären filmar en säljare honom när han springer. – Du har lite för mycket pronation, säger hon. Foten faller inåt när du landar. Hon visar honom skor som ger foten mer stöd.',
 'Jonas runda går genom parken förbi det gamla museet. Han stannar ofta och tittar på huset. Det har en stor portal med höga kolonner på båda sidor. Över dörren finns ornament av sten som ser ut som blad, och under taket går ett fint listverk runt hela huset.',
 'Bakom museet ligger en damm. En morgon i oktober står en kvinna från kommunen där och lägger stenar och grenar i en hög. – Det blir en övervintringsplats för grodor, förklarar hon. När det blir kallt måste de gå i dvala, och då behöver de en frostfri plats.',
 '– Många grodor ligger också på botten av dammen, i gyttjan, säger hon. Där fryser inte vattnet. Jonas tittar ner i det mörka vattnet. Han skulle också vilja gå i dvala i november, tänker han. Sedan springer han vidare i sina nya skor.',
 ],
 [
  ch('q1', 'detail', 'Vad betyder framfotslöpning?', ['Man landar längre fram på foten', 'Man springer bara framåt', 'Man landar på hälen', 'Man springer utan skor'],
     'Han har läst om framfotslöpning, där man landar längre fram på foten och inte på hälen.', 'フォアフット{走法|そうほう}では、かかとではなく{足|あし}の{前|まえ}の{部分|ぶぶん}で{着地|ちゃくち}します。'),
  ch('q2', 'usage', 'Vad visar säljaren när hon säger att Jonas har för mycket pronation?', ['Att hans fot faller inåt när han landar', 'Att han springer för fort', 'Att hans skor är för små', 'Att han landar på hälen'],
     'Foten faller inåt när du landar.', '{着地|ちゃくち}するときに{足|あし}が{内側|うちがわ}に{倒|たお}れることを「pronation」と{言|い}います。'),
  ch('q3', 'detail', 'Vad finns på båda sidor om museets portal?', ['Höga kolonner', 'Stora fönster', 'Gamla träd', 'Stenar och grenar'],
     'Det har en stor portal med höga kolonner på båda sidor.', '{正面入口|しょうめんいりぐち}の{両側|りょうがわ}には{高|たか}い{円柱|えんちゅう}があります。'),
  tf('q4', 'inference', 'Kvinnan från kommunen vill hjälpa grodorna att klara vintern.', True,
     '– Det blir en övervintringsplats för grodor, förklarar hon.', 'カエルが{冬|ふゆ}を{越|こ}せるように、{石|いし}と{枝|えだ}で{越冬場所|えっとうばしょ}を{作|つく}っています。'),
  tf('q5', 'detail', 'Vattnet på botten av dammen fryser på vintern.', False,
     'Där fryser inte vattnet.', '{池|いけ}の{底|そこ}の{水|みず}は{凍|こお}りません。'),
 ])
conv = ('Ni pratar om att springa, om vackra hus och om djur på vintern.',
 ['Springer du, och i så fall hur?', 'Vilket hus i din stad har en vacker fasad?', 'Hur klarar djur vintern där du kommer ifrån?', 'Skulle du vilja gå i dvala när det är mörkt och kallt? Varför?'])
fs = [{'text': 'Svenska kräldjur och groddjur övervintrar i dvala på frostfria platser, och vanlig groda övervintrar ofta på botten av sjöar och dammar.', 'source': 'Naturhistoriska riksmuseet (kräldjur och groddjur); Artdatabanken, SLU (Sveriges grod- och kräldjur)', 'checked': '2026-12-03', 'recheck': 'aldrig'}, ('Kommuner och naturvårdare bygger högar av sten och grenar som övervintringsplatser för groddjur nära dammar.', 'Naturvårdsverket och länsstyrelserna, åtgärder för groddjur', 'aldrig'), ('Pronation betyder att foten rullar inåt när den landar; vid överpronation är rörelsen större än vanligt.', 'Nationalencyklopedin, uppslaget ”pronation”', 'aldrig')]
v4(204, 'vaxelvarm-anpassning', 'Löpsteg, fasader och vinterdvala', '{走|はし}り{方|かた}、{建物|たてもの}の{正面|しょうめん}、{冬眠|とうみん}',
   'Lär dig berätta om hur du springer, beskriva detaljer på ett gammalt hus och förklara hur grodor klarar vintern.',
   '{自分|じぶん}の{走|はし}り{方|かた}について{話|はな}し、{古|ふる}い{建物|たてもの}の{細部|さいぶ}を{説明|せつめい}し、カエルがどうやって{冬|ふゆ}を{越|こ}すかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'djur', 'löpning', 'arkitektur'], factSources=fs)

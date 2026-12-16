import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.kväveoxid.1', explanation={
 'sv': 'Kväveoxider är ett problem i stora städer med mycket trafik, särskilt vid gator där många dieselbilar och bussar kör. Gaserna kan ge besvär för personer som redan har svårt att andas. Ordet används oftast i plural. Koldioxid är något annat: den är inte giftig att andas in i vanliga halter, men den påverkar klimatet.',
 'ja': '{窒素酸化物|ちっそさんかぶつ}は、{交通量|こうつうりょう}の{多|おお}い{大都市|だいとし}、とくにディーゼル{車|しゃ}やバスがたくさん{走|はし}る{道|みち}で{問題|もんだい}になっています。もともと{呼吸|こきゅう}が{苦|くる}しい{人|ひと}には、{体調|たいちょう}を{悪|わる}くすることがあります。たいてい{複数形|ふくすうけい}で{使|つか}います。{二酸化炭素|にさんかたんそ}は{別|べつ}のもので、ふつうの{濃度|のうど}なら{吸|す}っても{有毒|ゆうどく}ではありませんが、{気候|きこう}に{影響|えいきょう}します。'})
fix('s.släppa-ut.1', defSv='Göra ett plagg större eller längre med det extra tyg som finns på insidan.',
 defJa='{内側|うちがわ}にある{余分|よぶん}な{布|ぬの}を{使|つか}って、{服|ふく}を{大|おお}きくしたり{長|なが}くしたりする。',
 examples=[{'sv': 'Hon släppte ut byxorna två centimeter.', 'ja': '{彼女|かのじょ}はズボンを2センチ{出|だ}しました。'}])
fix('s.miljöklass.1', examples=[
 {'sv': 'Vilken miljöklass har din bil?', 'ja': 'あなたの{車|くるま}の{環境|かんきょう}クラスは{何|なん}ですか。'},
 {'sv': 'I vissa delar av städerna får bara bilar med de bästa miljöklasserna köra.', 'ja': '{町|まち}の{一部|いちぶ}の{地域|ちいき}では、いちばんよい{環境|かんきょう}クラスの{車|くるま}しか{走|はし}れません。'}],
 explanation={'sv': 'Miljöklassen visar hur ren en bil är, till exempel Euro 5 eller Euro 6. Den kan avgöra om man får köra in i vissa delar av en stad, och den påverkar ibland skatten. Man hittar miljöklassen i bilens papper eller hos Transportstyrelsen.',
  'ja': '{環境|かんきょう}クラスは、たとえばユーロ5やユーロ6のように、{車|くるま}がどれだけクリーンかを{示|しめ}します。{町|まち}の{一部|いちぶ}の{地域|ちいき}に{入|はい}れるかどうかを{決|き}めることがあり、{税金|ぜいきん}に{影響|えいきょう}することもあります。{環境|かんきょう}クラスは{車|くるま}の{書類|しょるい}や{運輸庁|うんゆちょう}で{確認|かくにん}できます。'})
fix('s.miljözon.1', explanation={
 'sv': 'En miljözon är ett område, oftast i centrum av en stor stad, där bara bilar och lastbilar som släpper ut lite får köra. Syftet är att få renare luft där många människor bor och går. I Sverige gäller miljözoner främst tunga lastbilar och bussar, men en kommun kan också ha strängare regler för personbilar. Vid gränsen står en skylt.',
 'ja': '{環境|かんきょう}ゾーンは、たいてい{大|おお}きな{町|まち}の{中心部|ちゅうしんぶ}にある{区域|くいき}で、{排出|はいしゅつ}の{少|すく}ない{車|くるま}やトラックしか{走|はし}れません。{多|おお}くの{人|ひと}が{住|す}み、{歩|ある}く{場所|ばしょ}の{空気|くうき}をきれいにするのが{目的|もくてき}です。スウェーデンでは{主|おも}に{大型|おおがた}トラックとバスが{対象|たいしょう}ですが、{市|し}が{乗用車|じょうようしゃ}にもっと{厳|きび}しい{規則|きそく}を{設|もう}けることもできます。{境界|きょうかい}には{標識|ひょうしき}が{立|た}っています。'})
reading = ('Renare avgaser', [
 'När bensin eller diesel brinner i en bilmotor bildas avgaser. De leds genom avgassystemet under bilen och kommer ut genom avgasröret. På vägen passerar de flera delar som gör dem tystare och renare. Ljuddämparen gör att motorn låter mindre. Om den rostar sönder hör man det direkt.',
 'Avgasrening betyder att man tar bort eller minskar farliga ämnen i avgaserna. Den viktigaste delen är katalysatorn, som gör de farligaste gaserna mindre giftiga. Katalysatorn fungerar först när den har blivit varm, så de första minuterna efter att man har startat en kall bil släpper bilen ut mer. Dieselbilar har också ett partikelfilter som fångar sot. Om partikelfiltret är fullt kan det ryka svart ur avgasröret.',
 'En av de farligaste gaserna är kväveoxid, som bildas när bränsle brinner vid hög temperatur. Kväveoxider gör att det blir svårare att andas, och de är ett problem i stora städer med mycket trafik. Dieselbilar släpper ut mer kväveoxider än bensinbilar. Avgasreningen kan däremot inte ta bort koldioxiden, som påverkar klimatet.',
 'Varje bil har en miljöklass, som visar hur mycket farliga ämnen den släpper ut. Den står i bilens papper. Miljöklassen kan avgöra om bilen får köra i en miljözon, ett område i en stad där bilar som släpper ut mycket inte får köra. I Sverige gäller miljözonerna främst tunga lastbilar och bussar, men en kommun kan också ha strängare regler för personbilar.',
 'Man kan också minska utsläppen själv. Tomgångskörning, alltså att låta motorn gå fast bilen står still, ger onödiga avgaser och buller. Därför finns det regler mot det i många kommuner, och vid skolor ser man ofta skyltar om att man ska stänga av motorn.'],
 [ch('q1', 'detail', 'Vad gör ljuddämparen?', ['Den gör att motorn låter mindre', 'Den fångar sot', 'Den gör gaserna mindre giftiga', 'Den visar bilens miljöklass'],
     'Ljuddämparen gör att motorn låter mindre.', 'マフラーはエンジンの{音|おと}を{小|ちい}さくします。'),
  tf('q2', 'detail', 'Katalysatorn fungerar bäst när den är kall.', False,
     'Katalysatorn fungerar först när den har blivit varm, så de första minuterna efter att man har startat en kall bil släpper bilen ut mer.', '{触媒|しょくばい}は{温|あたた}まってから{働|はたら}くので、{冷|つめ}たい{車|くるま}をかけた{直後|ちょくご}は{排出|はいしゅつ}が{多|おお}くなります。'),
  ch('q3', 'usage', 'Vad kallas det att låta motorn gå fast bilen står still?', ['Tomgångskörning', 'Avgasrening', 'Miljöklass', 'Ljuddämpare'],
     'Tomgångskörning, alltså att låta motorn gå fast bilen står still, ger onödiga avgaser och buller.', '{車|くるま}が{止|と}まっているのにエンジンをかけたままにすることを「tomgångskörning（アイドリング）」と{言|い}います。'),
  tf('q4', 'inference', 'En bil med bra avgasrening släpper inte ut någon koldioxid.', False,
     'Avgasreningen kan däremot inte ta bort koldioxiden, som påverkar klimatet.', '{排気|はいき}ガス{浄化|じょうか}では{二酸化炭素|にさんかたんそ}は{取|と}り{除|のぞ}けません。'),
  ch('q5', 'inference', 'Vad kan det betyda om det ryker svart ur avgasröret på en dieselbil?', ['Att partikelfiltret är fullt', 'Att ljuddämparen är ny', 'Att katalysatorn är varm', 'Att bilen har bra miljöklass'],
     'Om partikelfiltret är fullt kan det ryka svart ur avgasröret.', '{粒子|りゅうし}フィルターがいっぱいになると、{排気管|はいきかん}から{黒|くろ}い{煙|けむり}が{出|で}ることがあります。')])
conv = ('Ni pratar om bilar, luft och regler i staden.',
 ['Är luften ren där du bor? Hur märks det?', 'Tycker du att det ska finnas miljözoner för personbilar? Varför?',
  'Brukar du se bilar som står på tomgång? Var?', 'Vilka regler för bilar finns i städer i Japan?'])
fd(126, 'bilens-avgaser-och-miljon', 'Bilens avgaser och miljön', '{車|くるま}の{排気|はいき}ガスと{環境|かんきょう}',
   'Lär dig förklara hur avgaserna från en bil görs tystare och renare, vilka gaser som är farliga och vilka regler som finns för att minska utsläppen.',
   '{車|くるま}の{排気|はいき}ガスをどのように{静|しず}かできれいにするか、どんなガスが{危険|きけん}か、そして{排出|はいしゅつ}を{減|へ}らすためにどんな{規則|きそく}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['fordon', 'miljö'])

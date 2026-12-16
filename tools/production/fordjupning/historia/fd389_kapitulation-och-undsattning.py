import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ska vi ge upp?', [
 'Staden hade varit belägrad i fyra månader. Maten var nästan slut, och många ville ge upp. Stadens råd samlades för att bestämma: skulle de kapitulera, eller skulle de vänta på undsättning?',
 'Till slut bestämde de sig för att förhandla. De hissade en vit flagga, och en parlamentär gick ut genom porten. Fienden ställde hårda villkor. Staden skulle överlämna sina nycklar och betala mycket pengar. Soldaterna i staden skulle få fri lejd och kunna gå hem.',
 'Men innan kapitulationen var klar såg försvararna eldar på bergen i norr. Det var det som de hade väntat på: en armé var på väg för att undsätta staden. Två dagar senare kom förstärkningarna.',
 'Den nya armén bestod av fotsoldater av två slag. Musketörerna hade en musköt, ett långt och tungt gevär. Det tog lång tid att ladda den, så mellan två skott var musketören nästan utan skydd. Därför stod soldater med piker framför dem. En pik var ett spjut som kunde vara fem meter långt, och den stoppade fiendens ryttare. Efter några timmars strid blev fienden tvungen att dra sig tillbaka.',
 'Alla belägringar slutade inte så lyckligt. År 1520 försvarade Kristina, änka efter rikets ledare, Stockholm mot kungen av Danmark. Ingen undsättning kom, och på hösten kapitulerade staden. Kungen lovade att ingen skulle straffas, men han höll inte sitt löfte. Det som hände sedan kallas Stockholms blodbad.',
 ], [
  ch('q1', 'detail', 'Hur länge hade staden varit belägrad?', ['I fyra månader', 'I två dagar', 'I ett år', 'I en vecka'],
     'Staden hade varit belägrad i fyra månader.', '{町|まち}は{四|よん}か{月|げつ}{包囲|ほうい}されていました。'),
  ch('q2', 'usage', 'Vad betydde det att soldaterna fick fri lejd?', ['De fick gå hem utan att skadas', 'De fick mer mat', 'De fick behålla staden', 'De fick nya vapen'],
     'Soldaterna i staden skulle få fri lejd och kunna gå hem.', '{町|まち}の{兵士|へいし}たちは{安全|あんぜん}な{通行|つうこう}を{保証|ほしょう}され、{家|いえ}に{帰|かえ}れることになっていました。'),
  tf('q3', 'detail', 'Förstärkningarna kom innan kapitulationen var klar.', True,
     'Två dagar senare kom förstärkningarna.', '{二日後|ふつかご}に{援軍|えんぐん}が{到着|とうちゃく}しました。'),
  ch('q4', 'inference', 'Varför stod soldater med piker framför musketörerna?', ['Musketörerna var utan skydd medan de laddade', 'Piker kunde skjuta längre', 'Musketörerna var rädda för spjut', 'Det fanns för få musköter'],
     'Det tog lång tid att ladda den, så mellan två skott var musketören nästan utan skydd.', 'マスケット{銃|じゅう}は{弾|たま}を{込|こ}めるのに{時間|じかん}がかかり、{撃|う}つ{合間|あいま}には{銃兵|じゅうへい}はほとんど{無防備|むぼうび}でした。'),
  tf('q5', 'inference', 'Kungen av Danmark höll sitt löfte till Stockholm.', False,
     'Kungen lovade att ingen skulle straffas, men han höll inte sitt löfte.', '{王|おう}は{誰|だれ}も{罰|ばっ}しないと{約束|やくそく}しましたが、その{約束|やくそく}を{守|まも}りませんでした。'),
 ])
conv = ('Ni pratar om hur en belägring kunde sluta.',
 ['Vad skulle du ha valt: att ge upp eller att vänta på undsättning? Varför?', 'Varför tror du att man ofta lät soldaterna få fri lejd?', 'Vad tycker du om att en kung bryter ett löfte i krig?', 'Känner du till en känd belägring i Japans historia?'])
fd(389, 'kapitulation-och-undsattning', 'Kapitulation och undsättning', '{降伏|こうふく}と{救援|きゅうえん}',
   'Lär dig hur en belägrad stad förhandlade om att ge upp, vilka villkor som gällde och vad som hände när hjälp kom utifrån. Du kan också beskriva hur fotsoldaterna slogs på 1600-talet.',
   '{包囲|ほうい}された{町|まち}が{降伏|こうふく}についてどのように{交渉|こうしょう}したか、どんな{条件|じょうけん}があったか、そして{外|そと}から{救援|きゅうえん}が{来|き}たときに{何|なに}が{起|お}きたかを{学|まな}びます。また、1600{年代|ねんだい}の{歩兵|ほへい}がどのように{戦|たたか}ったかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'krig', 'belägring'])

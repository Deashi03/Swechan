import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Handel över hav och öken', [
 'Längs Östafrikas kust växte det från omkring år 1000 upp många hamnstäder, till exempel Mombasa, Zanzibar och Kilwa. Folket i städerna talade swahili, ett språk från Afrika med många lånord från arabiska. Swahilikulturen växte fram ur ett kulturmöte: bönder och fiskare från Afrika levde vid kusten, och köpmän från Arabien, Persien och Indien kom dit med sina dhower.',
 'Från Afrika såldes guld, elfenben och järn. Tillbaka kom porslin från Kina, tyger från Indien och pärlor av glas. Mycket av guldet kom från området runt Stora Zimbabwe, en stor stad av sten långt från kusten. Rika familjer i hamnstäderna bodde i hus av korallsten.',
 'På 1800-talet blev Zanzibar en viktig stad för en sultan från Arabien. Där odlades kryddnejlikor på stora plantager, och arbetet gjordes av slavar.',
 'Även i Västafrika var handeln viktig, men där gick den över öknen. Mitt i Sahara fanns saltgruvor där arbetare skar ut stora block av salt. Saltet fördes söderut, och tillbaka kom guldstoft från floderna. På marknaderna betalade man ofta med kaurisnäckor, små blanka skal från havet söder om Indien. De var lätta att räkna och svåra att förfalska.',
 'Från omkring 1880 förändrades allt. Under kapplöpningen om Afrika delades nästan hela kontinenten upp mellan länder i Europa på bara 30 år. Människorna som bodde där fick inte vara med och bestämma, och de gamla handelsvägarna kom under kolonialmakternas kontroll.',
 ], [
  ch('q1', 'detail', 'Vilket språk talade folket i hamnstäderna?', ['Swahili', 'Arabiska', 'Grekiska', 'Latin'],
     'Folket i städerna talade swahili, ett språk från Afrika med många lånord från arabiska.', '{町|まち}の{人々|ひとびと}は、アラビア{語|ご}からの{外来語|がいらいご}が{多|おお}い、アフリカの{言語|げんご}であるスワヒリ{語|ご}を{話|はな}していました。'),
  ch('q2', 'usage', 'Vad betyder det att swahilikulturen växte fram ur ett kulturmöte?', ['Människor från olika kulturer träffades och påverkade varandra', 'Alla kom från samma land', 'Kulturen kom bara från Arabien', 'Man slutade handla med andra'],
     'Swahilikulturen växte fram ur ett kulturmöte: bönder och fiskare från Afrika levde vid kusten, och köpmän från Arabien, Persien och Indien kom dit med sina dhower.', 'スワヒリ{文化|ぶんか}は{異文化|いぶんか}の{出会|であ}いから{生|う}まれました。アフリカの{農民|のうみん}や{漁師|りょうし}が{海岸|かいがん}に{住|す}み、アラビア、ペルシア、インドの{商人|しょうにん}がダウ{船|せん}でやって{来|き}たのです。'),
  tf('q3', 'detail', 'Kryddnejlikorna på Zanzibar odlades av slavar.', True,
     'Där odlades kryddnejlikor på stora plantager, och arbetet gjordes av slavar.', 'そこでは{大|おお}きな{農園|のうえん}でクローブが{栽培|さいばい}され、その{仕事|しごと}は{奴隷|どれい}によって{行|おこな}われました。'),
  ch('q4', 'inference', 'Varför var kaurisnäckor bra som pengar?', ['De var lätta att räkna och svåra att förfalska', 'De var gjorda av guld', 'De fanns överallt i Sahara', 'De var mycket tunga'],
     'De var lätta att räkna och svåra att förfalska.', 'タカラガイは{数|かぞ}えやすく、{偽物|にせもの}を{作|つく}りにくかったのです。'),
  tf('q5', 'inference', 'Människorna i Afrika fick vara med och bestämma när kontinenten delades upp.', False,
     'Människorna som bodde där fick inte vara med och bestämma, och de gamla handelsvägarna kom under kolonialmakternas kontroll.', 'そこに{住|す}む{人々|ひとびと}は{決定|けってい}に{加|くわ}わることができず、{古|ふる}い{交易路|こうえきろ}は{植民地|しょくみんち}{支配国|しはいこく}の{管理|かんり}{下|か}に{置|お}かれました。'),
 ])
conv = ('Ni pratar om handel och kulturmöten i Afrikas historia.',
 ['Vilka kulturmöten har påverkat maten eller språket i Japan?', 'Varför tror du att salt var så värdefullt förr?', 'Vad tycker du om att använda skal som pengar?', 'Hur påverkar kolonialtiden Afrika i dag, tror du?'])
fd(422, 'swahilikusten-och-handeln-i-afrika', 'Swahilikusten och handeln i Afrika', 'スワヒリ{海岸|かいがん}とアフリカの{交易|こうえき}',
   'Lär dig hur handeln över havet och genom öknen förde samman Afrika med andra delar av världen och hur nya kulturer växte fram. Du kan också förklara hur kolonialtiden förändrade kontinenten.',
   '{海|うみ}や{砂漠|さばく}を{越|こ}える{交易|こうえき}が、アフリカを{世界|せかい}のほかの{地域|ちいき}とどのように{結|むす}びつけ、どのように{新|あたら}しい{文化|ぶんか}が{生|う}まれたかを{学|まな}びます。また、{植民地時代|しょくみんちじだい}が{大陸|たいりく}をどう{変|か}えたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'Afrika', 'handel'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.träsk.1', examples=[{'sv': 'Många ormar och fåglar lever i träsket.', 'ja': '{沼地|ぬまち}には、たくさんのヘビや{鳥|とり}がすんでいます。'}])
reading = ('Från regnskogen till högländerna', [
 'Mitt i Afrika ligger Kongobäckenet med en av världens största regnskogar. Det finns få vägar där, så floderna är de viktigaste vägarna. En flodbåt kan vara full av människor, säckar och djur, och resan mellan två städer kan ta flera dagar. Längs floderna finns stora träsk, där marken är blöt och vattnet står mellan växterna.',
 'Regnskogen minskar. Man hugger träd för att sälja timmer, och man bränner skog för att få mark att odla på. När skog försvinner på ett stort område och ingen ny skog planteras, kallas det avskogning. Det är ett problem för klimatet, eftersom träden lagrar kol som blir koldioxid när de bränns.',
 'Längre österut stiger landet. Där börjar Östafrikas högland, ett stort område som ligger högt över havet, med berg och slätter. Genom höglandet går Östafrikanska gravsänkan, en lång och djup dal som har bildats när jordskorpan har spruckit och marken i mitten har sjunkit. Längs gravsänkan ligger flera djupa sjöar och många vulkaner.',
 'Vissa vulkaner är aktiva, men många är slocknade. När en vulkan inte längre har utbrott kan regn och grundvatten fylla kratern. Då bildas en kratersjö, som ofta är rund och djup, med branta sidor runt omkring.',
 'Klimatet på höglandet är svalare än nere vid kusten, och jorden från vulkanerna är bördig. Därför passar det bra för odling. På sluttningarna i till exempel Etiopien och Kenya växer långa rader med kaffebuskar. Kaffebusken kommer ursprungligen från Etiopien.'],
 [ch('q1', 'detail', 'Varför är floderna viktiga i Kongobäckenet?', ['Det finns få vägar där', 'Floderna är mycket korta', 'Det regnar sällan där', 'Båtarna är billiga'],
     'Det finns få vägar där, så floderna är de viktigaste vägarna.', 'そこには{道路|どうろ}が{少|すく}ないので、{川|かわ}がいちばん{大切|たいせつ}な{道|みち}です。'),
  ch('q2', 'usage', 'Vad kallas det när skog försvinner och ingen ny skog planteras?', ['Avskogning', 'Timmer', 'Gravsänka', 'Träsk'],
     'När skog försvinner på ett stort område och ingen ny skog planteras, kallas det avskogning.', '{広|ひろ}い{範囲|はんい}で{森|もり}がなくなり、{新|あたら}しい{木|き}が{植|う}えられないことを「avskogning（{森林破壊|しんりんはかい}）」と{言|い}います。'),
  tf('q3', 'detail', 'Gravsänkan har bildats när marken har sjunkit mellan två delar av jordskorpan.', True,
     'Genom höglandet går Östafrikanska gravsänkan, en lång och djup dal som har bildats när jordskorpan har spruckit och marken i mitten har sjunkit.', '{地溝帯|ちこうたい}は、{地殻|ちかく}が{裂|さ}けて{真|ま}ん{中|なか}の{土地|とち}が{沈|しず}んでできた{谷|たに}です。'),
  ch('q4', 'inference', 'Var kan en kratersjö bildas?', ['I en vulkan som inte längre har utbrott', 'I en aktiv vulkan', 'I ett träsk', 'Mitt i en flod'],
     'När en vulkan inte längre har utbrott kan regn och grundvatten fylla kratern.', 'もう{噴火|ふんか}しない{火山|かざん}の{火口|かこう}に{水|みず}がたまって、{火口湖|かこうこ}ができます。'),
  tf('q5', 'inference', 'Kaffebusken kommer ursprungligen från Sydamerika.', False,
     'Kaffebusken kommer ursprungligen från Etiopien.', 'コーヒーの{木|き}は、もともとエチオピアから{来|き}たものです。')])
conv = ('Ni pratar om natur och liv i Afrika.',
 ['Skulle du vilja resa med en flodbåt i flera dagar? Varför eller varför inte?', 'Vad kan man göra för att stoppa avskogningen?',
  'Finns det kratersjöar eller slocknade vulkaner i Japan som du har besökt?', 'Dricker du kaffe? Vet du var ditt kaffe kommer ifrån?'])
fd(425, 'kongos-skogar-och-ostafrikas-hogland', 'Kongos skogar och Östafrikas högland', 'コンゴの{森|もり}と{東|ひがし}アフリカの{高地|こうち}',
   'Lär dig beskriva livet i regnskogen mitt i Afrika och förklara hur dalar, vulkaner och sjöar har bildats i Östafrikas högland.',
   'アフリカ{中部|ちゅうぶ}の{熱帯雨林|ねったいうりん}での{暮|く}らしを{説明|せつめい}し、{東|ひがし}アフリカの{高地|こうち}で{谷|たに}や{火山|かざん}、{湖|みずうみ}がどのようにできたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'afrika'])

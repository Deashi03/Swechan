import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Väntan på en ny cykel', [
 'Nils har beställt en ny cykel på nätet. På sidan stod det att cykeln skulle komma inom ett tidsspann på tre till fem dagar. Nu har det gått en vecka.',
 'Varje morgon äter han fil med flingor vid fönstret och tittar efter bilen med paketet. – Det känns som en evighet, säger han till sin sambo Elsa.',
 'Han ringer företaget. – Det dröjer tyvärr några dagar till, säger en kvinna. Vi har mycket att göra just nu. Det tar tid att få fram alla paket.',
 'Elsa skrattar. – Din gamla cykel har du haft i åratal. Då kan du väl vänta en vecka till? Nils håller med. Den gamla cykeln har hållit i femton år. Men nu är den för gammal.',
 'Till slut kommer paketet. Cykeln är fin. På ett papper står det: ”Garanti på ramen. Varaktighet: livstid.” – Den här cykeln får jag ha hela livet, säger Nils glad.',
 'Men glädjen blir kortvarig. Det börjar regna, och regnet håller på hela helgen. Han får vänta till måndag med att prova den.',
 ], [
  ch('q1', 'detail', 'När skulle cykeln komma, enligt sidan?', ['Inom tre till fem dagar', 'Inom en dag', 'Om en månad', 'Om femton år'],
     'På sidan stod det att cykeln skulle komma inom ett tidsspann på tre till fem dagar.', 'サイトには、{配達|はいたつ}には3〜5{日|にち}かかると{書|か}いてありました。'),
  ch('q2', 'usage', 'Vad menar Nils när han säger att det känns som en evighet?', ['Det känns som mycket lång tid.', 'Det går mycket fort.', 'Han tycker om att vänta.', 'Cykeln är för dyr.'],
     '– Det känns som en evighet, säger han till sin sambo Elsa.', '「evighet」は「{永遠|えいえん}」で、ここでは{待|ま}つ{時間|じかん}がとても{長|なが}く{感|かん}じられるという{意味|いみ}です。'),
  tf('q3', 'detail', 'Företaget säger att paketet kommer i dag.', False,
     '– Det dröjer tyvärr några dagar till, säger en kvinna.', 'あと{数日|すうじつ}かかると{言|い}われました。'),
  ch('q4', 'detail', 'Hur länge gäller garantin på ramen?', ['På livstid', 'I ett år', 'I fem dagar', 'I femton år'],
     'På ett papper står det: ”Garanti på ramen. Varaktighet: livstid.”', 'フレームには{一生|いっしょう}の{保証|ほしょう}がついています。'),
  tf('q5', 'inference', 'Nils cyklar på sin nya cykel samma helg.', False,
     'Han får vänta till måndag med att prova den.', '{雨|あめ}が{週末|しゅうまつ}ずっと{続|つづ}いたので、{月曜日|げつようび}まで{乗|の}れません。'),
 ])
conv = ('Ni pratar om att vänta och om saker som tar lång eller kort tid.',
 ['Vad känns som en evighet att vänta på?', 'Vad har du haft i åratal?', 'Vad tar tid att lära sig, tycker du?', 'Vad äter du till frukost? Har du provat fil?'])
v2(109, 'tidsspann-och-varaktighet', 'Tidsspann och varaktighet', '{期間|きかん}と{長|なが}さ',
   'Lär dig säga hur länge något håller på, hur lång tid det tar innan något händer och prata om att vänta.',
   '{何|なに}かがどれくらい{続|つづ}くか、{何|なに}かが{起|お}こるまでにどれくらいかかるかを{言|い}い、{待|ま}つことについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['tid', 'vardag'])

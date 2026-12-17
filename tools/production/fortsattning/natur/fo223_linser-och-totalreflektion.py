import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.samlingslins.1', examples=[
 {'sv': 'En samlingslins kan samla solens ljus i en liten punkt.', 'ja': '{凸|とつ}レンズは{太陽|たいよう}の{光|ひかり}を{小|ちい}さな{一点|いってん}に{集|あつ}めることができます。'},
 {'sv': 'Med två samlingslinser kan man se saker som är långt borta.', 'ja': '{凸|とつ}レンズを{二|ふた}つ{使|つか}えば、{遠|とお}くにあるものを{見|み}ることができます。'}])
reading = ('Ljusets vägar genom glas och luft', [
 'En lins är en bit glas eller plast som böjer ljuset. Det finns två huvudsorter. En samlingslins är konvex: den buktar utåt och är tjockast i mitten. Ljusstrålar som går igenom den samlas i en punkt, brännpunkten. Om man samlar solljus i brännpunkten kan ett papper bli så varmt att det börjar brinna.',
 'En spridningslins är i stället konkav. Den buktar inåt, är tunnast i mitten och sprider ut ljuset. Saker som man ser genom den ser mindre ut. Den som är närsynt har spridningslinser i sina glasögon, och den som är långsynt har samlingslinser. Också linsen i ögat är en samlingslins.',
 'När ljus går från glas eller vatten ut i luft, ändrar det riktning. Om ljuset kommer tillräckligt snett mot ytan, kommer inget ljus ut alls. Allt kastas tillbaka, och det kallas totalreflektion. Därför kan vattenytan se ut som en spegel om man tittar upp från under vattnet. Totalreflektion är också en del av förklaringen till att diamanter glittrar.',
 'Totalreflektion används i optiska fibrer, tunna trådar av glas som är tunnare än ett hårstrå. Ljuset kan inte komma ut ur tråden, utan går långa sträckor inne i den. På så sätt skickas internet mellan städer och länder.',
 'Luft kan också böja ljus. En varm sommardag är luften närmast vägen mycket varmare än luften ovanför. Ljuset från himlen böjs då upp mot ögat, och det ser ut som om det ligger vatten på vägen. Det kallas luftspegling.'],
 [ch('q1', 'detail', 'Var samlas ljuset efter en samlingslins?', ['I brännpunkten', 'I mitten av linsen', 'Vid kanterna av linsen', 'Framför linsen'],
     'Ljusstrålar som går igenom den samlas i en punkt, brännpunkten.', '{凸|とつ}レンズを{通|とお}った{光|ひかり}は、{焦点|しょうてん}という{一点|いってん}に{集|あつ}まります。'),
  ch('q2', 'usage', 'Vad betyder det att en lins är konkav?', ['Den buktar inåt och är tunnast i mitten', 'Den buktar utåt och är tjockast i mitten', 'Den är helt platt', 'Den samlar ljuset i en punkt'],
     'Den buktar inåt, är tunnast i mitten och sprider ut ljuset.', '{凹|おう}レンズは{内側|うちがわ}にへこんでいて、{真|ま}ん{中|なか}がいちばん{薄|うす}く、{光|ひかり}を{広|ひろ}げます。'),
  tf('q3', 'detail', 'Den som är närsynt har samlingslinser i sina glasögon.', False,
     'Den som är närsynt har spridningslinser i sina glasögon, och den som är långsynt har samlingslinser.', '{近視|きんし}の{人|ひと}の{眼鏡|めがね}には{凹|おう}レンズが{入|はい}っています。'),
  tf('q4', 'inference', 'Utan totalreflektion skulle ljuset komma ut ur en optisk fiber.', True,
     'Totalreflektion används i optiska fibrer, tunna trådar av glas som är tunnare än ett hårstrå.', '{光|ひかり}ファイバーでは{全反射|ぜんはんしゃ}のおかげで{光|ひかり}が{外|そと}に{出|で}ません。'),
  ch('q5', 'detail', 'Vad ser man vid en luftspegling på en varm väg?', ['Det ser ut som om det ligger vatten på vägen', 'En regnbåge över vägen', 'Snö på vägen', 'Två solar på himlen'],
     'Ljuset från himlen böjs då upp mot ögat, och det ser ut som om det ligger vatten på vägen.', '{空|そら}からの{光|ひかり}が{曲|ま}がって{目|め}に{届|とど}き、{道路|どうろ}に{水|みず}があるように{見|み}えます。')])
conv = ('Ni pratar om ljus, glasögon och optik i vardagen.',
 ['Använder du glasögon eller linser? Är du närsynt eller långsynt?', 'Har du sett en luftspegling någon gång? Var?',
  'Har ni internet via optisk fiber där du bor?', 'Var i vardagen ser du saker som glittrar i ljuset?'])
fo(223, 'linser-och-totalreflektion', 'Linser och totalreflektion', 'レンズと{全反射|ぜんはんしゃ}',
   'Lär dig förklara hur olika linser böjer ljuset och hur totalreflektion och luftspegling uppstår.',
   'さまざまなレンズが{光|ひかり}をどう{曲|ま}げるか、そして{全反射|ぜんはんしゃ}や{蜃気楼|しんきろう}がどのように{起|お}こるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'fysik', 'optik'])

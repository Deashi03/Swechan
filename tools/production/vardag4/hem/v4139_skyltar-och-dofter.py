import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Vägen till parfymeriet', [
 'Anna och Johan ska köpa en present till sin vän Maja. De kör in till stan, men det är svårt att hitta rätt. – Den här gatan är enkelriktad, säger Anna. Vi får inte köra in här, det står infart förbjuden.',
 'Johan svänger in på nästa gata, men det är en återvändsgata. Han måste vända och köra tillbaka. Till sist kommer de ut på en huvudled, och då har de företräde mot bilarna från de små gatorna.',
 'Utanför parfymeriet står en skylt: stannande förbjudet. – Jag kan inte ens släppa av dig här, säger Johan. De kör runt hörnet, men där är det parkering förbjuden. Till sist hittar de ett parkeringshus.',
 'I butiken testar Anna tre parfymer. Den första är söt och har mycket mysk. – Den är för intensiv, säger hon. Jag får ont i huvudet.',
 'Den andra doftar träigt, som en skog efter regn. Johan tycker om den. – Kommer doften att hålla i sig länge? frågar Anna. – Ja, hela dagen, säger mannen i butiken.',
 'De köper den träiga parfymen. När de kommer tillbaka till bilen doftar Johans tröja fortfarande skog.'],
 [ch('q1', 'usage', 'Vad betyder det att gatan är enkelriktad?', ['Man får bara köra åt ett håll.', 'Gatan tar slut.', 'Man får inte parkera där.', 'Gatan har företräde.'],
     '– Den här gatan är enkelriktad, säger Anna.', '「enkelriktad」は{一方通行|いっぽうつうこう}という{意味|いみ}で、{車|くるま}は{一|ひと}つの{方向|ほうこう}にしか{進|すす}めません。'),
  tf('q2', 'detail', 'Johan kan köra rakt fram på nästa gata.', False,
     'Han måste vända och köra tillbaka.', 'その{道|みち}は{行|い}き{止|ど}まりなので、ヨハンは{引|ひ}き{返|かえ}さなければなりません。'),
  ch('q3', 'inference', 'Varför kan Johan inte släppa av Anna utanför parfymeriet?', ['Det är stannande förbjudet där.', 'Det är en återvändsgata.', 'Gatan är enkelriktad.', 'Det finns ingen plats för bilen.'],
     'Utanför parfymeriet står en skylt: stannande förbjudet.', '{店|みせ}の{前|まえ}は{駐停車禁止|ちゅうていしゃきんし}なので、{人|ひと}を{降|お}ろすために{少|すこ}し{止|と}まることもできません。'),
  ch('q4', 'detail', 'Vad tycker Anna om den första parfymen?', ['Den är för intensiv.', 'Den doftar som en skog.', 'Den håller inte i sig.', 'Den är för svag.'],
     '– Den är för intensiv, säger hon.', '{最初|さいしょ}の{香水|こうすい}はムスクが{多|おお}くて{強|つよ}すぎるので、アンナは{頭|あたま}が{痛|いた}くなります。'),
  tf('q5', 'inference', 'Den träiga doften håller i sig länge.', True,
     'När de kommer tillbaka till bilen doftar Johans tröja fortfarande skog.', '{車|くるま}に{戻|もど}ってもヨハンのセーターはまだ{森|もり}の{香|かお}りがするので、{香|かお}りが{長|なが}もちすることがわかります。')])
conv = ('Ni pratar om att köra bil i stan och om dofter ni tycker om eller inte tycker om.',
 ['Vilka trafikskyltar är svåra att förstå i Sverige?', 'Var parkerar du när du åker in till stan?',
  'Tycker du om söta eller träiga dofter?', 'Finns det dofter som är för intensiva för dig?'])
v4(139, 'skyltar-och-dofter', 'Skyltar och dofter', '{標識|ひょうしき}と{香|かお}り',
   'Lär dig förstå vanliga skyltar om var man får köra och stanna, och beskriva hur en doft känns och hur länge den sitter kvar.',
   'どこを{走|はし}ってどこに{止|と}まってよいかを{示|しめ}す{標識|ひょうしき}を{理解|りかい}し、{香|かお}りの{感|かん}じやどのくらい{長|なが}もちするかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['trafik', 'handel'])

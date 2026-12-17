import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.metallglans.1', defSv='Det blanka utseende som metaller har när ytan är ren.')
fix('s.aktiveringsenergi.1', examples=[
 {'sv': 'Tändstickan ger den aktiveringsenergi som behövs för att träet ska börja brinna.', 'ja': 'マッチは、{木|き}が{燃|も}え{始|はじ}めるのに{必要|ひつよう}な{活性化|かっせいか}エネルギーを{与|あた}えます。'},
 {'sv': 'En katalysator sänker aktiveringsenergin.', 'ja': '{触媒|しょくばい}は{活性化|かっせいか}エネルギーを{下|さ}げます。'}])
reading = ('Varför är metaller som de är?', [
 'Metaller har flera egenskaper som många andra ämnen saknar. De glänser, de går att böja och de leder ström och värme. Alla dessa egenskaper kan förklaras med metallbindning, den bindning som håller ihop atomerna i en metall.',
 'I en metall lämnar atomerna ifrån sig sina valenselektroner. Kvar blir positiva metalljoner som sitter tätt i rader. Elektronerna rör sig fritt mellan jonerna, nästan som ett hav. De kallas fria elektroner, och de håller ihop jonerna som ett lim.',
 'När man kopplar en metalltråd till ett batteri, rör sig de fria elektronerna åt samma håll. Därför leder metaller ström. I en sladd finns koppartrådar, och runt dem sitter plast, som inte leder ström. De fria elektronerna ger också metallerna deras metallglans, eftersom de kastar tillbaka ljuset.',
 'Jonerna kan glida förbi varandra utan att bindningen går sönder. Därför kan man böja och forma metaller, till exempel vika aluminiumfolie runt en potatis. Ofta blandar man metaller för att få bättre egenskaper. Mässing är koppar blandat med en annan metall, och rostfritt stål är järn med andra metaller i, så att det inte rostar.',
 'Många metaller kan reagera med syret i luften, till exempel när järn rostar. Men en reaktion börjar inte alltid av sig själv, även om den sedan ger mycket energi. Först behövs lite energi, som kallas aktiveringsenergi. Ett papper brinner till exempel inte förrän man håller det i en låga.'],
 [ch('q1', 'detail', 'Vad håller ihop metalljonerna i en metall?', ['Fria elektroner', 'Plast', 'Syre', 'Vatten'],
     'De kallas fria elektroner, och de håller ihop jonerna som ett lim.', '{自由電子|じゆうでんし}が、のりのように{金属|きんぞく}イオンをつなぎとめています。'),
  ch('q2', 'usage', 'Vad betyder det att en metall leder ström?', ['Ström kan gå igenom den', 'Den gör ström själv', 'Den stoppar ström', 'Den blir varm av ljus'],
     'När man kopplar en metalltråd till ett batteri, rör sig de fria elektronerna åt samma håll.', '{電池|でんち}につなぐと{自由電子|じゆうでんし}が{同|おな}じ{方向|ほうこう}に{動|うご}き、{電流|でんりゅう}が{流|なが}れます。'),
  tf('q3', 'detail', 'Plasten runt koppartrådarna leder ström.', False,
     'I en sladd finns koppartrådar, och runt dem sitter plast, som inte leder ström.', '{銅線|どうせん}のまわりのプラスチックは{電気|でんき}を{通|とお}しません。'),
  tf('q4', 'inference', 'Utan fria elektroner skulle metaller inte glänsa på samma sätt.', True,
     'De fria elektronerna ger också metallerna deras metallglans, eftersom de kastar tillbaka ljuset.', '{金属光沢|きんぞくこうたく}は、{自由電子|じゆうでんし}が{光|ひかり}をはね{返|かえ}すことで{生|う}まれます。'),
  ch('q5', 'detail', 'Vad är mässing?', ['Koppar blandat med en annan metall', 'Rent järn', 'Rent aluminium', 'En sorts plast'],
     'Mässing är koppar blandat med en annan metall, och rostfritt stål är järn med andra metaller i, så att det inte rostar.', '{真鍮|しんちゅう}は{銅|どう}にほかの{金属|きんぞく}を{混|ま}ぜたものです。')])
conv = ('Ni pratar om metaller som ni använder varje dag.',
 ['Vilka saker av metall finns i ditt kök?', 'Varför tror du att man gör sladdar av koppar?',
  'Använder du aluminiumfolie när du lagar mat? Till vad?', 'Vilka metaller är vanliga i japanska hem?'])
fo(166, 'metallbindning', 'Metallbindning', '{金属結合|きんぞくけつごう}',
   'Lär dig förklara hur atomerna i en metall hålls ihop och varför metaller glänser, går att böja och leder ström.',
   '{金属|きんぞく}の{原子|げんし}がどのように{結|むす}びついているか、そしてなぜ{金属|きんぞく}が{光|ひか}り、{曲|ま}げられ、{電気|でんき}を{通|とお}すのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'kemi', 'metaller'])

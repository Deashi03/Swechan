import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från lertavlor till frihetskamp', [
 'Namnet Mesopotamien betyder ”landet mellan floderna”. Området ligger mellan floderna Eufrat och Tigris, där Irak ligger i dag. För mer än 5000 år sedan levde sumererna i södra Mesopotamien. De byggde några av världens första städer. Varje stad var en egen stadsstat med en kung och en egen gud, och mitt i staden stod ett tempel högst upp på en ziggurat.',
 'Sumererna var bland de första i världen som skrev. De tryckte in små märken i våt lera med en pinne, och deras sätt att skriva kallas kilskrift. Det var skrivare som skrev på lertavlorna. Först skrev de mest listor över säd och djur, men senare också brev, lagar och berättelser. Kung Hammurabi i Babylon lät skriva en lagsamling på en stor sten omkring 1750 före Kristus.',
 'Tusentals år senare kämpade människor i Sydasien för sin frihet. I början av 1900-talet styrdes Indien av Storbritannien, och allt fler ville att landet skulle bli självständigt. År 1919 sköt soldater från Storbritannien mot en stor grupp människor som inte hade några vapen i staden Amritsar. Hundratals dog, och massakern gjorde många indier ännu mer övertygade om att Storbritannien måste lämna landet.',
 'Gandhi ville kämpa utan våld. År 1930 ledde han en lång protestmarsch till havet, där han och de andra gjorde eget salt i stället för att betala skatt på det. Flera gånger gick han också i hungerstrejk för att få makthavarna att lyssna.',
 'År 1947 blev Indien självständigt, och landet delades samtidigt i Indien och Pakistan. Jawaharlal Nehru blev Indiens första premiärminister och ledde regeringen fram till 1964.',
 ], [
  ch('q1', 'detail', 'Vad stod högst upp på en ziggurat?', ['Ett tempel', 'Kungens palats', 'En stadsmur', 'En stor sten med lagar'],
     'Varje stad var en egen stadsstat med en kung och en egen gud, och mitt i staden stod ett tempel högst upp på en ziggurat.', '{町|まち}の{真|ま}ん{中|なか}には、ジッグラトの{頂上|ちょうじょう}に{神殿|しんでん}がありました。'),
  ch('q2', 'usage', 'Vad skrev man med kilskrift på?', ['Lertavlor', 'Papper', 'Vaxtavlor', 'Tyg'],
     'Det var skrivare som skrev på lertavlorna.', '{粘土板|ねんどばん}に{文字|もじ}を{書|か}いたのは{書記|しょき}でした。'),
  tf('q3', 'detail', 'Människorna i Amritsar hade vapen när soldaterna sköt.', False,
     'År 1919 sköt soldater från Storbritannien mot en stor grupp människor som inte hade några vapen i staden Amritsar.', '1919{年|ねん}、アムリトサルでイギリスの{兵士|へいし}が{武器|ぶき}を{持|も}たない{大勢|おおぜい}の{人々|ひとびと}を{撃|う}ちました。'),
  ch('q4', 'inference', 'Varför gick Gandhi i hungerstrejk?', ['För att få makthavarna att lyssna', 'För att han var sjuk', 'För att det inte fanns mat', 'För att han ville bli premiärminister'],
     'Flera gånger gick han också i hungerstrejk för att få makthavarna att lyssna.', 'ガンディーは、{権力者|けんりょくしゃ}に{耳|みみ}を{傾|かたむ}けさせるために、{何度|なんど}もハンガーストライキをしました。'),
  tf('q5', 'inference', 'Nehru ledde Indiens regering i mer än tio år.', True,
     'Jawaharlal Nehru blev Indiens första premiärminister och ledde regeringen fram till 1964.', 'ネルーはインドの{初代|しょだい}{首相|しゅしょう}になり、1964{年|ねん}まで{政府|せいふ}を{率|ひき}いました。'),
 ])
conv = ('Ni pratar om skrift och lagar i Mesopotamien och om kampen för Indiens frihet.',
 ['Varför tror du att människor började skriva just listor över säd och djur?', 'Vad tycker du om en lagsamling där straffet är detsamma som brottet?', 'Kan man förändra ett land utan våld? Vad tror du?', 'Vilka protester från historien känner du till i Japan?'])
fd(371, 'mesopotamien-och-indiens-frihetskamp', 'Mesopotamien och Indiens frihetskamp', 'メソポタミアとインドの{独立運動|どくりつうんどう}',
   'Lär dig hur sumererna byggde de första städerna och började skriva, och hur Indien mycket senare blev fritt från Storbritannien. Du kan också förklara hur man kan protestera utan våld.',
   'シュメール{人|じん}が{最初|さいしょ}の{都市|とし}を{築|きず}いて{文字|もじ}を{書|か}き{始|はじ}めたこと、そしてずっと{後|あと}にインドがイギリスから{独立|どくりつ}したことを{学|まな}びます。また、{暴力|ぼうりょく}を{使|つか}わずに{抗議|こうぎ}する{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'antiken', 'Indien'])

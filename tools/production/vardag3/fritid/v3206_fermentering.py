import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Surkål hos grannen', [
 'Naoko har alltid ätit fermenterad mat. Miso, sojasås och nattō är vardagsmat i Japan. I Sverige har hon upptäckt surkål, och nu vill hon lära sig att fermentera själv. Hennes granne Lars visar hur man gör.',
 '– Fermentering är en gammal metod, säger Lars. Det finns mjölksyrabakterier på grönsakerna. De gör maten sur, och då håller den länge. Först strimlar vi vitkålen fint. Sedan saltar vi den och knådar tills det kommer vätska.',
 'De trycker ner kålen i en ren glasburk. Kålen ska ligga helt under saltlaken, så Lars lägger en tyngd överst. Burken får stå i rumstemperatur. Efter ett par dagar syns små bubblor. Då har fermenteringen kommit i gång.',
 '– Det är inte samma sak som att lägga in gurka, förklarar Lars. Då häller man ättika och socker över grönsakerna. Mjölksyrade grönsaker blir sura av sig själva. Men man måste vara noga. Följ ett recept som du litar på, och ät inte maten om det växer mögel på den.',
 'Efter två veckor smakar de på surkålen. Den är syrlig och lite salt. – Nästa gång gör vi kimchi, säger Naoko. Det är koreansk fermenterad kål med chili och vitlök. – Och jag har börjat med kombucha, säger Lars. Det är fermenterat te med bubblor. På bordet står också en kaka med rosa glasyr. – Den är inte fermenterad, skrattar Lars.'],
 [ch('q1', 'detail', 'Vad vill Naoko lära sig?', ['Att fermentera själv', 'Att laga sojasås', 'Att baka bröd', 'Att odla vitkål'],
     'I Sverige har hon upptäckt surkål, och nu vill hon lära sig att fermentera själv.', 'ナオコは{自分|じぶん}で{発酵|はっこう}{食品|しょくひん}を{作|つく}れるようになりたいです。'),
  ch('q2', 'inference', 'Varför lägger Lars en tyngd överst i burken?', ['Kålen ska ligga under saltlaken', 'Burken ska inte ramla', 'Kålen ska bli varm', 'Locket är borta'],
     'Kålen ska ligga helt under saltlaken, så Lars lägger en tyngd överst.', 'キャベツが{塩水|しおみず}の{下|した}に{完全|かんぜん}につかるようにするためです。'),
  ch('q3', 'detail', 'Vad visar att fermenteringen har kommit i gång?', ['Det syns små bubblor', 'Kålen blir vit', 'Burken blir kall', 'Saltlaken försvinner'],
     'Efter ett par dagar syns små bubblor.', '{数日|すうじつ}たって{小|ちい}さな{泡|あわ}が{見|み}えたら、{発酵|はっこう}が{始|はじ}まっています。'),
  tf('q4', 'usage', 'När man lägger in gurka använder man ättika.', True,
     'Då häller man ättika och socker över grönsakerna.', 'きゅうりを{漬|つ}けるときは、{酢|す}と{砂糖|さとう}を{使|つか}います。{乳酸発酵|にゅうさんはっこう}とは{違|ちが}います。'),
  tf('q5', 'detail', 'Lars säger att man kan äta maten även om det växer mögel på den.', False,
     'Följ ett recept som du litar på, och ät inte maten om det växer mögel på den.', 'カビが{生|は}えていたら{食|た}べてはいけません。')])
conv = ('Ni pratar om fermenterad mat som ni äter och om ni har provat att göra den själva.',
 ['Vilken fermenterad mat äter du ofta?', 'Hur skulle du förklara miso eller nattō för en svensk?',
  'Har du smakat surkål, kimchi eller kombucha? Vad tyckte du?', 'Skulle du vilja fermentera hemma? Vad skulle du börja med?'])
v3(206, 'fermentering', 'Fermentering', '{発酵|はっこう}',
   'Lär dig berätta hur man fermenterar mat hemma, förklara skillnaden mellan mjölksyrad och inlagd mat och jämföra svensk, koreansk och japansk fermenterad mat.',
   '{家|いえ}で{食|た}べ{物|もの}を{発酵|はっこう}させる{方法|ほうほう}を{話|はな}し、{乳酸発酵|にゅうさんはっこう}と{酢漬|すづ}けの{違|ちが}いを{説明|せつめい}し、スウェーデン、{韓国|かんこく}、{日本|にほん}の{発酵|はっこう}{食品|しょくひん}を{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['mat', 'hobby', 'fermentering'])

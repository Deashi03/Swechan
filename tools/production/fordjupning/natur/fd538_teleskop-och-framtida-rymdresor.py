import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att se längre och resa längre', [
 'När Galileo Galilei riktade ett teleskop mot himlen år 1609, var det ett linsteleskop. Det samlar ljuset med en lins längst fram. Med det såg han bland annat månens berg och fyra månar runt Jupiter. Senare byggde Isaac Newton ett spegelteleskop, som samlar ljuset med en böjd spegel i stället. En stor spegel är lättare att bygga än en stor lins, och därför är nästan alla stora teleskop i dag spegelteleskop.',
 'Teleskop är inte bara till för forskare. Många amatörastronomer har ett eget teleskop hemma och tittar på planeter, stjärnhopar och galaxer en klar natt. Vissa amatörastronomer har till och med upptäckt nya kometer.',
 'För att veta vad en stjärna består av använder man spektroskopi. Man delar upp ljuset i ett spektrum, som i en regnbåge. Varje ämne lämnar sina egna mörka linjer i spektrumet, och därför kan man se vilka ämnen som finns i en stjärna långt borta.',
 'Rymden skickar också ut radiovågor. Dem tar man emot med ett radioteleskop, som ofta ser ut som en enorm parabolantenn. I Onsala i Halland finns flera radioteleskop. Forskare har också använt radioteleskop för att lyssna efter signaler från utomjordiska civilisationer, men hittills utan att höra något.',
 'Samtidigt blir det lättare att resa ut i rymden. Förr användes varje raket bara en gång, men i dag finns det återanvändbara raketer som landar igen och kan skjutas upp på nytt. Det gör resorna billigare. Några få rymdturister har redan betalat stora summor för en kort resa. Flera länder planerar också en månbas, där människor ska kunna bo och arbeta under längre tid.'],
 [ch('q1', 'detail', 'Vad såg Galileo med sitt linsteleskop?', ['Månens berg och fyra månar runt Jupiter', 'En planet runt en annan stjärna', 'Radiovågor från rymden', 'En galax långt borta'],
     'Med det såg han bland annat månens berg och fyra månar runt Jupiter.', 'ガリレオは{月|つき}の{山|やま}や、{木星|もくせい}のまわりの4つの{衛星|えいせい}を{見|み}ました。'),
  ch('q2', 'inference', 'Varför är nästan alla stora teleskop i dag spegelteleskop?', ['En stor spegel är lättare att bygga än en stor lins', 'Speglar är billigare att köpa i affären', 'Linser fungerar inte på natten', 'Newton bestämde det'],
     'En stor spegel är lättare att bygga än en stor lins, och därför är nästan alla stora teleskop i dag spegelteleskop.', '{大|おお}きな{鏡|かがみ}は{大|おお}きなレンズより{作|つく}りやすいので、{今|いま}の{大型望遠鏡|おおがたぼうえんきょう}はほとんどが{反射望遠鏡|はんしゃぼうえんきょう}です。'),
  tf('q3', 'detail', 'Amatörastronomer har aldrig upptäckt något nytt.', False,
     'Vissa amatörastronomer har till och med upptäckt nya kometer.', '{新|あたら}しい{彗星|すいせい}を{発見|はっけん}したアマチュア{天文家|てんもんか}もいます。'),
  ch('q4', 'usage', 'Vad kan man ta reda på med spektroskopi?', ['Vilka ämnen som finns i en stjärna', 'Hur långt det är till månen', 'Hur gammal en raket är', 'Var en månbas ska ligga'],
     'Varje ämne lämnar sina egna mörka linjer i spektrumet, och därför kan man se vilka ämnen som finns i en stjärna långt borta.', '{物質|ぶっしつ}ごとにスペクトルに{特有|とくゆう}の{暗|くら}い{線|せん}が{現|あらわ}れるので、{遠|とお}くの{星|ほし}にどんな{物質|ぶっしつ}があるかがわかります。'),
  tf('q5', 'inference', 'Återanvändbara raketer gör det billigare att resa ut i rymden.', True,
     'Det gör resorna billigare.', '{再使用|さいしよう}できるロケットのおかげで、{宇宙|うちゅう}への{旅|たび}は{安|やす}くなります。')])
conv = ('Ni pratar om teleskop, om liv på andra planeter och om att resa i rymden.',
 ['Har du tittat genom ett teleskop? Vad såg du?', 'Tror du att det finns utomjordiskt liv? Varför?',
  'Skulle du vilja bli rymdturist om det var billigt?', 'Vad skulle vara det bästa och det svåraste med att bo på en månbas?'])
fd(538, 'teleskop-och-framtida-rymdresor', 'Teleskop och framtida rymdresor', '{望遠鏡|ぼうえんきょう}と{未来|みらい}の{宇宙旅行|うちゅうりょこう}',
   'Lär dig beskriva olika sorters teleskop och vad man kan lära sig med dem, och diskutera hur resor i rymden kan se ut i framtiden.',
   'さまざまな{望遠鏡|ぼうえんきょう}と、それで{何|なに}がわかるかを{説明|せつめい}し、{未来|みらい}の{宇宙旅行|うちゅうりょこう}がどうなるかについて{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['astronomi', 'rymdfart'])

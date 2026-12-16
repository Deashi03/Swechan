import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En vecka full av datum', [
 'Karin sitter vid köksbordet med en kopp kaffe och sin kalender. Den här veckan finns det många saker som måste göras i tid.',
 'Först ser hon att två böcker från biblioteket skulle ha lämnats tillbaka i förrgår. Biblioteket i hennes stad tar en förseningsavgift för varje dag. Hon lägger böckerna i väskan direkt.',
 'Sedan kommer hon på att hennes busskort går ut på söndag. Efter det är det inte giltigt längre, så hon måste ladda det senast lördag.',
 'Det svåraste är en ansökan till en kurs i svenska. Sista dag att skicka in den är på fredag, men hon har inte skrivit klart sin text. Hon mejlar skolan och frågar om hon kan få anstånd.',
 'Svaret kommer på eftermiddagen: – Tyvärr kan vi inte ändra tidsfristen. Men du kan skicka in texten en vecka senare, om själva ansökan kommer in i tid.',
 'Karin skickar ansökan samma kväll. Sedan stryker hon tre saker i kalendern och tar en ny kopp kaffe.',
 ], [
  ch('q1', 'detail', 'När skulle böckerna ha lämnats tillbaka?', ['I förrgår', 'I går', 'I dag', 'På söndag'],
     'Först ser hon att två böcker från biblioteket skulle ha lämnats tillbaka i förrgår.', '{図書館|としょかん}の{本|ほん}はおととい{返|かえ}すはずでした。'),
  tf('q2', 'detail', 'Busskortet är giltigt efter söndag.', False,
     'Efter det är det inte giltigt längre, så hon måste ladda det senast lördag.', 'バスカードは{日曜日|にちようび}で{期限|きげん}が{切|き}れ、そのあとはもう{有効|ゆうこう}ではありません。'),
  ch('q3', 'usage', 'Vad ber Karin skolan om när hon frågar om anstånd?', ['Mer tid', 'Mer pengar', 'En ny kurs', 'En ny lärare'],
     'Hon mejlar skolan och frågar om hon kan få anstånd.', '「anstånd」は{期限|きげん}の{延長|えんちょう}、つまりもっと{時間|じかん}をもらうことです。'),
  ch('q4', 'detail', 'Vad måste Karin skicka in på fredag?', ['Själva ansökan', 'Hela texten', 'Böckerna', 'Busskortet'],
     'Men du kan skicka in texten en vecka senare, om själva ansökan kommer in i tid.', '{文章|ぶんしょう}は1{週間|しゅうかん}{遅|おく}れてもいいですが、{申込書|もうしこみしょ}そのものは{期限内|きげんない}に{出|だ}す{必要|ひつよう}があります。'),
  tf('q5', 'inference', 'Karin hinner med det viktigaste den här veckan.', True,
     'Karin skickar ansökan samma kväll.', 'カリンはその{日|ひ}の{夜|よる}に{申込書|もうしこみしょ}を{送|おく}り、{大事|だいじ}なことを{期限内|きげんない}に{済|す}ませました。'),
 ])
conv = ('Ni pratar om datum och tider som man måste komma ihåg i vardagen.',
 ['Hur kommer du ihåg viktiga datum: i en app, i en kalender eller på något annat sätt?', 'Har du någon gång fått betala en förseningsavgift?', 'Vad gör du om du inte hinner klart i tid?', 'Är man noga med tidsfrister i Japan? Och i Sverige?'])
v2(44, 'tidsfrister-och-deadlines', 'Tidsfrister och deadlines', '{期限|きげん}と{締|し}め{切|き}り',
   'Lär dig förstå och säga när något måste vara klart, vad som händer om man är för sen och hur man ber om mer tid.',
   'いつまでに{何|なに}かを{済|す}ませなければならないか、{遅|おく}れるとどうなるか、どうやって{期限|きげん}の{延長|えんちょう}を{頼|たの}むかを{理解|りかい}し、{言|い}えるようになります。',
   'B1', reading, conv, tags=['vardag', 'tid', 'papper'])

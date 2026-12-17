import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *

reading = ('Ändringar i veckan', [
 'Anders öppnar mejlen på måndag morgon. Det första är från skolan där hans dotter går: ”Vi senarelägger föräldramötet på tisdag till klockan nitton på grund av en personalfest.” Anders skriver in den nya tiden i kalendern.',
 'Nästa mejl kommer från simhallen: ”Simskolan är inställd i veckan. Bassängen är stängd tills vidare på grund av ett fel på pumpen.” Ingen vet när den öppnar igen.',
 'Sedan ringer hans chef. Kundmötet på fredag har blivit uppskjutet, men nu finns det en ny tid. – Det framflyttade mötet blir nästa onsdag, säger hon. Men lunchen på torsdag tidigarelägger vi till halv tolv, så att alla hinner till tåget.',
 'På eftermiddagen sitter Anders vid datorn när han plötsligt kommer på att han har glömt något. Han hade lovat att ringa sin mamma i helgen. Han påminde sig flera gånger i söndags, men ändå glömde han det. Han ringer henne direkt.',
 'Mamma vill fråga om en gammal granne. Anders kan först inte dra sig till minnes vad han hette. Efter en stund kommer han ihåg: Olle! – Kan vi flytta fram vårt samtal till i kväll? frågar han. Jag har ett möte nu.',
 ], [
  ch('q1', 'detail', 'Vad händer med föräldramötet?', ['Det blir senare samma dag.', 'Det blir inställt.', 'Det blir tidigare.', 'Det flyttas till nästa vecka.'],
     '”Vi senarelägger föräldramötet på tisdag till klockan nitton på grund av en personalfest.”', '{保護者会|ほごしゃかい}は{同|おな}じ{日|ひ}の19{時|じ}に{遅|おく}らされます。'),
  ch('q2', 'usage', 'Vad betyder det att bassängen är stängd tills vidare?', ['Ingen vet när den öppnar igen.', 'Den öppnar i morgon.', 'Den är stängd för alltid.', 'Den är bara stängd på kvällen.'],
     'Ingen vet när den öppnar igen.', '「tills vidare」は、いつまた{開|あ}くかわからないという{意味|いみ}です。'),
  tf('q3', 'detail', 'Kundmötet har fått en ny tid.', True,
     '– Det framflyttade mötet blir nästa onsdag, säger hon.', '{延期|えんき}された{会議|かいぎ}は{来週|らいしゅう}の{水曜日|すいようび}になりました。'),
  tf('q4', 'inference', 'Lunchen på torsdag blir senare än planerat.', False,
     'Men lunchen på torsdag tidigarelägger vi till halv tolv, så att alla hinner till tåget.', '{木曜日|もくようび}の{昼食|ちゅうしょく}は11{時|じ}{半|はん}に{早|はや}められます。'),
  ch('q5', 'detail', 'Vad har Anders glömt?', ['Att ringa sin mamma', 'Föräldramötet', 'Simskolan', 'Kundmötet'],
     'Han hade lovat att ringa sin mamma i helgen.', 'アンデシュは{週末|しゅうまつ}にお{母|かあ}さんに{電話|でんわ}すると{約束|やくそく}していました。'),
 ])
conv = ('Ni pratar om planer som ändras.',
 ['Vad gör du när ett möte eller en aktivitet blir inställd?', 'Hur påminner du dig om saker som du inte får glömma?', 'Har du skjutit upp något som du borde ha gjort?', 'Hur säger man artigt i Japan att man vill ändra en tid?'])
v3(263, 'skjuta-upp-och-flytta-fram', 'Skjuta upp och flytta fram', '{延期|えんき}と{日時|にちじ}の{変更|へんこう}',
   'Lär dig förstå meddelanden om ändrade tider och be om att få flytta en tid, och berätta när du har glömt något.',
   '{時間|じかん}の{変更|へんこう}についてのお{知|し}らせを{理解|りかい}し、{予定|よてい}の{変更|へんこう}を{頼|たの}んだり、{何|なに}かを{忘|わす}れたことを{伝|つた}えたりできるようになります。',
   'B2', reading, conv, tags=['vardag', 'tid', 'planer'])

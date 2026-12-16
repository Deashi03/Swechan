import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En ny tid hos tandläkaren', [
 'Det är tisdag morgon. Hiroshi sitter vid köksbordet och äter en smörgås med två ostskivor. På väggen hänger en gammal analog klocka, men han tittar på den digitala klockan i mobilen. Den är tio i åtta.',
 'Han ser ett sms: ”Påminnelse: Du har en tid hos tandläkaren på torsdag klockan 10.00.” Men på torsdag har han ett viktigt möte på jobbet. Han måste boka om.',
 'Han ringer tandläkarens tidsbokning. – Hej, jag behöver en ombokning, säger han. – Har du ditt bokningsnummer? frågar kvinnan. Hiroshi läser upp numret från meddelandet.',
 '– Tyvärr är vi fullbokade resten av veckan, säger hon. Tidigast kan du komma på måndag. Kan jag föreslå måndag klockan åtta?',
 '– Klockan åtta passar bra, säger Hiroshi. Då hinner jag till jobbet efteråt. – Bra. Ombokningen är gratis, eftersom du ringer mer än en dag innan.',
 'Hiroshi skriver in den nya tiden i mobilen. Sedan tittar han på den gamla klockan på väggen igen och springer till bussen.',
 ], [
  ch('q1', 'detail', 'Vad äter Hiroshi till frukost?', ['En smörgås med två ostskivor', 'Fil med flingor', 'Rostat bröd med sylt', 'Ingenting'],
     'Hiroshi sitter vid köksbordet och äter en smörgås med två ostskivor.', 'ヒロシはスライスチーズを2{枚|まい}のせたパンを{食|た}べています。'),
  ch('q2', 'inference', 'Varför måste Hiroshi boka om?', ['Han har ett viktigt möte på torsdag.', 'Han är sjuk.', 'Tandläkaren är fullbokad.', 'Han har glömt tiden.'],
     'Men på torsdag har han ett viktigt möte på jobbet.', '{木曜日|もくようび}に{仕事|しごと}で{大切|たいせつ}な{会議|かいぎ}があるからです。'),
  ch('q3', 'detail', 'Vad frågar kvinnan efter?', ['Hans bokningsnummer', 'Hans adress', 'Hans ålder', 'Hans mejl'],
     '– Har du ditt bokningsnummer? frågar kvinnan.', '{受付|うけつけ}の{女性|じょせい}は{予約番号|よやくばんごう}を{尋|たず}ねます。'),
  ch('q4', 'usage', 'Vad betyder det att Hiroshi kan komma tidigast på måndag?', ['Han kan inte komma före måndag.', 'Han måste komma före måndag.', 'Han kan komma när han vill.', 'Han kan komma på söndag.'],
     'Tidigast kan du komma på måndag.', '「tidigast」は「{早|はや}くても」という{意味|いみ}で、{月曜日|げつようび}より{前|まえ}には{行|い}けません。'),
  tf('q5', 'detail', 'Hiroshi måste betala för ombokningen.', False,
     'Ombokningen är gratis, eftersom du ringer mer än en dag innan.', '{前日|ぜんじつ}より{前|まえ}に{電話|でんわ}したので、{予約変更|よやくへんこう}は{無料|むりょう}です。'),
 ])
conv = ('Ni pratar om att boka och ändra tider, till exempel hos tandläkaren.',
 ['Bokar du tider på nätet eller per telefon?', 'Har du behövt boka om en tid? Varför?', 'Har du en analog eller en digital klocka hemma?', 'Hur ofta går man till tandläkaren i Japan?'])
v2(151, 'boka-och-andra-en-tid', 'Boka och ändra en tid', '{予約|よやく}をする・{変更|へんこう}する',
   'Lär dig boka om en tid i telefon: förklara varför, ge ditt bokningsnummer och komma överens om en ny tid.',
   '{電話|でんわ}で{予約|よやく}を{変更|へんこう}できるようになります。{理由|りゆう}を{説明|せつめい}し、{予約番号|よやくばんごう}を{伝|つた}え、{新|あたら}しい{時間|じかん}を{決|き}めます。',
   'B1', reading, conv, tags=['vardag', 'tid', 'telefon'])

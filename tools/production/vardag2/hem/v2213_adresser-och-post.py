import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Yuki har flyttat', [
 'Yuki har flyttat till en ny lägenhet i Uppsala. Nu måste hon ändra sin hemadress hos banken, på jobbet och hos alla vänner.',
 'Hon skickar ett meddelande till sin kompis Sofia: ”Min nya gatuadress är Kungsgatan 12. Huset har två uppgångar, och jag bor i uppgång B. Mitt lägenhetsnummer är 1302, alltså tre trappor upp.”',
 'Sofia svarar: ”Vad har du för postnummer? Jag vill skicka ett kort till dig.” Yuki skriver numret med fem siffror och lägger till ett hjärta.',
 'Samma kväll vill Yuki köpa te. Hon tycker om en liten affär i stan, där man kan köpa te i lösvikt och välja själv hur mycket man vill ha. På affärens hemsida står det två adresser.',
 'Besöksadressen är en gata i centrum, där man kan gå in och handla. Postadressen är en postbox, för dit kommer alla brev till företaget. Yuki beställer te och skriver sin nya adress.',
 'En vecka senare kommer ett paket. Det är rätt adresserat, med uppgång B och lägenhetsnummer. – Vad bra, tänker Yuki. Nu hittar posten mig.',
 ], [
  ch('q1', 'detail', 'Vilken uppgång bor Yuki i?', ['Uppgång B', 'Uppgång A', 'Uppgång C', 'Uppgång 12'],
     'Huset har två uppgångar, och jag bor i uppgång B.', 'ユキはB{棟|とう}の{入|い}り{口|ぐち}の{方|ほう}に{住|す}んでいます。'),
  ch('q2', 'inference', 'Vad visar lägenhetsnumret 1302?', ['Att hon bor tre trappor upp', 'Att hon bor längst ner', 'Hennes postnummer', 'Hur många rum hon har'],
     'Mitt lägenhetsnummer är 1302, alltså tre trappor upp.', '{部屋|へや}{番号|ばんごう}の{最初|さいしょ}の{二|ふた}つの{数字|すうじ}が{階|かい}を{示|しめ}し、13は「{三階|さんがい}{上|うえ}」という{意味|いみ}です。'),
  tf('q3', 'usage', 'I affären köper man alltid färdiga paket med te.', False,
     'Hon tycker om en liten affär i stan, där man kan köpa te i lösvikt och välja själv hur mycket man vill ha.', 'その{店|みせ}では、お{茶|ちゃ}を{量|はか}り{売|う}りで{買|か}えて、{量|りょう}を{自分|じぶん}で{選|えら}べます。'),
  ch('q4', 'detail', 'Vart ska man skicka brev till affären?', ['Till postboxen', 'Till besöksadressen', 'Till Yukis adress', 'Till banken'],
     'Postadressen är en postbox, för dit kommer alla brev till företaget.', '{会社|かいしゃ}への{手紙|てがみ}はすべて{私書箱|ししょばこ}に{届|とど}きます。'),
  tf('q5', 'detail', 'Paketet kommer till fel adress.', False,
     'Det är rätt adresserat, med uppgång B och lägenhetsnummer.', '{荷物|にもつ}の{宛名|あてな}は{正|ただ}しく{書|か}かれていました。'),
 ])
conv = ('Du har flyttat och ska berätta din nya adress.',
 ['Hur skriver man en adress i Sverige?', 'Vem måste du berätta för när du flyttar?', 'Brukar du handla något i lösvikt?', 'Hur skiljer sig adresser i Japan och i Sverige?'])
v2(213, 'adresser-och-post', 'Adresser och post', '{住所|じゅうしょ}と{郵便|ゆうびん}',
   'Lär dig berätta din adress på svenska, förstå lägenhetsnummer och skilja mellan ett företags olika adresser.',
   'スウェーデン{語|ご}で{住所|じゅうしょ}を{伝|つた}え、{部屋|へや}{番号|ばんごう}を{理解|りかい}し、{会社|かいしゃ}のいろいろな{住所|じゅうしょ}を{区別|くべつ}できるようになります。',
   'B1', reading, conv, tags=['post', 'adress', 'flytt'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.tomte.1', defSv='En liten figur med röd mössa i svensk folktro; tomten kommer med julklappar.')
reading = ('Kenjis första svenska jul', [
 'Kenji kommer från Osaka och har bott i Sverige i två år. Hans flickvän Anna har en stor familj. Varje vecka äter de söndagsmiddag hos hennes föräldrar, och Kenji brukar följa med.',
 'I december står det en adventsljusstake i fönstret. Fyra söndagar före jul tänder Annas pappa det första ljuset. – Så här gör vi varje år, säger han.',
 'På julafton samlas hela släkten hos Annas föräldrar. Allt är traditionsenligt. Vid lunch äter de dopp i grytan, och på kvällen äter de en stor familjemiddag med många sorters mat.',
 'Efter middagen knackar det på dörren, och tomten kommer in med en säck julklappar. Annas lilla brorson tror att det är en riktig tomte, men Kenji ser att det är Annas morbror. Kenji får en burk med hembakade kakor av Annas mamma.',
 '– I Japan firar vi inte jul så här, säger Kenji. Där är nyår den stora festen för familjen. Nästa år vill han bjuda Annas familj på japansk nyårsmat.'],
 [ch('q1', 'detail', 'När äter Annas familj söndagsmiddag?', ['Varje vecka', 'Varje år', 'Bara på julafton', 'En gång i månaden'],
     'Varje vecka äter de söndagsmiddag hos hennes föräldrar, och Kenji brukar följa med.', 'アンナの{家族|かぞく}は{毎週|まいしゅう}、{両親|りょうしん}の{家|いえ}で{日曜日|にちようび}の{夕食|ゆうしょく}を{食|た}べます。'),
  tf('q2', 'detail', 'Annas pappa tänder alla fyra ljusen på en gång.', False,
     'Fyra söndagar före jul tänder Annas pappa det första ljuset.', 'クリスマスの4{週|しゅう}{前|まえ}の{日曜日|にちようび}には、{最初|さいしょ}のろうそく1{本|ぽん}だけに{火|ひ}をつけます。'),
  ch('q3', 'usage', 'Vad äter de vid lunch på julafton?', ['Dopp i grytan', 'Japansk nyårsmat', 'Hembakade kakor', 'Söndagsmiddag'],
     'Vid lunch äter de dopp i grytan, och på kvällen äter de en stor familjemiddag med många sorters mat.', 'イブのお{昼|ひる}には「dopp i grytan」を{食|た}べます。'),
  tf('q4', 'inference', 'Tomten är egentligen en person i Annas familj.', True,
     'Annas lilla brorson tror att det är en riktig tomte, men Kenji ser att det är Annas morbror.', 'トムテの{正体|しょうたい}はアンナのおじさんです。'),
  ch('q5', 'inference', 'Vilken fest är störst för familjen i Japan, enligt Kenji?', ['Nyår', 'Jul', 'Midsommar', 'Påsk'],
     'Där är nyår den stora festen för familjen.', 'ケンジによると、{日本|にほん}では{正月|しょうがつ}が{家族|かぞく}の{大|おお}きな{行事|ぎょうじ}です。')])
conv = ('Ni pratar om traditioner i familjen.',
 ['Vad gör din familj varje år?', 'Hur firar man nyår i Japan? Och jul?',
  'Vilken mat hör till högtiderna i din familj?', 'Är det vanligt med en söndagsmiddag eller familjemiddag i Japan?'])
vd(208, 'forsta-julen-hos-en-svensk-familj', 'Första julen hos en svensk familj', 'スウェーデンの{家庭|かてい}で{初|はじ}めてのクリスマス',
   'Lär dig berätta om traditioner som en familj har varje år, och jämföra svenska och japanska högtider.',
   '{家族|かぞく}が{毎年|まいとし}{行|おこな}う{伝統|でんとう}について{話|はな}し、スウェーデンと{日本|にほん}の{祝日|しゅくじつ}を{比|くら}べられるようになります。',
   'B1', reading, conv, tags=['familj', 'traditioner', 'jul'])

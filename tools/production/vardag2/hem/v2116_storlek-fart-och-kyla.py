import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En utflykt till sjön', [
 'Det är söndag morgon. Erik dukar fram frukost: bröd, ost, ägg och fil. Aiko häller upp te åt sig själv och mjölk åt barnen.',
 'Leo sitter redan vid bordet med sitt nya tåg i miniatyr. Det har pyttesmå vagnar, inte större än en tumme. – Det är ett riktigt tåg, fast i liten storlek, säger han.',
 'Efter frukosten åker familjen till en sjö utanför stan. Men det är mycket trafik, och bilarna kör i snigelfart. – Det går fortare att gå, suckar Mia.',
 'Vid sjön står en gigantisk ek. Den är så stor att alla fyra inte kan nå runt den med armarna. – Den är säkert flera hundra år gammal, säger Erik.',
 'Leo springer i full fart ner till vattnet och sätter i en fot. – Det är iskallt! skriker han och springer tillbaka.',
 'På vägen hem är trafiken borta, och bilen håller en jämn fart. Leo somnar med sitt lilla tåg i handen. – Det var en enorm skillnad mot i morse, säger Aiko.',
 ], [
  ch('q1', 'detail', 'Vad gör Aiko vid frukosten?', ['Hon häller upp te och mjölk.', 'Hon dukar fram maten.', 'Hon leker med tåget.', 'Hon kör bilen.'],
     'Aiko häller upp te åt sig själv och mjölk åt barnen.', 'アイコは{自分|じぶん}にお{茶|ちゃ}を、{子|こ}どもたちに{牛乳|ぎゅうにゅう}を{注|つ}ぎます。'),
  ch('q2', 'usage', 'Vad betyder det att Leos tåg är i miniatyr?', ['Det ser ut som ett riktigt tåg men är mycket mindre.', 'Det är mycket gammalt.', 'Det är trasigt.', 'Det går mycket fort.'],
     '– Det är ett riktigt tåg, fast i liten storlek, säger han.', '「miniatyr」は、{本物|ほんもの}そっくりで、ずっと{小|ちい}さいものです。'),
  tf('q3', 'detail', 'På vägen till sjön går trafiken fort.', False,
     'Men det är mycket trafik, och bilarna kör i snigelfart.', '{車|くるま}が{多|おお}く、のろのろとしか{進|すす}みません。'),
  ch('q4', 'detail', 'Vad står vid sjön?', ['En gigantisk ek', 'Ett litet hus', 'Ett tåg', 'En stor bil'],
     'Vid sjön står en gigantisk ek.', '{湖|みずうみ}のそばには{巨大|きょだい}なオークの{木|き}があります。'),
  tf('q5', 'inference', 'Leo tycker inte om att stå i vattnet.', True,
     '– Det är iskallt! skriker han och springer tillbaka.', '{水|みず}が{氷|こおり}のように{冷|つめ}たいので、レオはすぐに{戻|もど}ってきます。'),
 ])
conv = ('Ni pratar om stora och små saker, om fart och om kyla.',
 ['Vad är det största du har sett i naturen?', 'Har du samlat på något i miniatyr?', 'Var går trafiken i snigelfart där du bor?', 'Har du badat i iskallt vatten?'])
v2(116, 'storlek-fart-och-kyla', 'Storlek, fart och kyla', '{大|おお}きさ、スピード、{冷|つめ}たさ',
   'Lär dig beskriva hur stort eller litet något är, hur fort det går och hur kallt det är, med starka och vardagliga ord.',
   '{強|つよ}い{言葉|ことば}やくだけた{言葉|ことば}を{使|つか}って、{物|もの}の{大|おお}きさや{小|ちい}ささ、スピード、{冷|つめ}たさを{表|あらわ}せるようになります。',
   'B1', reading, conv, tags=['beskriva', 'natur', 'familj'])

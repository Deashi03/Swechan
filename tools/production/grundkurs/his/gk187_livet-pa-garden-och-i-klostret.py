import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "anställd", "nedsättande" och "bakverk" lärs inte ut före modulen; biskop, domkyrka, helgon, pilgrim m.fl. kommer i tiomodul 194.
fix('s.piga.1', explanation={'sv': 'Drängar och pigor var vanliga i Sverige ända in på 1900-talet. De var ofta unga och fick arbete för ett år i taget. I dag låter ordet piga gammaldags, och det är inte snällt att använda det om en person.',
    'ja': '{作男|さくおとこ}や{下女|げじょ}は、スウェーデンでは1900{年代|ねんだい}になってもよく{見|み}られました。たいてい{若|わか}く、{一年|いちねん}ずつ{雇|やと}われていました。{今|いま}では「piga」は{古|ふる}めかしい{言葉|ことば}で、{人|ひと}に{対|たい}して{使|つか}うのは{失礼|しつれい}です。'})
fix('s.munk.2', defSv='En rund, söt bulle som man steker i fett och har socker på. En del munkar har ett hål i mitten.',
    defJa='{油|あぶら}で{揚|あ}げて{砂糖|さとう}をまぶした、{丸|まる}くて{甘|あま}いパン。{真|ま}ん{中|なか}に{穴|あな}のあいたものもある。')

fix('s.munk.2', examples=[
 {'sv': 'Vi köpte kaffe och munkar på kaféet.', 'ja': '{私|わたし}たちはカフェでコーヒーとドーナツを{買|か}いました。'}])
reading = ('Livet på gården och i klostret', [
 'På en stor gård bestämde husbonden. Han styrde över sin familj och över drängar och pigor. En piga var en ung kvinna som arbetade med djuren och maten. Hon mjölkade korna, bakade bröd och tvättade.',
 'Livet på landet var hårt. Ett kallt och blött år kunde ge missväxt, och då fanns det inte mat till alla. Efter två eller tre år med missväxt kunde det bli nödår. Då dog många människor av hunger.',
 'I svåra tider vände sig många till sin tro. Under medeltiden trodde nästan alla människor i västra Europa på samma gud, och kyrkan hade stor makt i samhället.',
 'I Sverige byggdes de första klostren på 1100-talet. I ett kloster levde munkar eller nunnor. De bad flera gånger om dagen och arbetade resten av tiden. Ett kloster för män leddes av en abbot, och ett kloster för kvinnor leddes av en abbedissa.',
 'Klostren var viktiga för samhället. Munkar och nunnor tog hand om sjuka och fattiga, och många som inte hade mat kom till klostret för att få hjälp. I Vadstena kloster var det abbedissan som styrde. Det var en av få platser där en kvinna kunde ha verklig makt.'],
 [ch('q1', 'detail', 'Vem bestämde på en stor gård?', ['Husbonden', 'Pigan', 'Abboten', 'Drängen'],
     'På en stor gård bestämde husbonden.', '{大|おお}きな{農場|のうじょう}では{主人|しゅじん}が{決|き}めていました。'),
  tf('q2', 'detail', 'Ett år med missväxt kunde leda till att det inte fanns mat till alla.', True,
     'Ett kallt och blött år kunde ge missväxt, och då fanns det inte mat till alla.', '{寒|さむ}くて{雨|あめ}の{多|おお}い{年|とし}は{凶作|きょうさく}になり、{全員|ぜんいん}に{行|い}き{渡|わた}る{食|た}べ{物|もの}がありませんでした。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Klostret för kvinnor leddes av en …”', ['abbedissa', 'abbot', 'munk', 'husbonde'],
     'Ett kloster för män leddes av en abbot, och ett kloster för kvinnor leddes av en abbedissa.', '{女子|じょし}{修道院|しゅうどういん}の{長|ちょう}は「abbedissa（{女子修道院長|じょししゅうどういんちょう}）」です。'),
  tf('q4', 'inference', 'Under medeltiden kunde kvinnor aldrig ha makt.', False,
     'Det var en av få platser där en kvinna kunde ha verklig makt.', 'ヴァドステーナ{修道院|しゅうどういん}は、{女性|じょせい}が{本当|ほんとう}の{権力|けんりょく}を{持|も}つことのできた{数少|かずすく}ない{場所|ばしょ}の{一|ひと}つでした。'),
  ch('q5', 'inference', 'Varför kom människor utan mat till klostret?', ['De kunde få hjälp där', 'De ville bli abbot', 'De skulle betala skatt', 'De skulle köpa böcker'],
     'Munkar och nunnor tog hand om sjuka och fattiga, och många som inte hade mat kom till klostret för att få hjälp.', '{修道士|しゅうどうし}や{修道女|しゅうどうじょ}は{病人|びょうにん}や{貧|まず}しい{人|ひと}の{世話|せわ}をしたので、{食|た}べ{物|もの}のない{人|ひと}は{助|たす}けを{求|もと}めて{修道院|しゅうどういん}に{来|き}ました。')])
conv = ('Ni pratar om livet för vanliga människor förr i tiden.',
 ['Hur tror du att en vanlig dag för en piga eller en dräng såg ut?', 'Har ditt land haft nödår? Vad vet du om dem?',
  'Varför tror du att människor valde att bli munkar eller nunnor?', 'Finns det kloster i Japan? Hur ser livet ut där?'])
gk(187, 'livet-pa-garden-och-i-klostret', 'Livet på gården och i klostret', '{農場|のうじょう}と{修道院|しゅうどういん}の{暮|く}らし',
   'Lär dig hur människorna på en gård levde och arbetade förr, vad som hände när skörden slog fel och hur livet i ett medeltida kloster var ordnat.',
   '{昔|むかし}の{農場|のうじょう}で{人々|ひとびと}がどのように{暮|く}らし{働|はたら}いていたか、{凶作|きょうさく}のときに{何|なに}が{起|お}きたか、そして{中世|ちゅうせい}の{修道院|しゅうどういん}での{生活|せいかつ}がどのようなものだったかを{学|まな}びます。',
   'B1', reading, conv, tags=['historia', 'medeltiden', 'religion'],
   factSources=[('De första klostren i Sverige grundades på 1100-talet (bl.a. Alvastra och Nydala 1143).', 'Nationalencyklopedin, ”kloster”, ”Alvastra kloster”', 'aldrig'),
                ('Vadstena kloster tillhörde Birgittinorden, där abbedissan ledde hela klostret, även munkarna.', 'Nationalencyklopedin, ”Vadstena kloster”, ”birgittiner”', 'aldrig')])

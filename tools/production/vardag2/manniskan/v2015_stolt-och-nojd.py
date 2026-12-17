import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bedrift.1', usageNote={'sv': 'En bedrift är större och ovanligare än en prestation. Framgång är när något går bra.',
    'ja': '「bedrift」は「prestation（{成果|せいか}）」より{大|おお}きく、めったにないものです。「framgång」は{物事|ものごと}がうまくいくことです。'},
    synonyms=[{'senseId': 's.framgångsrik.1', 'relation': 'near'}])
fix('s.förväntansfull.1', explanation={'sv': 'Den som är förväntansfull väntar på något och känner både glädje och är lite nervös. Man kan vara förväntansfull inför en resa, ett svar eller en fest. Ordet beskriver ofta hur någon ser ut, till exempel ett förväntansfullt ansikte eller förväntansfulla barn.',
    'ja': '「förväntansfull」は、{何|なに}かを{待|ま}っていて、うれしさと{少|すこ}しの{緊張|きんちょう}を{両方|りょうほう}{感|かん}じている{状態|じょうたい}です。{旅行|りょこう}・{返事|へんじ}・パーティーなどを{前|まえ}にしたときに{使|つか}います。「{期待|きたい}に{満|み}ちた{顔|かお}」「わくわくしている{子|こ}どもたち」のように、{人|ひと}の{様子|ようす}を{表|あらわ}すことがよくあります。'})

reading = ('Johans första lopp', [
 'Johan är femtio år och har aldrig sprungit långt. Men i våras började han träna tre gånger i veckan. I september ska han springa ett lopp på tio kilometer i Göteborg.',
 'På morgonen före loppet står han vid starten tillsammans med tusentals andra. Han är förväntansfull, men också lite nervös. Hans dotter Ida står bredvid och håller hans jacka.',
 'Johan springer hela vägen utan att stanna. När han kommer i mål känner han en stor tillfredsställelse. Tiden är inte snabb, men den är tillfredsställande för en nybörjare. Ida kramar honom och säger att hon är full av stolthet.',
 'Efteråt belönar Johan sig själv med en stor glass. Hans kollegor visar sin uppskattning med ett kort på jobbet. – Vilken prestation! skriver de.',
 'Men Johan är blygsam och säger inte så mycket om loppet. – Det var ingen bedrift, säger han. Många springer mycket längre. Ida skrattar. – Du är för ödmjuk, pappa. För ett år sedan kunde du inte springa till bussen.',
 ], [
  ch('q1', 'detail', 'Hur långt är loppet?', ['Tio kilometer', 'Fem kilometer', 'Tjugo kilometer', 'Tre kilometer'],
     'I september ska han springa ett lopp på tio kilometer i Göteborg.', 'ヨハンは9{月|がつ}にヨーテボリで10キロのレースを{走|はし}ります。'),
  ch('q2', 'usage', 'Vad betyder det att tiden är ”tillfredsställande”?', ['Den är tillräckligt bra.', 'Den är den bästa i loppet.', 'Den är mycket dålig.', 'Den är inte klar än.'],
     'Tiden är inte snabb, men den är tillfredsställande för en nybörjare.', 'タイムは{速|はや}くありませんが、{初心者|しょしんしゃ}としては{満足|まんぞく}のいくものです。'),
  tf('q3', 'detail', 'Johan stannar och går en bit av vägen.', False,
     'Johan springer hela vägen utan att stanna.', 'ヨハンは{一度|いちど}も{止|と}まらずに{最後|さいご}まで{走|はし}りました。'),
  ch('q4', 'inference', 'Varför säger Ida att pappa är för ödmjuk?', ['Han talar om loppet som om det var en liten sak.', 'Han skryter för mycket.', 'Han vill inte springa igen.', 'Han glömde sin jacka.'],
     '– Det var ingen bedrift, säger han.', 'ヨハンは「{偉業|いぎょう}なんかじゃない」と{言|い}って、{自分|じぶん}の{成果|せいか}を{小|ちい}さく{言|い}っています。'),
  tf('q5', 'detail', 'Kollegorna skickar ett kort till Johan.', True,
     'Hans kollegor visar sin uppskattning med ett kort på jobbet.', '{同僚|どうりょう}たちはカードを{贈|おく}って{感謝|かんしゃ}と{評価|ひょうか}の{気持|きも}ちを{表|あらわ}します。'),
 ])
conv = ('Ni pratar om något som ni är stolta över.',
 ['Vilken prestation i ditt liv är du mest stolt över?', 'Hur belönar du dig själv när något har gått bra?', 'Är det bra att vara blygsam, tycker du? Är det olika i Sverige och Japan?', 'Hur visar man uppskattning på ett jobb?'])
v2(15, 'stolt-och-nojd', 'Stolt och nöjd', '{誇|ほこ}らしさと{満足|まんぞく}',
   'Lär dig prata om något du har lyckats med, säga hur nöjd du är och svara blygsamt när andra ger beröm.',
   'うまくいったことについて{話|はな}し、どのくらい{満足|まんぞく}しているかを{伝|つた}え、ほめられたときに{控|ひか}えめに{答|こた}えられるようになります。',
   'B2', reading, conv, tags=['vardag', 'känslor', 'idrott'])

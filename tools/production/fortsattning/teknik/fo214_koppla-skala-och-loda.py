import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.parallellkoppling.1', defSv='När delarna som strömmen går genom sitter bredvid varandra, så att strömmen kan dela sig och gå flera vägar.')
fix('s.fas.2', explanation={
 'sv': 'I en vanlig ledning finns tre ledare: fas, nolla och skyddsjord. Fasen är den som har spänning, och det är den man kan få en stöt av. I nya hus är fasen brun, nollan blå och skyddsjorden gulgrön. Elen som kommer till huset har tre faser, och därför talar man om trefas till spisen och värmepumpen.',
 'ja': '{普通|ふつう}の{電線|でんせん}には「fas（{相|そう}）」「nolla（{中性線|ちゅうせいせん}）」「skyddsjord（{保護接地線|ほごせっちせん}）」の{三本|さんぼん}があります。「fas」は{電圧|でんあつ}がかかっている{線|せん}で、{触|さわ}ると{感電|かんでん}するのはこの{線|せん}です。{新|あたら}しい{設備|せつび}では、fasは{茶色|ちゃいろ}、nollaは{青|あお}、skyddsjordは{黄緑|きみどり}のしまです。{家|いえ}に{来|く}る{電気|でんき}には{三|みっ}つの{相|そう}があるので、コンロやヒートポンプには「trefas（{三相|さんそう}）」と{言|い}います。'})
fix('s.fas.3', defSv='Hur stor del av månen som lyser, till exempel fullmåne.',
 defJa='{満月|まんげつ}のように、{月|つき}の{光|ひか}って{見|み}える{部分|ぶぶん}の{形|かたち}。',
 examples=[{'sv': 'Månen går igenom alla sina faser på ungefär 29 dagar.', 'ja': '{月|つき}は{約|やく}29{日|にち}ですべての{満|み}ち{欠|か}けをひと{回|まわ}りします。'}])
fix('s.krokodilklämma.1', defSv='En liten klämma med tänder i änden av en sladd, som man sätter på en komponent eller ett batteri.',
 examples=[{'sv': 'Sätt krokodilklämman på batteriets pluspol.', 'ja': 'ワニ{口|ぐち}クリップを{電池|でんち}のプラス{極|きょく}にはさんでください。'}])
fix('s.eltejp.1', usageNote={'sv': 'Eltejp finns i olika färger, så att man kan se vilken ledning som är vilken.',
 'ja': '{絶縁|ぜつえん}テープにはいろいろな{色|いろ}があり、どの{線|せん}がどれかわかるようにできます。'})
fix('s.lödkolv.1', defSv='Ett verktyg med en mycket varm spets som man använder när man sätter ihop delar av metall med en metall som smälter.')
fix('s.löda.1', defSv='Sätta ihop två delar av metall med en annan metall som smälter, så att strömmen kan gå mellan dem.')
reading = ('Att koppla ihop batterier och lampor', [
 'När man kopplar ihop något enkelt med el, till exempel ett batteri och två små lampor, måste man ansluta delarna så att strömmen kan gå runt. Strömmen räknas gå ut från batteriets pluspol, genom lamporna och tillbaka in i batteriet.',
 'Lamporna kan sitta efter varandra eller bredvid varandra. Om de sitter bredvid varandra kallas det parallellkoppling. Då har varje lampa sin egen väg, och om en lampa går sönder lyser den andra ändå. Alla lampor och uttag i ett hus sitter i parallellkoppling.',
 'Under ett försök använder man ofta krokodilklämmor. Man sätter klämman på batteriet eller lampan, och sedan är det lätt att ändra kopplingen. När delarna ska sitta fast på riktigt behöver man i stället skala av plasten på ledningen och löda fast den. Man använder då en lödkolv, som har en mycket varm spets. Till sist kan man linda eltejp runt delar där metallen syns.',
 'I ett hus är spänningen mycket högre än i ett batteri, och då gäller andra regler. Ledningarna i väggen kopplas ihop i en kopplingsdosa, en liten låda med lock. I ledningen är det fasen som har spänning, och i nya hus är den brun.',
 'Det är farligt att arbeta med elen i ett hus, och i Sverige får bara en behörig elektriker göra det mesta av det arbetet.'],
 [ch('q1', 'detail', 'Vad händer med den andra lampan i en parallellkoppling om en lampa går sönder?', ['Den lyser ändå', 'Den slocknar också', 'Den lyser starkare', 'Den går också sönder'],
     'Då har varje lampa sin egen väg, och om en lampa går sönder lyser den andra ändå.', '{並列接続|へいれつせつぞく}では、それぞれのランプに{別|べつ}の{道|みち}があるので、もう{一|ひと}つは{光|ひか}り{続|つづ}けます。'),
  tf('q2', 'detail', 'I nya hus är fasen blå.', False,
     'I ledningen är det fasen som har spänning, och i nya hus är den brun.', '{新|あたら}しい{家|いえ}では、{相|そう}の{線|せん}は{茶色|ちゃいろ}です。'),
  ch('q3', 'usage', 'Vad använder man när delarna ska sitta fast på riktigt?', ['En lödkolv', 'En krokodilklämma', 'En kopplingsdosa', 'En pluspol'],
     'Man använder då en lödkolv, som har en mycket varm spets.', 'しっかり{固定|こてい}するには、はんだごてを{使|つか}ってはんだ{付|づ}けします。'),
  tf('q4', 'inference', 'Krokodilklämmor passar bra när man vill prova olika sätt att koppla.', True,
     'Man sätter klämman på batteriet eller lampan, och sedan är det lätt att ändra kopplingen.', 'ワニ{口|ぐち}クリップなら{回路|かいろ}を{簡単|かんたん}に{変|か}えられるので、{実験|じっけん}に{向|む}いています。'),
  ch('q5', 'inference', 'Varför ska man inte själv ändra i kopplingsdosan hemma?', ['Det är farligt, och oftast får bara en elektriker göra det', 'Den har ingen spänning', 'Den sitter i batteriet', 'Den går inte att öppna'],
     'Det är farligt att arbeta med elen i ett hus, och i Sverige får bara en behörig elektriker göra det mesta av det arbetet.', '{家|いえ}の{電気工事|でんきこうじ}は{危険|きけん}で、スウェーデンではほとんどの{作業|さぎょう}を{資格|しかく}のある{電気工事士|でんきこうじし}しかしてはいけません。')])
conv = ('Ni pratar om el och elarbete hemma.',
 ['Har du byggt en enkel krets i skolan? Vad minns du av det?', 'Vad får man göra själv med elen hemma i ditt land?',
  'Har du någon gång lött något? Vad var det?', 'Vad gör du om en sladd hemma går sönder?'])
fo(214, 'koppla-skala-och-loda', 'Koppla, skala och löda', 'つなぐ、むく、はんだ{付|づ}けする',
   'Lär dig förklara hur man kopplar ihop en enkel krets, vilka verktyg man använder och varför elen i ett hus kräver en elektriker.',
   '{簡単|かんたん}な{回路|かいろ}をどうつなぐか、どんな{道具|どうぐ}を{使|つか}うか、そしてなぜ{家|いえ}の{電気|でんき}には{電気工事士|でんきこうじし}が{必要|ひつよう}なのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'el'],
   factSources=[('I Sverige får bara en behörig elektriker göra det mesta av elarbetet i ett hus.', 'Elsäkerhetsverket', 'aldrig')])

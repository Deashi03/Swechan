import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.missbruka.1', explanation={'sv': 'Att missbruka något är att använda det till något det inte är tänkt för, så att någon skadas. Man kan missbruka sin makt, någons förtroende eller en teknik. Generativ AI kan missbrukas för att göra falska bilder, skriva mejl som lurar människor eller härma en anhörigs röst. Substantivet är missbruk. Ordet används också om alkohol och mediciner.',
 'ja': '「missbruka」は、{本来|ほんらい}の{目的|もくてき}とは{違|ちが}うことに{使|つか}って、{誰|だれ}かに{害|がい}を{与|あた}えることです。{権力|けんりょく}、{人|ひと}の{信頼|しんらい}、{技術|ぎじゅつ}などを{悪用|あくよう}することができます。{生成|せいせい}AIは、{偽|にせ}の{画像|がぞう}を{作|つく}ったり、{人|ひと}をだますメールを{書|か}いたり、{家族|かぞく}の{声|こえ}をまねたりするために{悪用|あくよう}されることがあります。{名詞|めいし}は「missbruk」です。{薬物|やくぶつ}やアルコールについても{使|つか}います。'})
fix('s.fyllnadsgrad.1', explanation={'sv': 'En hög fyllnadsgrad betyder att bilen är nästan full, och då blir energiförbrukningen för varje vara lägre. En låg fyllnadsgrad betyder att man kör mycket luft. Ordet används mest om transporter av varor; i vardagen säger man att bilen är halvfull eller full.',
 'ja': '{積載率|せきさいりつ}が{高|たか}いとはトラックがほぼいっぱいだということで、{荷物|にもつ}{一|ひと}つあたりのエネルギー{消費|しょうひ}が{少|すく}なくなります。{積載率|せきさいりつ}が{低|ひく}いと、{空気|くうき}をたくさん{運|はこ}んでいることになります。この{言葉|ことば}は{主|おも}に{貨物|かもつ}の{輸送|ゆそう}で{使|つか}われ、ふだんは「halvfull（{半分|はんぶん}くらい）」や「full（いっぱい）」と{言|い}います。'})
reading = ('AI som hjälper och AI som skadar', [
 'Artificiell intelligens kan spara mycket tid och pengar. Ett tydligt exempel är transporter. Ett företag som ska lämna paket på hundra adresser kan använda AI för ruttplanering, så att bilarna kör kortare sträckor. AI kan också hjälpa till att fylla lastbilarna bättre. När fyllnadsgraden blir högre behövs färre bilar, och utsläppen minskar.',
 'Men bedragare kan missbruka samma teknik. De kan göra falska bilder eller härma en anhörigs röst i telefon. Därför har de flesta AI-assistenter spärrar som gör att de vägrar svara på farliga frågor. Men det finns alltid människor som försöker kringgå spärrarna, till exempel genom att ställa frågan på ett annat sätt. Ingen spärr är helt säker.',
 'Ett annat problem gäller uppgifter om människor. Den som arbetar på en myndighet eller ett sjukhus hanterar ofta uppgifter som omfattas av sekretess. Sådana känsliga uppgifter ska aldrig klistras in i en AI-assistent, eftersom man inte alltid vet var texten sparas.',
 'Många kräver därför mer transparens från de företag som gör AI. Man vill veta vilka data en modell har tränats på och hur den fattar beslut. I forskning och skolarbeten är det också viktigt med en tydlig källhänvisning, så att läsaren kan se om en uppgift kommer från en pålitlig källa eller från en AI.',
 'Slutligen är de flesta överens om att viktiga beslut om människor ska ha mänsklig kontroll. En AI kan föreslå vem som ska få ett lån eller vilken behandling en patient ska få, men en människa ska granska förslaget och kunna säga nej.'],
 [ch('q1', 'detail', 'Vad händer när fyllnadsgraden i lastbilarna blir högre?', ['Det behövs färre bilar', 'Bilarna kör längre', 'Paketen blir dyrare', 'Spärrarna blir bättre'],
     'När fyllnadsgraden blir högre behövs färre bilar, och utsläppen minskar.', '{積載率|せきさいりつ}が{上|あ}がると{必要|ひつよう}なトラックが{減|へ}り、{排出|はいしゅつ}も{減|へ}ります。'),
  tf('q2', 'detail', 'Det finns spärrar som är helt säkra.', False,
     'Ingen spärr är helt säker.', '{完全|かんぜん}に{安全|あんぜん}な{制限|せいげん}はありません。'),
  ch('q3', 'usage', 'Hur försöker en del människor kringgå spärrarna?', ['De ställer frågan på ett annat sätt', 'De gör en källhänvisning', 'De fyller lastbilarna', 'De kräver transparens'],
     'Men det finns alltid människor som försöker kringgå spärrarna, till exempel genom att ställa frågan på ett annat sätt.', 'しかし、たとえば{質問|しつもん}のしかたを{変|か}えて、{制限|せいげん}をかいくぐろうとする{人|ひと}がいつもいます。'),
  ch('q4', 'inference', 'Varför ska en sjuksköterska inte klistra in uppgifter om en patient i en AI-assistent?', ['Uppgifterna är känsliga och kan sparas på okända ställen', 'AI-assistenten förstår inte medicin', 'Det tar för lång tid', 'Patienten vill ha en källhänvisning'],
     'Sådana känsliga uppgifter ska aldrig klistras in i en AI-assistent, eftersom man inte alltid vet var texten sparas.', 'そのような{慎重|しんちょう}な{扱|あつか}いが{必要|ひつよう}な{情報|じょうほう}は、{文章|ぶんしょう}がどこに{保存|ほぞん}されるかわからないので、AIに{貼|は}り{付|つ}けてはいけません。'),
  tf('q5', 'inference', 'Med mänsklig kontroll är det i slutändan en människa som bestämmer.', True,
     'En AI kan föreslå vem som ska få ett lån eller vilken behandling en patient ska få, men en människa ska granska förslaget och kunna säga nej.', 'AIはだれがローンを{受|う}けるべきか、{患者|かんじゃ}がどんな{治療|ちりょう}を{受|う}けるべきかを{提案|ていあん}できますが、{人間|にんげん}がその{提案|ていあん}を{確|たし}かめて、{断|ことわ}ることもできなければなりません。')])
conv = ('Ni pratar om vad AI är bra på och vilka risker den har.',
 ['Vad använder du AI till i dag?', 'Vilka uppgifter skulle du aldrig skriva in i en AI-assistent?',
  'Vilka beslut tycker du att en AI aldrig ska fatta ensam?', 'Hur kan man skydda äldre människor mot bedragare som använder AI?'])
fd(222, 'risker-och-nytta-med-ai', 'Risker och nytta med AI', 'AIのリスクと{利点|りてん}',
   'Lär dig diskutera hur AI kan göra nytta, hur den kan missbrukas och vilka regler som behövs för att använda den säkert.',
   'AIがどのように{役立|やくだ}つか、どのように{悪用|あくよう}されうるか、そして{安全|あんぜん}に{使|つか}うためにどんなルールが{必要|ひつよう}かを{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['teknik', 'AI'])

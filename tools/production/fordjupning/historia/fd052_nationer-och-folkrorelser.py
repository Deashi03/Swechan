import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.socialdemokrati.1', defSv='En politisk riktning som vill göra samhället mer jämlikt genom reformer och demokrati, inte genom revolution.',
 explanation={'sv': 'Socialdemokratin vill ha ett mer jämlikt samhälle, men den vill förändra samhället steg för steg och genom fria val. I Sverige grundades Socialdemokraterna 1889, och partiet har haft regeringsmakten under lång tid.',
 'ja': '{社会民主主義|しゃかいみんしゅしゅぎ}は、より{平等|びょうどう}な{社会|しゃかい}を{目指|めざ}しますが、{自由|じゆう}な{選挙|せんきょ}を{通|つう}じて、{一歩|いっぽ}ずつ{社会|しゃかい}を{変|か}えようとします。スウェーデンでは1889{年|ねん}に{社会民主党|しゃかいみんしゅとう}が{作|つく}られ、{長|なが}い{間|あいだ}{政権|せいけん}を{担|にな}ってきました。'})
fix('s.nationalism.1', defSv='En politisk riktning som menar att varje nation ska ha en egen stat och att nationen är mycket viktig.',
 defJa='{民族|みんぞく}ごとに{自分|じぶん}たちの{国家|こっか}を{持|も}つべきであり、{国民|こくみん}・{民族|みんぞく}がとても{大切|たいせつ}だと{考|かんが}える{政治的|せいじてき}な{考|かんが}え{方|かた}。')
reading = ('Nationer och rörelser', [
 'Under 1800-talet växte nationalismen i Europa. Allt fler människor kände att de hörde till en nation med samma språk, historia och kultur. Många ville att varje nation skulle ha en egen stat.',
 'Italien och Tyskland var länge splittrade i många små stater. Italien enades 1861, och Preussen och dess ledare Bismarck lyckades ena Tyskland 1871. Nu hade båda länderna blivit nationalstater. Även i Sverige blev nationen viktigare. År 1842 bestämde man att det skulle finnas skolor för alla barn i hela landet, och där lärde sig barn från olika delar av landet samma svenska.',
 'Samtidigt gick vanliga människor samman i stora folkrörelser. En av de första var nykterhetsrörelsen. Många svenskar drack mycket brännvin, och det skapade fattigdom och problem i familjerna. Rörelsen ville att folk skulle dricka mindre eller inte alls.',
 'En annan stor folkrörelse var arbetarrörelsen. Arbetarna bildade fackföreningar och visade solidaritet med varandra: om en grupp strejkade, kunde andra grupper stödja den med pengar. Socialdemokratin blev rörelsens politiska riktning. Den ville förändra samhället genom reformer och fria val, inte genom revolution.',
 'På första maj 1890 demonstrerade tiotusentals människor i Stockholm. De krävde åttatimmarsdag: åtta timmars arbete, åtta timmars fritid och åtta timmars sömn. Det dröjde länge, men 1919 fick Sverige en lag om åttatimmarsdag. I folkrörelserna lärde sig många att hålla möten, rösta och diskutera, och det har betytt mycket för den svenska demokratin.',
 ], [
  ch('q1', 'detail', 'Vad ville många människor under 1800-talet?', ['Att varje nation skulle ha en egen stat', 'Att alla länder skulle ha samma kung', 'Att alla skulle tala samma språk', 'Att städerna skulle bli mindre'],
     'Många ville att varje nation skulle ha en egen stat.', '{多|おお}くの{人|ひと}が、{民族|みんぞく}ごとに{自分|じぶん}たちの{国家|こっか}を{持|も}つべきだと{考|かんが}えました。'),
  ch('q2', 'detail', 'När enades Tyskland?', ['1871', '1861', '1842', '1890'],
     'Italien enades 1861, och Preussen och dess ledare Bismarck lyckades ena Tyskland 1871.', 'イタリアは1861{年|ねん}に、ドイツは1871{年|ねん}に{統一|とういつ}されました。'),
  ch('q3', 'usage', 'Vilket ord passar? Arbetarna visade … när de stödde andra som strejkade.', ['solidaritet', 'nationalism', 'fattigdom', 'åttatimmarsdag'],
     'Arbetarna bildade fackföreningar och visade solidaritet med varandra: om en grupp strejkade, kunde andra grupper stödja den med pengar.', '{労働者|ろうどうしゃ}は{互|たが}いに{連帯|れんたい}を{示|しめ}しました。あるグループがストライキをすると、ほかのグループがお{金|かね}で{支|ささ}えることもありました。'),
  tf('q4', 'detail', 'Sverige fick en lag om åttatimmarsdag redan 1890.', False,
     'Det dröjde länge, men 1919 fick Sverige en lag om åttatimmarsdag.', '{時間|じかん}はかかりましたが、1919{年|ねん}にスウェーデンで8{時間|じかん}{労働制|ろうどうせい}の{法律|ほうりつ}ができました。'),
  tf('q5', 'inference', 'Folkrörelserna hjälpte vanliga människor att delta i demokratin.', True,
     'I folkrörelserna lärde sig många att hålla möten, rösta och diskutera, och det har betytt mycket för den svenska demokratin.', '{民衆運動|みんしゅううんどう}の{中|なか}で、{多|おお}くの{人|ひと}が{会議|かいぎ}の{開|ひら}き{方|かた}、{投票|とうひょう}、{議論|ぎろん}を{学|まな}び、それがスウェーデンの{民主主義|みんしゅしゅぎ}にとって{大|おお}きな{意味|いみ}を{持|も}ちました。'),
 ])
conv = ('Ni pratar om nationer och om rörelser som förändrar samhället.',
 ['Vad gör en nation till en nation: språket, historien eller något annat?', 'Vad gör man på första maj i ditt land?',
  'Vilka folkrörelser eller stora föreningar finns det i dag?', 'Hur många timmar arbetar man i ditt land? Är det lagom?'])
fd(52, 'nationer-och-folkrorelser', 'Nationer och folkrörelser', '{国民国家|こくみんこっか}と{民衆運動|みんしゅううんどう}',
   'Lär dig berätta om hur nya nationalstater växte fram under 1800-talet och hur vanliga människor i Sverige gick samman för att förändra samhället och kräva bättre villkor.',
   '1800{年代|ねんだい}に{新|あたら}しい{国民国家|こくみんこっか}がどのように{生|う}まれたか、そしてスウェーデンの{一般|いっぱん}の{人々|ひとびと}がどのように{団結|だんけつ}して{社会|しゃかい}を{変|か}え、よりよい{条件|じょうけん}を{求|もと}めたかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'nationer', 'folkrörelser'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.närstående.1', synonyms=[{'senseId': 's.bemötande.1', 'relation': 'related'}], usageNote={
 'sv': 'En anhörig är släkt, medan en närstående också kan vara en vän. Både patienten och de närstående ska bli behandlade med respekt.',
 'ja': '「anhörig」は{親族|しんぞく}のことですが、「närstående」は{友人|ゆうじん}のこともあります。{患者|かんじゃ}も{身近|みぢか}な{人|ひと}も、{敬意|けいい}をもって{接|せっ}してもらうべきです。'})
fix('s.anhörig.1', synonyms=[{'senseId': 's.bemötande.1', 'relation': 'related'}], usageNote={
 'sv': 'Anhöriga och andra närstående ska också bli behandlade med respekt i vården.',
 'ja': '{家族|かぞく}やほかの{身近|みぢか}な{人|ひと}（närstående）も、{医療機関|いりょうきかん}で{敬意|けいい}をもって{接|せっ}してもらうべきです。'})
fix('s.samtycke.1', synonyms=[{'senseId': 's.bemötande.1', 'relation': 'related'}], usageNote={
 'sv': 'Samtycke är substantivet och samtycka verbet. Personalen har tystnadsplikt, men med patientens samtycke får de berätta mer. Den som är delaktig och får tid att ställa frågor förstår lättare vad den säger ja till.',
 'ja': '「samtycke」は{名詞|めいし}、「samtycka」は{動詞|どうし}です。スタッフには{守秘義務|しゅひぎむ}（tystnadsplikt）がありますが、{患者|かんじゃ}の{同意|どうい}があればもっと{話|はな}せます。{参加|さんか}（delaktig）していて、{質問|しつもん}する{時間|じかん}がある{人|ひと}は、{何|なに}に{同意|どうい}するのかを{理解|りかい}しやすくなります。'})
fix('s.samtycka.1', synonyms=[{'senseId': 's.bemötande.1', 'relation': 'related'}], usageNote={
 'sv': 'Samtycka är verbet och samtycke substantivet. Att vara delaktig är mer än att samtycka: man är med och bestämmer från början. Om personalen lyssnar blir det lättare att våga säga nej.',
 'ja': '「samtycka」は{動詞|どうし}、「samtycke」は{名詞|めいし}です。「delaktig」であることは{同意|どうい}するだけではなく、はじめから{一緒|いっしょ}に{決|き}めることです。スタッフがよく{聞|き}いてくれると、「いいえ」と{言|い}いやすくなります。'},
    explanation={
 'sv': 'Att samtycka betyder att man går med på något, ofta i en viktig fråga. Man samtycker till en behandling, till att vara med i forskning eller till att ens uppgifter delas. Ordet är formellt. I vardagen säger man hellre att man säger ja eller går med på något.',
 'ja': '「samtycka」は、{多|おお}くは{重要|じゅうよう}なことについて、{何|なに}かに{同意|どうい}するという{意味|いみ}です。{治療|ちりょう}を{受|う}けること、{研究|けんきゅう}に{参加|さんか}すること、{自分|じぶん}の{情報|じょうほう}を{共有|きょうゆう}することなどに{同意|どうい}します。かたい{言葉|ことば}で、{日常|にちじょう}では「säga ja（はいと{言|い}う）」などと{言|い}うことが{多|おお}いです。'})
fix('s.delaktig.1', synonyms=[{'senseId': 's.bemötande.1', 'relation': 'related'}], usageNote={
 'sv': 'Den som är delaktig är med och bestämmer, till exempel när man gör en vårdplan. Att samtycka eller ge sitt samtycke är bara att säga ja. En frågelista och en läkare som lyssnar gör det lättare att vara delaktig.',
 'ja': '「delaktig」な{人|ひと}は、たとえば{治療計画|ちりょうけいかく}（vårdplan）を{作|つく}るときに{一緒|いっしょ}に{決|き}めます。「samtycka」や「ge sitt samtycke」は、ただ「はい」と{言|い}うことです。{質問|しつもん}リスト（frågelista）や、よく{話|はなし}を{聞|き}いてくれる{医者|いしゃ}がいると、{参加|さんか}しやすくなります。'})
reading = ('Naoko och läkaren', [
 'Naoko ska träffa en läkare om sitt hjärta. Kvällen innan skriver hon och dottern Yuki en frågelista, så att de inte glömmer något.',
 'Naoko talar inte så mycket svenska, så hon har bett om en tolk. Tolken tolkar mellan japanska och svenska. Yuki får också följa med som närstående.',
 'Läkaren använder många fackord. Yuki ber honom säga det med enklare ord. Han förklarar att han vill göra en liten operation, men att den inte görs utan Naokos samtycke.',
 'Naoko vill vara delaktig. Hon frågar om det finns andra behandlingar, och läkaren berättar om två andra. – Jag vill tänka på det, säger hon.',
 'Efter en vecka samtycker Naoko till operationen. Läkaren frågar om han får berätta om den för hennes anhöriga i Japan. Han har tystnadsplikt, så han måste fråga först.',
 'Efteråt säger Naoko att hon är nöjd. Läkaren lyssnade på henne, och tack vare tolken förstod hon allt.'],
 [ch('q1', 'detail', 'Varför skriver Naoko och Yuki en frågelista?', ['För att inte glömma något', 'För att läkaren vill det', 'För att öva på svenska', 'För att boka en tid'],
     'Kvällen innan skriver hon och dottern Yuki en frågelista, så att de inte glömmer något.', '{何|なに}も{忘|わす}れないように、{質問|しつもん}リストを{書|か}きます。'),
  ch('q2', 'usage', 'Vad gör en tolk?', ['Översätter mellan två språk', 'Lyssnar på hjärtat', 'Skriver frågelistan', 'Bestämmer behandlingen'],
     'Tolken tolkar mellan japanska och svenska.', '{通訳|つうやく}は{日本語|にほんご}とスウェーデン{語|ご}の{間|あいだ}で{通訳|つうやく}します。'),
  tf('q3', 'detail', 'Läkaren kan göra operationen utan att Naoko säger ja.', False,
     'Han förklarar att han vill göra en liten operation, men att den inte görs utan Naokos samtycke.', 'ナオコの{同意|どうい}がなければ{手術|しゅじゅつ}はしません。'),
  ch('q4', 'detail', 'Varför måste läkaren fråga innan han berättar för de anhöriga?', ['Han har tystnadsplikt', 'Han har bråttom', 'Han kan inte japanska', 'De bor långt bort'],
     'Han har tystnadsplikt, så han måste fråga först.', '{医者|いしゃ}には{守秘義務|しゅひぎむ}があるので、まず{本人|ほんにん}に{聞|き}かなければなりません。'),
  tf('q5', 'inference', 'Naoko bestämde sig snabbt, samma dag.', False,
     'Efter en vecka samtycker Naoko till operationen.', 'ナオコは1{週間|しゅうかん}{考|かんが}えてから{手術|しゅじゅつ}に{同意|どうい}しました。')])
conv = ('Ni pratar om att vara patient, kanske på ett annat språk.',
 ['Vilka frågor skulle du skriva på en frågelista före ett läkarbesök?', 'Har du hjälpt någon som tolk?', 'Varför är tystnadsplikt viktig?', 'Vill du vara delaktig i beslut om din vård, eller vill du att läkaren bestämmer?'])
vd(38, 'hos-lakaren-med-tolk', 'Hos läkaren med tolk', '{通訳|つうやく}と{一緒|いっしょ}に{医者|いしゃ}へ',
   'Lär dig förbereda ett läkarbesök, be om tolk och enklare ord, och förstå dina rättigheter som patient.',
   '{受診|じゅしん}の{準備|じゅんび}をし、{通訳|つうやく}やもっと{簡単|かんたん}な{言葉|ことば}を{頼|たの}み、{患者|かんじゃ}としての{権利|けんり}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['hälsa', 'vården'])

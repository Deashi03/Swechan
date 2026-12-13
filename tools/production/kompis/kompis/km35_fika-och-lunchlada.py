import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *

set_sense('s.matsäck.1', examples=[{'sv': 'Barnen har matsäck med sig till skogen.', 'ja': '{子|こ}どもたちは{森|もり}にお{弁当|べんとう}を{持|も}っていきます。'},
  {'sv': 'Glöm inte att ta med matsäck till utflykten!', 'ja': '{遠足|えんそく}にお{弁当|べんとう}を{持|も}っていくのを{忘|わす}れないでね！'}],
  explanation={'sv': 'Matsäck är mat och dryck som man gör i ordning och tar med sig ut, till exempel på en utflykt, i skolan eller på en lång resa. Det liknar japansk lunchlåda, men är ofta enklare, som smörgåsar och frukt.',
  'ja': '「matsäck」は、{遠足|えんそく}や{学校|がっこう}、{長|なが}い{旅|たび}などのために{用意|ようい}して{持|も}っていく{食|た}べ{物|もの}と{飲|の}み{物|もの}です。{日本|にほん}のお{弁当|べんとう}に{似|に}ていますが、サンドイッチや{果物|くだもの}など、よりシンプルなことが{多|おお}いです。'})

E = [
v('micra', '1 micrar micrade micrat micra pp=micrad', 'B1',
  s('{電子|でんし}レンジで{温|あたた}める', 'Värma mat i en mikrovågsugn.', '{電子|でんし}レンジで{食|た}べ{物|もの}を{温|あたた}める。',
    'Jag micrar min matlåda i två minuter.', '{弁当|べんとう}を{電子|でんし}レンジで2{分|ふん}{温|あたた}めます。',
    reg='informal', lab='vardagligt', tags=['mat', 'vardag'],
    expl=('Micra är det vanliga ordet i tal. Värma upp säger man oavsett hur man gör det varm, men micra betyder bara med mikrovågsugn.',
          '「micra」は{話|はな}し{言葉|ことば}でふつうに{使|つか}う{言葉|ことば}です。「värma upp」は{温|あたた}め{方|かた}に{関係|かんけい}なく{使|つか}いますが、「micra」は{電子|でんし}レンジで{温|あたた}めるときだけです。'),
    note=('Vardagligt men inte fult. I en skriven text skriver man värma i mikrovågsugnen.', 'くだけた{言葉|ことば}ですが、{失礼|しつれい}ではありません。{文章|ぶんしょう}では「värma i mikrovågsugnen」と{書|か}きます。'),
    ex2=('Har du micrat färdigt? Det är min tur nu.', 'もう{温|あたた}め{終|お}わった？{次|つぎ}は{私|わたし}の{番|ばん}だよ。')),
  inv='SO'),
n('fikarum', 'ett fikarummet fikarum fikarummen', 'A2',
  s('{休憩室|きゅうけいしつ}', 'Ett rum på en arbetsplats eller en skola där man fikar och äter lunch.',
    '{職場|しょくば}や{学校|がっこう}にある、お{茶|ちゃ}をしたり{昼|ひる}ごはんを{食|た}べたりする{部屋|へや}。',
    'Det finns alltid kaffe i fikarummet.', '{休憩室|きゅうけいしつ}にはいつもコーヒーがあります。',
    tags=['mat', 'vardag'],
    expl=('I fikarummet finns oftast ett kylskåp, en mikrovågsugn och kaffe. Där pratar man med kollegor eller andra studenter om annat än jobbet.',
          '{休憩室|きゅうけいしつ}にはたいてい{冷蔵庫|れいぞうこ}、{電子|でんし}レンジ、コーヒーがあります。そこでは{同僚|どうりょう}やほかの{学生|がくせい}と、{仕事|しごと}{以外|いがい}のことを{話|はな}します。')),
  inv='SO'),
n('fikapaus', 'en fikapausen fikapauser fikapauserna', 'A2',
  s('お{茶|ちゃ}の{時間|じかん}、コーヒー{休憩|きゅうけい}', 'En kort paus då man dricker kaffe eller te och ofta äter något sött.',
    'コーヒーや{紅茶|こうちゃ}を{飲|の}み、{甘|あま}いものを{食|た}べることも{多|おお}い{短|みじか}い{休憩|きゅうけい}。',
    'Vi tar en fikapaus klockan tre.', '3{時|じ}にお{茶|ちゃ}の{時間|じかん}にします。',
    tags=['mat', 'vardag'],
    expl=('På många svenska arbetsplatser har man en fikapaus på förmiddagen och en på eftermiddagen. Den är viktig för att man ska prata med varandra, inte bara för kaffet.',
          'スウェーデンの{多|おお}くの{職場|しょくば}では、{午前|ごぜん}と{午後|ごご}に{一回|いっかい}ずつお{茶|ちゃ}の{時間|じかん}があります。コーヒーのためだけではなく、お{互|たが}いに{話|はな}すための{大切|たいせつ}な{時間|じかん}です。')),
  inv='SO'),
n('kaffekassa', 'en kaffekassan kaffekassor kaffekassorna', 'B1',
  s('コーヒー{代|だい}の{積立|つみたて}', 'Pengar som alla lägger i en gemensam låda för att betala för kaffet.',
    'コーヒー{代|だい}を{払|はら}うために、みんなが{共同|きょうどう}の{箱|はこ}に{入|い}れるお{金|かね}。',
    'Har du betalat till kaffekassan den här månaden?', '{今月|こんげつ}のコーヒー{代|だい}はもう{払|はら}った？',
    tags=['mat', 'vardag'],
    expl=('Kaffekassan finns på många arbetsplatser och skolor. Man betalar lite per kopp eller per månad, och någon köper kaffe för pengarna.',
          '「kaffekassa」は{多|おお}くの{職場|しょくば}や{学校|がっこう}にあります。1{杯|ぱい}ごと、または{月|つき}ごとに{少|すこ}しずつ{払|はら}い、そのお{金|かね}で{誰|だれ}かがコーヒーを{買|か}います。')),
  inv='SO'),
]

words = ['s.matlåda.1', 's.micra.1', 's.fikarum.1', 's.fikapaus.1', 's.kanelbulle.1', 's.termos.1', 's.matsäck.1', 's.frysa-in.1', 's.värma-upp.1', 's.kaffekassa.1']
reading = ('Kö till mikron', [
  'Det är lunch på universitetet, och i fikarummet står fem studenter i kö till mikron. Alla har en matlåda med mat från middagen dagen innan.',
  '– Hur länge ska du micra den där? frågar Ali. – Fyra minuter, svarar Yuki. Det är soppa som jag frös in i söndags. Jag måste värma upp den ordentligt. Ali suckar och tittar på klockan.',
  'Johan står inte i kön. Han har matsäck i stället: två smörgåsar och en termos med te. Efter lunch ska han ut i skogen och mäta träd, och där finns ingen mikro.',
  'Klockan tre är det fikapaus. Karin har bakat kanelbullar, och alla tar kaffe. – Glöm inte kaffekassan, säger hon. Det kostar fem kronor koppen. Yuki lägger tjugo kronor i lådan och tar två bullar.',
  '– Fika är det bästa med Sverige, säger hon. Ali skrattar. – Men att stå sist i kön till mikron är inte kul.'],
  [ch('q1', 'detail', 'Vad har Yuki i sin matlåda?', ['Soppa', 'Fisk', 'Smörgåsar', 'Kanelbullar'],
      'Det är soppa som jag frös in i söndags.', 'ユキの{弁当|べんとう}はスープです。'),
   tf('q2', 'usage', 'Yukis soppa har legat i frysen.', True,
      'Det är soppa som jag frös in i söndags.', 'ユキは{日曜日|にちようび}にスープを{冷凍|れいとう}しました。'),
   ch('q3', 'detail', 'Vad har Johan i termosen?', ['Te', 'Kaffe', 'Soppa', 'Vatten'],
      'Han har matsäck i stället: två smörgåsar och en termos med te.', 'ヨハンの{魔法瓶|まほうびん}には{紅茶|こうちゃ}が{入|はい}っています。'),
   ch('q4', 'inference', 'Varför har Johan med sig matsäck?', ['Han ska vara i skogen efter lunch', 'Han tycker inte om soppa', 'Mikron är trasig', 'Han har glömt sin matlåda'],
      'Efter lunch ska han ut i skogen och mäta träd, och där finns ingen mikro.', '{森|もり}には{電子|でんし}レンジがないからです。'),
   ch('q5', 'usage', 'Vad betalar man för med kaffekassan?', ['Kaffet', 'Lunchen', 'Mikron', 'Kanelbullarna'],
      'Glöm inte kaffekassan, säger hon. Det kostar fem kronor koppen.', 'コーヒー1{杯|ぱい}につき5クローナです。')])
conv = ('Ni pratar om lunch och pauser på jobbet eller i skolan, i Sverige och i Japan.',
  ['Tar du med dig matlåda? Vad har du i den?', 'Hur ofta tar du en fikapaus, och vad äter du då?', 'Finns det fikarum och kaffekassa där du studerar eller jobbar?', 'Vad är skillnaden mellan en japansk bentō och en svensk matlåda?'])
kmod('fika-och-lunchlada', 'フィーカとお{弁当|べんとう}',
  'Hur man pratar om lunch och fika i skolan och på jobbet: ta med mat hemifrån, värma den, ta en paus med kaffe och bullar och betala sin del av kaffet.',
  '{学校|がっこう}や{職場|しょくば}でのランチとフィーカについて{話|はな}せるようになります。{家|いえ}から{弁当|べんとう}を{持|も}っていって{温|あたた}めること、コーヒーとパンで{休憩|きゅうけい}すること、コーヒー{代|だい}を{払|はら}うことなどです。',
  'A2', words, reading, conv, E)

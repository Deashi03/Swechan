import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from km import *
from smh import textwords
TAGS[:] = ['grammatik', 'samtal']

# moved forward: a second example and the contrast with the neighbours
set_sense('s.oftast.1', examples=[{'sv': 'Oftast tar jag cykeln.', 'ja': 'たいてい{自転車|じてんしゃ}を{使|つか}います。'},
                                  {'sv': 'Vi äter oftast hemma på kvällen.', 'ja': '{私|わたし}たちは{夜|よる}、たいてい{家|いえ}で{食|た}べます。'}])
set_sense('s.för-det-mesta.1', examples=[{'sv': 'För det mesta lägger jag mig vid elva.', 'ja': 'たいてい11{時|じ}ごろに{寝|ね}ます。'},
                                         {'sv': 'Bussen kommer för det mesta i tid.', 'ja': 'バスはたいてい{時間|じかん}どおりに{来|き}ます。'}])
set_sense('s.då-och-då.1', examples=[{'sv': 'Då och då äter vi ute.', 'ja': 'ときどき{外食|がいしょく}します。'},
                                     {'sv': 'Jag ringer min mormor då och då.', 'ja': 'ときどき{祖母|そぼ}に{電話|でんわ}します。'}])

E = [
x('ofta', 'adverb', 'A1',
  s('よく、しばしば', 'Många gånger.', '{何度|なんど}も。',
    'Jag äter ofta fisk.', '{私|わたし}はよく{魚|さかな}を{食|た}べます。',
    expl=('Ofta säger att något händer många gånger, men inte alltid. Ofta står efter verbet: Jag äter ofta fisk. Man frågar hur ofta? när man vill veta hur många gånger. Ibland betyder färre gånger än ofta, och oftast betyder de flesta gångerna.',
          '「ofta」は、いつもではないけれど{何度|なんど}も{起|お}こることを{表|あらわ}します。{動詞|どうし}のあとに{置|お}きます：「Jag äter ofta fisk.」。{回数|かいすう}をたずねるときは「hur ofta?（どのくらいよく？）」と{聞|き}きます。「ibland（ときどき）」は「ofta」より{少|すく}なく、「oftast（たいてい）」はほとんどの{場合|ばあい}を{表|あらわ}します。'),
    ex2=('Hur ofta tränar du?', 'どのくらいの{頻度|ひんど}で{運動|うんどう}していますか。')),
  inv=('SO', 1)),
x('ibland', 'adverb', 'A1',
  s('ときどき', 'Några gånger, men inte ofta.', '{何回|なんかい}かあるが、よくではない。',
    'Ibland tar jag bussen.', 'ときどきバスに{乗|の}ります。',
    expl=('Ibland säger att något händer några gånger, men inte ofta. Det står gärna först i meningen, och då kommer verbet direkt efter: Ibland tar jag bussen. Två gånger ibland visar att det är olika från gång till gång: Ibland regnar det, ibland snöar det.',
          '「ibland」は、よくではないけれど{何回|なんかい}か{起|お}こることを{表|あらわ}します。よく{文|ぶん}の{最初|さいしょ}に{置|お}き、そのときはすぐあとに{動詞|どうし}が{来|き}ます：「Ibland tar jag bussen.」。「ibland」を{二回|にかい}{使|つか}うと、そのときによって{違|ちが}うことを{表|あらわ}します：「Ibland regnar det, ibland snöar det.（{雨|あめ}のときもあれば、{雪|ゆき}のときもある）」。'),
    ex2=('Ibland är det kallt, ibland är det varmt.', '{寒|さむ}いときもあれば、{暖|あたた}かいときもあります。')),
  inv=('SO', 1)),
x('vanligtvis', 'adverb', 'A2',
  s('ふだんは、ふつうは', 'Som det är de flesta gångerna; som man brukar göra.', 'たいていの{場合|ばあい}そうである。いつもそうしている。',
    'Vanligtvis börjar jag jobba klockan åtta.', 'ふだんは8{時|じ}に{仕事|しごと}を{始|はじ}めます。',
    expl=('Vanligtvis berättar vad som är det normala, ofta när man ska säga att något är annorlunda den här gången: Vanligtvis tar jag bussen, men i dag går jag. Det betyder nästan samma sak som oftast, men vanligtvis låter lite mer formellt och används gärna om vanor.',
          '「vanligtvis」は、ふつうどうであるかを{言|い}います。{今回|こんかい}は{違|ちが}うと{言|い}いたいときによく{使|つか}います：「Vanligtvis tar jag bussen, men i dag går jag.（ふだんはバスだけど、{今日|きょう}は{歩|ある}きます）」。「oftast」とほとんど{同|おな}じ{意味|いみ}ですが、「vanligtvis」は{少|すこ}しかたい{感|かん}じで、{習慣|しゅうかん}についてよく{使|つか}います。'),
    ex2=('Vi äter vanligtvis klockan sex.', '{私|わたし}たちはふだん6{時|じ}に{食事|しょくじ}をします。')),
  inv='SO'),
x('någon gång', 'phrase', 'A2',
  s('いつか、〜ことがある', 'Vid ett tillfälle, utan att man säger exakt när.', 'いつとはっきり{言|い}わずに、ある{時|とき}に。',
    'Har du varit i Japan någon gång?', '{日本|にほん}に{行|い}ったことがありますか。', order=1,
    expl=('Någon gång betyder en gång eller några gånger, men man säger inte när. I frågor betyder det ungefär har du gjort det: Har du ätit sushi någon gång? Med i veckan eller i månaden säger det hur ofta: någon gång i månaden. Det är mer sällan än ibland.',
          '「någon gång」は、いつかは{言|い}わずに、{一回|いっかい}か{何回|なんかい}かあることを{表|あらわ}します。{疑問文|ぎもんぶん}では「〜したことがありますか」という{意味|いみ}になります：「Har du ätit sushi någon gång?」。「i veckan（{週|しゅう}に）」「i månaden（{月|つき}に）」をつけると{頻度|ひんど}を{表|あらわ}します：「någon gång i månaden（{月|つき}に{一回|いっかい}くらい）」。「ibland」よりも{少|すく}ない{感|かん}じです。'),
    ex2=('Jag går på bio någon gång i månaden.', '{月|つき}に{一回|いっかい}くらい{映画|えいが}を{見|み}に{行|い}きます。')),
  s('いつか（{将来|しょうらい}）', 'En dag i framtiden.', '{将来|しょうらい}のある{日|ひ}に。',
    'Jag vill åka till Japan någon gång.', 'いつか{日本|にほん}に{行|い}きたいです。', order=2, lab='en dag'),
  inv='SO'),
x('nästan aldrig', 'phrase', 'A2',
  s('ほとんど〜ない', 'Mycket få gånger.', 'とても{少|すく}ない{回数|かいすう}しか〜ない。',
    'Jag dricker nästan aldrig kaffe.', '{私|わたし}はコーヒーをほとんど{飲|の}みません。',
    expl=('Nästan aldrig betyder att något händer, men mycket sällan. Det står på samma plats som aldrig och inte, efter verbet: Jag dricker nästan aldrig kaffe. Det är mindre än ibland och mer än aldrig. Man kan också svara bara Nästan aldrig på en fråga med hur ofta.',
          '「nästan aldrig」は、{起|お}こることはあるけれど、とてもまれだという{意味|いみ}です。「aldrig」や「inte」と{同|おな}じ{位置|いち}、{動詞|どうし}のあとに{置|お}きます：「Jag dricker nästan aldrig kaffe.」。「ibland」より{少|すく}なく、「aldrig（{一度|いちど}も〜ない）」よりは{多|おお}いです。「hur ofta?」の{質問|しつもん}に「Nästan aldrig.」とだけ{答|こた}えることもできます。'),
    ex2=('– Hur ofta lagar du mat? – Nästan aldrig.', '「どのくらい{料理|りょうり}する？」「ほとんどしないよ。」')),
  inv='SO'),
x('varje gång', 'phrase', 'A1',
  s('{毎回|まいかい}、〜するたびに', 'Alla gångerna, inte bara några.', 'すべての{回|かい}に。いくつかの{回|かい}だけではない。',
    'Han kommer sent varje gång.', '{彼|かれ}は{毎回|まいかい}{遅|おく}れて{来|き}ます。',
    expl=('Varje gång säger att något händer alla gånger. Det kan också börja en hel mening: varje gång jag ringer, är hon ute. Då betyder det: alla gånger som det händer. Till skillnad från ofta finns det inga gånger då det inte händer.',
          '「varje gång」は、{毎回|まいかい}{起|お}こることを{表|あらわ}します。{主語|しゅご}と{動詞|どうし}のある{文|ぶん}を{続|つづ}けることもできます：「varje gång jag ringer, är hon ute（{電話|でんわ}するたびに、{彼女|かのじょ}は{出|で}かけている）」。「ofta」と{違|ちが}って、そうならない{回|かい}はありません。'),
    ex2=('Varje gång jag ringer, är hon ute.', '{電話|でんわ}するたびに、{彼女|かのじょ}は{出|で}かけています。')),
  inv='SO'),
v('bruka', '1 brukar brukade brukat bruka', 'A2',
  s('（いつも）〜する{習慣|しゅうかん}がある', 'Göra något ofta, som en vana.', '{習慣|しゅうかん}として、よく{何|なに}かをする。',
    'Jag brukar dricka kaffe på morgonen.', '{私|わたし}は{朝|あさ}にコーヒーを{飲|の}むことにしています。', order=1,
    expl=('Bruka visar att något är en vana: Jag brukar ta bussen. Efter brukar kommer ett verb i grundform, oftast utan att. Formen brukade betyder att man hade en vana förr: Jag brukade spela fotboll. Det är vanligare i tal än vanligtvis, som säger samma sak med ett annat ord.',
          '「bruka」は{習慣|しゅうかん}を{表|あらわ}します：「Jag brukar ta bussen.（いつもバスに{乗|の}ります）」。「brukar」のあとには{動詞|どうし}の{原形|げんけい}が{来|き}て、ふつう「att」はつけません。{過去形|かこけい}の「brukade」は「{以前|いぜん}は〜していた」という{意味|いみ}です：「Jag brukade spela fotboll.（{昔|むかし}はサッカーをしていました）」。{同|おな}じことを{表|あらわ}す「vanligtvis」より、{話|はな}し{言葉|ことば}でよく{使|つか}います。'),
    ex2=('Jag brukade spela fotboll när jag var liten.', '{小|ちい}さいころは、よくサッカーをしていました。')),
  s('（{土地|とち}などを）{耕|たがや}す、{使|つか}う', 'Använda något, till exempel jord för att odla.', '{何|なに}かを{使|つか}う。たとえば{作物|さくもつ}を{育|そだ}てるために{土地|とち}を{使|つか}う。',
    'Familjen har brukat jorden i hundra år.', 'その{家族|かぞく}は100{年|ねん}{間|かん}、その{土地|とち}を{耕|たがや}してきました。', order=2, lv='B2', reg='formal', lab='använda'),
  inv=('SO', 1)),
]
words = ['s.ofta.1', 's.ibland.1', 's.oftast.1', 's.för-det-mesta.1', 's.vanligtvis.1', 's.då-och-då.1',
         's.någon-gång.1', 's.nästan-aldrig.1', 's.varje-gång.1', 's.bruka.1']

reading = ('Vad brukar du göra på helgen?', [
 'Yuki och Johan äter lunch tillsammans på fredagen. – Vad brukar du göra på helgen? frågar Yuki.',
 '– Jag spelar ofta fotboll på lördagar, säger Johan. Och på söndagar sover jag för det mesta länge. Ibland går jag på bio med min syster.',
 '– Jag lagar mat med mina vänner, säger Yuki. Vanligtvis lagar vi japansk mat, men då och då lagar vi svensk mat. Oftast blir det gott.',
 '– Har du bakat bröd någon gång? frågar Johan. – Ja, men varje gång jag bakar bröd blir det för hårt, säger Yuki och skrattar.',
 '– Och du, lagar du mat? frågar Yuki. – Nästan aldrig, säger Johan. Jag äter ute i stället.'],
 [ch('q1', 'detail', 'Vad gör Johan ofta på lördagar?', ['Han spelar fotboll', 'Han sover länge', 'Han lagar mat', 'Han går på bio'],
     '– Jag spelar ofta fotboll på lördagar, säger Johan.', 'ヨハンは{土曜日|どようび}によくサッカーをします。'),
  ch('q2', 'usage', 'Vilket ord betyder nästan samma sak som för det mesta i meningen ”på söndagar sover jag för det mesta länge”?', ['oftast', 'ibland', 'nästan aldrig', 'någon gång'],
     'Och på söndagar sover jag för det mesta länge.', '「för det mesta」と「oftast」はどちらも「たいてい」という{意味|いみ}です。'),
  tf('q3', 'inference', 'Johan lagar mat flera gånger i veckan.', False,
     '– Nästan aldrig, säger Johan.', 'ヨハンは{料理|りょうり}をほとんどしません。'),
  ch('q4', 'detail', 'Hur blir brödet när Yuki bakar?', ['För hårt', 'Mycket gott', 'För salt', 'Lite för mjukt'],
     '– Ja, men varje gång jag bakar bröd blir det för hårt, säger Yuki och skrattar.', 'ユキがパンを{焼|や}くと、{毎回|まいかい}{硬|かた}くなりすぎます。'),
  ch('q5', 'usage', 'Hur ofta lagar Yuki och hennes vänner svensk mat?', ['Då och då', 'Varje gång', 'Nästan aldrig', 'Oftast'],
     'Vanligtvis lagar vi japansk mat, men då och då lagar vi svensk mat.', 'スウェーデン{料理|りょうり}はときどき{作|つく}ります。')])
conv = ('Ni berättar för varandra vad ni brukar göra och hur ofta.',
 ['Vad brukar du göra på helgen?', 'Vad gör du ofta, och vad gör du nästan aldrig?', 'Har du bakat bröd någon gång?', 'Vad händer varje gång du träffar dina vänner?'])

kmod('ofta-ibland-och-nastan-aldrig', 'よく・ときどき・ほとんど〜ない',
 'Att berätta hur ofta man gör något och vad man brukar göra, från varje gång till nästan aldrig.',
 '{何|なに}かをどのくらいの{頻度|ひんど}でするか、ふだん{何|なに}をしているかを{話|はな}せるようになります。「{毎回|まいかい}」から「ほとんど〜ない」まで{表|あらわ}せます。',
 'A2', words, reading, conv, E)
textwords(*[w for w in words if w in ('s.ofta.1', 's.ibland.1', 's.vanligtvis.1', 's.någon-gång.1', 's.nästan-aldrig.1', 's.varje-gång.1')])

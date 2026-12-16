import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.uppmuntran.1', usageNote={'sv': 'Uppmuntran är substantivet och uppmuntra är verbet. Att peppa är vardagligare, och en komplimang är en särskild sorts uppmuntran: snälla ord om något bra.',
    'ja': 'uppmuntran は{名詞|めいし}、uppmuntra は{動詞|どうし}です。peppa はもっと{日常的|にちじょうてき}で、komplimang は uppmuntran の{一種|いっしゅ}で、よいことについてのやさしい{言葉|ことば}です。'},
    synonyms=[{'senseId': 's.uppmuntrande.1', 'relation': 'near'}])
fix('s.ge-tummen-upp.1', explanation={'sv': 'Att ge tummen upp betyder att man visar att man gillar eller godkänner något, ofta genom att hålla upp tummen. Man kan göra det med handen, men uttrycket används också när någon säger ja till en idé eller ett förslag. Motsatsen är att ge tummen ner.',
    'ja': '「ge tummen upp」は、{親指|おやゆび}を{立|た}てるなどして、{何|なに}かが{気|き}に{入|い}った、{認|みと}めるということを{示|しめ}すことです。{手|て}で{示|しめ}すこともありますが、アイデアや{提案|ていあん}に{賛成|さんせい}するという{意味|いみ}でも{使|つか}います。{反対|はんたい}は「ge tummen ner（{却下|きゃっか}する）」です。'},
    usageNote={'sv': 'Ge tummen upp visar att man godkänner något, ofta utan ord. Bra jobbat och en komplimang är ord.',
    'ja': 'ge tummen upp は、たいてい{言葉|ことば}を{使|つか}わずに{賛成|さんせい}を{示|しめ}すことです。bra jobbat や komplimang は{言葉|ことば}です。'},
    synonyms=[{'senseId': 's.uppmuntrande.1', 'relation': 'near'}])

reading = ('Idas första lopp', [
 'Ida är trettio år och har aldrig tränat. I våras såg hon sin kollega Maria springa ett långt lopp. Det var mycket inspirerande, och Ida fick inspiration att börja springa själv.',
 'Hon började långsamt, två gånger i veckan. Ibland ville hon sluta, men Maria skickade meddelanden: ”Du klarar det!” Den uppmuntran betydde mycket för Ida.',
 'I september var det dags för hennes första lopp, fem kilometer i parken. Hela familjen kom för att heja på henne. De var en riktig hejarklack, med flaggor och skyltar.',
 'Efter tre kilometer gjorde det ont i benen. Men då såg hon sin pappa vid vägen. Han gav tummen upp och ropade hennes namn. Ida sprang hela vägen i mål.',
 'Efteråt var hon mycket lättad och glad. Hennes bror gav henne en komplimang: – Du sprang fortare än jag trodde! Ida är nu så förtjust i att springa att hon vill göra ett längre lopp nästa år.',
 ], [
  ch('q1', 'detail', 'Vem gav Ida inspiration att börja springa?', ['Hennes kollega Maria', 'Hennes pappa', 'Hennes bror', 'En läkare'],
     'I våras såg hon sin kollega Maria springa ett långt lopp.', 'イーダは{同僚|どうりょう}のマリアが{長|なが}いレースを{走|はし}るのを{見|み}て、{走|はし}りたくなりました。'),
  ch('q2', 'usage', 'Varför skickade Maria meddelandet ”Du klarar det!”?', ['För att uppmuntra Ida', 'För att Ida var sen', 'För att Maria var arg', 'För att bjuda Ida på fika'],
     'Den uppmuntran betydde mycket för Ida.', 'マリアはイーダを{励|はげ}ますためにメッセージを{送|おく}りました。'),
  tf('q3', 'detail', 'Familjen kom inte till loppet.', False,
     'Hela familjen kom för att heja på henne.', '{家族|かぞく}みんなが{応援|おうえん}に{来|き}ました。'),
  ch('q4', 'detail', 'Vad gjorde pappa vid vägen?', ['Han gav tummen upp och ropade hennes namn.', 'Han sprang bredvid henne.', 'Han gav henne vatten.', 'Han tog bilder.'],
     'Han gav tummen upp och ropade hennes namn.', 'お{父|とう}さんは{親指|おやゆび}を{立|た}てて、イーダの{名前|なまえ}を{呼|よ}びました。'),
  tf('q5', 'inference', 'Ida vill fortsätta springa.', True,
     'Ida är nu så förtjust i att springa att hon vill göra ett längre lopp nästa år.', 'イーダは{走|はし}ることが{大好|だいす}きになり、{来年|らいねん}はもっと{長|なが}いレースに{出|で}たいと{思|おも}っています。'),
 ])
conv = ('Ni pratar om att uppmuntra andra och om att få uppmuntran.',
 ['Vem har gett dig mycket uppmuntran i livet?', 'Hur reagerar du när någon ger dig en komplimang?', 'Vad eller vem ger dig inspiration?', 'Hur hejar man på någon i Japan och i Sverige?'])
v2(112, 'att-uppmuntra-andra', 'Att uppmuntra andra', '{人|ひと}を{励|はげ}ます',
   'Lär dig ge andra mod och beröm, heja på någon och berätta vad som ger dig inspiration.',
   'ほかの{人|ひと}を{励|はげ}ましたりほめたり{応援|おうえん}したりし、{何|なに}が{自分|じぶん}にやる{気|き}を{与|あた}えるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'relationer', 'idrott'])

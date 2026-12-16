import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.trattkantarell.1', defSv='En liten brun matsvamp med gul fot som växer i fuktig skog på hösten.',
    defJa='{秋|あき}に、{湿|しめ}った{森|もり}に{生|は}える、{黄色|きいろ}い{柄|え}の{小|ちい}さな{茶色|ちゃいろ}の{食用|しょくよう}きのこ。')
fix('s.kremla.1', defSv='En svamp med ofta röd, gul eller grön hatt och vita blad under hatten som lätt går sönder. Många kremlor går att äta.',
    defJa='{傘|かさ}が{赤|あか}、{黄|き}、{緑|みどり}のことが{多|おお}く、{傘|かさ}の{裏|うら}に{壊|こわ}れやすい{白|しろ}いひだがあるきのこ。{食|た}べられるものが{多|おお}い。')
fix('s.taggsvamp.1',
    examples=[{'sv': 'Taggsvampen är en god och lätt matsvamp.', 'ja': 'カノシタはおいしくて{見分|みわ}けやすい{食用|しょくよう}きのこです。'},
              {'sv': 'Under hatten på taggsvampen satt små mjuka taggar.', 'ja': 'カノシタの{傘|かさ}の{裏|うら}には、{小|ちい}さくてやわらかい{針|はり}がついていました。'}],
    explanation={'sv': 'En taggsvamp har små taggar under hatten, som ser ut som mjuka tänder. Den vanligaste taggsvampen är ljust gul och är en bra svamp för nybörjare, eftersom det finns få andra svampar som liknar den.',
                 'ja': '「taggsvamp」は{傘|かさ}の{裏|うら}に、やわらかい{歯|は}のような{小|ちい}さな{針|はり}があるきのこです。いちばんよく{見|み}られるものは{薄|うす}い{黄色|きいろ}で、{似|に}ているきのこが{少|すく}ないので、{初心者|しょしんしゃ}に{向|む}いています。'})

reading = ('Svampturen', [
 'Det har regnat i två veckor, och nu har svampsäsongen börjat. På lördagen gör Yuki en svamptur med sin kollega Lena. Lena har plockat svamp sedan hon var liten. – Jag ska visa dig mitt svampställe, säger hon. Men du får inte berätta för någon!',
 'De går in i skogen och letar på skogsbotten. Snart ser Yuki något gult på marken. – Kantareller! ropar hon. Lena nickar. Kantarellen är en av de mest populära matsvamparna i Sverige. Den är lätt att känna igen och den är ätlig.',
 'Under ett stort träd står en stor svamp med brun hatt och tjock fot. – Det är en karljohansvamp, säger Lena. Den är en sopp, och under hatten har den små rör i stället för blad. I Italien är den en mycket populär matsvamp.',
 'Lena visar också andra svampar: röda och gröna kremlor, en riska och en ljust gul taggsvamp med små taggar under hatten. – Svart trumpetsvamp växer mest i södra Sverige, säger hon. Och trattkantareller kommer senare på hösten, ända fram till november.',
 'På kvällen rensar de svampen och steker den i smör. Lena gör en sås av svampen, och de äter den på rostat bröd. – Det smakar som skogen, säger Yuki. Nästa helg vill hon gå på svamptur igen.',
 ], [
  ch('q1', 'detail', 'Varför har svampsäsongen börjat?', ['Det har regnat i två veckor', 'Det har varit varmt och torrt', 'Det har blivit vinter', 'Lena har köpt en ny korg'],
     'Det har regnat i två veckor, och nu har svampsäsongen börjat.', '2{週間|しゅうかん}{雨|あめ}が{降|ふ}り{続|つづ}いたので、きのこのシーズンが{始|はじ}まりました。'),
  ch('q2', 'usage', 'Hur skiljer sig en sopp från andra svampar?', ['Den har små rör under hatten', 'Den har ingen hatt', 'Den är alltid gul', 'Den växer bara i november'],
     'Den är en sopp, och under hatten har den små rör i stället för blad.', 'イグチは{傘|かさ}の{裏|うら}にひだではなく{小|ちい}さな{管|くだ}があります。'),
  tf('q3', 'inference', 'Lena vill att Yuki berättar om svampstället för alla.', False,
     'Men du får inte berätta för någon!', 'レーナは、{穴場|あなば}のことを{誰|だれ}にも{言|い}わないようにと{言|い}っています。'),
  ch('q4', 'detail', 'När kommer trattkantarellerna?', ['Senare på hösten', 'Tidigt på våren', 'Mitt i vintern', 'I juni'],
     'Och trattkantareller kommer senare på hösten, ända fram till november.', 'ミキイロウスタケは{秋|あき}の{遅|おそ}い{時期|じき}、11{月|がつ}まで{採|と}れます。'),
  tf('q5', 'detail', 'Yuki tycker om maten som de lagar av svampen.', True,
     '– Det smakar som skogen, säger Yuki.', 'ユキは「{森|もり}の{味|あじ}がする」と{言|い}って、{料理|りょうり}を{楽|たの}しんでいます。'),
 ])
conv = ('Ni pratar om svampar och om mat från skogen.',
 ['Tycker du om svamp? Vilken sort?', 'Vilka svampar äter man ofta i Japan?', 'Skulle du vilja ha ett hemligt svampställe?', 'Hur lagar du helst svamp?'])
v2(76, 'matsvampar-i-svenska-skogar', 'Matsvampar i Sverige', 'スウェーデンの{食用|しょくよう}きのこ',
   'Lär dig känna igen och beskriva vanliga svenska matsvampar och berätta om en svamptur och vad man lagar av svampen.',
   'スウェーデンのよくある{食用|しょくよう}きのこを{見分|みわ}けて{説明|せつめい}し、きのこ{採|と}りや、きのこで{作|つく}る{料理|りょうり}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'natur', 'svamp'])

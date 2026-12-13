import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from km import *
from ka_util import vplan

# betydelser som flyttas fram till dag 38 (och andra betydelser av samma uppslagsord): ord som eleven redan kan
set_sense('s.ställa-in.2', defSv='Välja hur en maskin ska fungera, till exempel vilken temperatur eller vilken tid den ska ha.',
  usageNote={'sv': 'Ställa in en maskin är något helt annat än att ställa in ett möte, som betyder att mötet inte blir av.',
             'ja': '「{機械|きかい}を ställa in する」は、「{会議|かいぎ}を ställa in する（{中止|ちゅうし}する）」とはまったく{違|ちが}う{意味|いみ}です。'})
set_sense('s.på-väg.1', examples=[{'sv': 'Bussen är på väg.', 'ja': 'バスはこちらに{向|む}かっています。'},
                                  {'sv': 'Jag är på väg hem nu.', 'ja': '{今|いま}、{家|いえ}に{帰|かえ}るところです。'}])
set_sense('s.sorry.1', usageNote={'sv': 'Sorry är vanligt i talspråk, särskilt bland unga. När något är allvarligt låter det för lätt; säg då förlåt.',
  'ja': '「sorry」は{話|はな}し{言葉|ことば}、{特|とく}に{若|わか}い{人|ひと}の{間|あいだ}でよく{使|つか}われます。{深刻|しんこく}なことには{軽|かる}すぎるので、「förlåt」を{使|つか}いましょう。'})
set_sense('s.lämna-återbud.1', examples=[{'sv': 'Lämna återbud senast i morgon.', 'ja': '{明日|あした}までに{欠席|けっせき}の{連絡|れんらく}をしてください。'},
  {'sv': 'Två personer har lämnat återbud till festen.', 'ja': '2{人|ふたり}からパーティーの{欠席|けっせき}の{連絡|れんらく}がありました。'}],
  usageNote={'sv': 'Man lämnar återbud när man inte kan komma, till exempel för att man måste göra något annat. Det är artigare än att bara inte komma.',
             'ja': 'ほかにすることがあるなどで{行|い}けないときに{欠席|けっせき}を{伝|つた}えます。{黙|だま}って{行|い}かないより{礼儀正|れいぎただ}しいやり{方|かた}です。'})

E = [
v('hinna', '4 hinner hann hunnit hinn', 'A2',
  s('{時間|じかん}がある、{間|ま}に{合|あ}う', 'Ha tid nog att göra något innan det är för sent.', '{時間|じかん}が{足|た}りなくなる{前|まえ}に{何|なに}かをすることができる。', 'Jag hinner inte äta frukost i dag.', '{今日|きょう}は{朝|あさ}ごはんを{食|た}べる{時間|じかん}がない。', lab='ha tid', order=1,
    ex2=('Hann du läsa boken?', 'その{本|ほん}、{読|よ}む{時間|じかん}あった？'),
    expl=('Hinna betyder att tiden räcker: hinner du äta? Man använder det mycket när man har bråttom eller är sen. Ha tid säger mer om man är ledig eller inte, men hinna säger om man klarar något innan tiden är slut.',
          '「hinna」は、{時間|じかん}が{足|た}りるという{意味|いみ}です（hinner du äta?＝{食|た}べる{時間|じかん}ある？）。{急|いそ}いでいるときや{遅|おく}れているときによく{使|つか}います。「ha tid」は{手|て}が{空|あ}いているかどうかを{言|い}いますが、「hinna」は{時間|じかん}が{終|お}わる{前|まえ}にやり{終|お}えられるかを{言|い}います。')),
  s('{間|ま}に{合|あ}う（{着|つ}く）', 'Komma fram innan det är för sent.', '{遅|おそ}くなる{前|まえ}に{着|つ}く。', 'Vi hann till bussen.', 'バスに{間|ま}に{合|あ}った。', lab='komma i tid', order=2,
    ex2=('Jag hinner inte dit förrän klockan sju.', '7{時|じ}までにはそこに{着|つ}けない。')),
  s('（ある{所|ところ}まで）{進|すす}む', 'Komma så här långt med något.', '{何|なに}かをここまで{進|すす}める。', 'Hur långt har du hunnit med boken?', 'その{本|ほん}、どこまで{読|よ}んだ？', lab='komma långt', order=3, lv='B1'),
  inv=('SO', 1)),
x('det kom något emellan', 'phrase', 'B1',
  s('{急用|きゅうよう}ができた', 'Något man säger när man inte kan komma för att något annat har hänt.', 'ほかのことが{起|お}きて{行|い}けなくなったときに{言|い}う{言葉|ことば}。', 'Förlåt, jag kan inte i kväll. Det kom något emellan.', 'ごめん、{今夜|こんや}は{無理|むり}なんだ。{急用|きゅうよう}ができちゃって。',
    ex2=('Vi skulle ses, men det kom något emellan på jobbet.', '{会|あ}う{予定|よてい}だったけど、{仕事|しごと}で{急用|きゅうよう}が{入|はい}った。'),
    expl=('Det kom något emellan är ett vanligt sätt att säga att planerna har ändrats, utan att man måste berätta varför. Det låter artigt, men man säger inte vad som hänt. Om man vill vara ärlig mot en nära vän berättar man ofta vad det var efteråt.',
          '「det kom något emellan」は、{理由|りゆう}を{言|い}わなくても{予定|よてい}が{変|か}わったことを{伝|つた}えられる、よくある{言|い}い{方|かた}です。{丁寧|ていねい}ですが、{何|なに}があったかは{言|い}いません。{親|した}しい{友|とも}だちには、あとで{何|なに}があったかを{話|はな}すことが{多|おお}いです。')),
  inv='SO'),
]
words = ['s.ställa-in.1', 's.boka-om.1', 's.försova-sig.1', 's.på-väg.1', 's.hinna.1', 's.det-kom-något-emellan.1', 's.i-sista-minuten.1', 's.skjuta-upp.1', 's.sorry.1', 's.lämna-återbud.1']
reading = ('Förlåt, jag är sen!', [
 'Johan och Kenji ska plugga tillsammans klockan nio. Men Johan försover sig. Klockan halv tio skriver han: ”Sorry! Jag är på väg nu. Är där om tjugo minuter.”',
 'Kenji svarar: ”Ingen stress. Men hinner du äta frukost?” Johan skriver: ”Nej, jag hann inte ens dricka kaffe.”',
 'På eftermiddagen ska de spela fotboll med kursen, men det regnar så mycket att de ställer in matchen. De skjuter upp den till nästa vecka.',
 'På kvällen ska Kenji och några vänner äta på restaurang med Yuki. Men i sista minuten skriver Yuki: ”Förlåt, det kom något emellan. Min syster har blivit sjuk.”',
 'Två andra har också lämnat återbud, så Yuki bokar om bordet till lördag. Kenji tycker att det är skönt att få en lugn kväll hemma.'],
 [tf('q1', 'detail', 'Johan kommer i tid till Kenji.', False,
     'Men Johan försover sig.', 'ヨハンは{寝坊|ねぼう}しました。'),
  ch('q2', 'usage', 'Vad betyder Johans ”jag är på väg”?', ['Han har gått hemifrån och kommer snart', 'Han är hemma och sover', 'Han har redan kommit fram', 'Han kommer inte alls'],
     'Jag är på väg nu.', '「{今|いま}{向|む}かっている」という{意味|いみ}です。'),
  ch('q3', 'detail', 'Varför ställer de in matchen?', ['Det regnar mycket', 'Johan är sen', 'Yuki är sjuk', 'De har ingen boll'],
     'På eftermiddagen ska de spela fotboll med kursen, men det regnar så mycket att de ställer in matchen.', '{雨|あめ}がひどいので{試合|しあい}を{中止|ちゅうし}します。'),
  ch('q4', 'usage', 'Vad har hänt när Yuki skriver ”det kom något emellan”?', ['Hennes syster har blivit sjuk', 'Hon har försovit sig', 'Restaurangen är stängd', 'Hon har glömt tiden'],
     'Min syster har blivit sjuk.', 'ユキの{姉妹|しまい}が{病気|びょうき}になりました。'),
  tf('q5', 'inference', 'Kenji är inte så ledsen över att middagen blir flyttad.', True,
     'Kenji tycker att det är skönt att få en lugn kväll hemma.', 'ケンジは{家|いえ}でのんびりできるのがうれしいのです。')])
conv = ('Du är sen eller måste ställa in något med en kompis.',
 ['Vad skriver du till en kompis när du är sen?', 'Hur säger du att du inte kan komma, utan att berätta varför?', 'Har du någon gång försovit dig? Vad hände?', 'Hur viktigt är det att komma i tid i Japan och i Sverige?'])
vplan(anim=['s.hinna.1'], text=['s.det-kom-något-emellan.1'])
kmod('bli-sen-och-stalla-in', '{遅|おく}れる・キャンセルする',
     'Lär dig säga till en kompis att du är sen, att du inte hinner eller att du måste ställa in eller flytta en träff.',
     '{友|とも}だちに、{遅|おく}れること、{間|ま}に{合|あ}わないこと、{約束|やくそく}を{取|と}り{消|け}したり{変|か}えたりしなければならないことを{伝|つた}えられるようになります。',
     'A2', words, reading, conv, E)

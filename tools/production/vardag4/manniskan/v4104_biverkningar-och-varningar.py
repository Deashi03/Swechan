import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.överfunktion.1', defSv='När ett organ, till exempel körteln i halsen, arbetar för mycket.',
    defJa='{首|くび}にある{腺|せん}などの{臓器|ぞうき}の{働|はたら}きが{強|つよ}すぎること。',
    examples=[{'sv': 'Vid överfunktion i körteln i halsen kan hjärtat slå mycket fort.', 'ja': '{首|くび}の{腺|せん}（{甲状腺|こうじょうせん}）の{機能亢進|きのうこうしん}では、{心臓|しんぞう}がとても{速|はや}く{打|う}つことがあります。'},
              {'sv': 'Överfunktionen gjorde att hon gick ner i vikt.', 'ja': '{機能亢進|きのうこうしん}のせいで、{彼女|かのじょ}は{体重|たいじゅう}が{減|へ}りました。'}],
    explanation={'sv': 'Överfunktion är motsatsen till underfunktion: organet gör för mycket. Vid överfunktion i körteln i halsen går ämnesomsättningen för fort. Man kan bli rastlös och svettig, hjärtat kan slå fort och man kan gå ner i vikt fast man äter mycket. Det kan behandlas med medicin eller på andra sätt.',
                 'ja': '「överfunktion」は「underfunktion（{機能低下|きのうていか}）」の{反対|はんたい}で、{臓器|ぞうき}が{働|はたら}きすぎることです。{首|くび}にある{甲状腺|こうじょうせん}の{機能亢進|きのうこうしん}では{代謝|たいしゃ}が{速|はや}くなりすぎます。{落|お}ち{着|つ}きがなくなる、{汗|あせ}をかく、{心臓|しんぞう}が{速|はや}く{打|う}つ、たくさん{食|た}べても{体重|たいじゅう}が{減|へ}る、などが{起|お}こります。{薬|くすり}などで{治療|ちりょう}できます。'})
reading = ('Kenji läser bipacksedeln', [
 'Kenji har fått en ny medicin mot oro av sin läkare. Hemma läser han bipacksedeln noga. Det första han ser är en röd varningstriangel på förpackningen. Den betyder att medicinen kan vara trafikfarlig.',
 'Bland biverkningarna står dåsighet. ”Kör inte bil om du känner dig trött”, står det. Kenji har bil och kör till jobbet varje dag. Han bestämmer sig för att ta bussen de första veckorna, så att han inte riskerar en olycka.',
 'Det står också om interaktion med andra läkemedel. Kenji tar redan en medicin för sin överfunktion i körteln i halsen. Han ringer vårdcentralen och frågar om det går bra att ta båda. – Ja, säger sjuksköterskan, men visa alltid din lista över mediciner när du får något nytt.',
 'Längre ner läser han att medicinen kan ge beroende om man tar den länge. Om man slutar för snabbt kan man få abstinens, till exempel oro och dålig sömn. Därför ska man alltid prata med läkaren innan man slutar.',
 'Till sist står det att Läkemedelsverket har godkänt medicinen. Kenji känner sig lugnare. Medicinen är säker, tänker han, men det krävs försiktighet. Han lägger bipacksedeln i lådan, så att han kan läsa den igen.'],
 [ch('q1', 'detail', 'Vad betyder den röda varningstriangeln på förpackningen?', ['Att medicinen kan vara trafikfarlig', 'Att medicinen är gammal', 'Att medicinen är dyr', 'Att man ska ta den på morgonen'],
     'Den betyder att medicinen kan vara trafikfarlig.', '{運転|うんてん}に{影響|えいきょう}が{出|で}るかもしれない{薬|くすり}だという{意味|いみ}です。'),
  tf('q2', 'detail', 'Kenji fortsätter att köra bil till jobbet de första veckorna.', False,
     'Han bestämmer sig för att ta bussen de första veckorna, så att han inte riskerar en olycka.', '{最初|さいしょ}の{数週間|すうしゅうかん}はバスで{通勤|つうきん}することにしました。'),
  ch('q3', 'usage', 'Vad är en interaktion mellan läkemedel?', ['När två läkemedel påverkar varandra', 'När man glömmer att ta medicinen', 'När medicinen är för gammal', 'När man tar medicinen med mat'],
     'Det står också om interaktion med andra läkemedel.', '{二|ふた}つの{薬|くすり}がお{互|たが}いに{影響|えいきょう}し{合|あ}うことです。'),
  ch('q4', 'detail', 'Vad kan hända om man slutar för snabbt med medicinen?', ['Man kan få abstinens.', 'Man kan få dåsighet.', 'Man blir starkare.', 'Ingenting händer.'],
     'Om man slutar för snabbt kan man få abstinens, till exempel oro och dålig sömn.', '{急|きゅう}にやめると{離脱症状|りだつしょうじょう}が{出|で}ることがあります。'),
  tf('q5', 'inference', 'Kenji tänker läsa bipacksedeln igen senare.', True,
     'Han lägger bipacksedeln i lådan, så att han kan läsa den igen.', 'また{読|よ}めるように、{添付文書|てんぷぶんしょ}を{引|ひ}き{出|だ}しにしまいます。')],
)
conv = ('Ni pratar om mediciner, biverkningar och varningar.',
 ['Brukar du läsa bipacksedeln när du får en ny medicin?', 'Vad gör du om du får en biverkning?',
  'Varför tror du att vissa mediciner är trafikfarliga?', 'Hur ser varningar på mediciner ut i Japan?'])
v4(104, 'biverkningar-och-varningar', 'Biverkningar och varningar', '{副作用|ふくさよう}と{注意書|ちゅういが}き',
   'Lär dig förstå varningar och information om biverkningar när du får ett nytt läkemedel.',
   '{新|あたら}しい{薬|くすり}をもらったとき、{注意書|ちゅういが}きや{副作用|ふくさよう}の{説明|せつめい}が{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'läkemedel'],
   factSources=[('En röd varningstriangel på ett läkemedel betyder att det kan påverka förmågan att köra bil.', 'Läkemedelsverket: Varningstriangel', 'årligen')])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.challa.1', defSv='Ett lite sött bröd som ser ut som ett tjockt rep, och som judar äter på sabbaten och på högtider.', defJa='ユダヤ{人|じん}が{安息日|あんそくび}や{祝祭日|しゅくさいじつ}に{食|た}べる、{太|ふと}いロープのように{編|あ}んだ{形|かたち}の{少|すこ}し{甘|あま}いパン。')
reading = ('Veckans vilodag och årets högtider', [
 'I judendomen har tiden en tydlig rytm. Varje vecka kommer sabbaten, och under året kommer flera stora högtider. Många av dem påminner om berättelser i Toran, och de flesta firas både i synagogan och hemma.',
 'Sabbaten börjar när solen går ner på fredagen och slutar när det blir mörkt på lördagen. Enligt skapelseberättelsen vilade Gud den sjunde dagen, och därför är sabbaten en dag för vila, familj och bön. På fredagskvällen tänder man ljus, och på bordet ligger två challor, ett lite sött bröd som ser ut som ett tjockt rep. I synagogan har män en kippa på huvudet, och man läser och sjunger ur en bönbok, ofta på hebreiska.',
 'Det judiska nyåret, rosh hashana, firas på hösten. Man äter äpple med honung och önskar varandra ett sött nytt år. Tio dagar senare kommer jom kippur, årets mest heliga dag. Då fastar vuxna i ungefär 25 timmar och ber både Gud och de människor de har gjort illa om förlåtelse.',
 'Strax efter kommer sukkot. Då bygger man en lövhydda med tak av grenar och löv, så att man kan se stjärnorna genom taket. Den påminner om tiden då folket enligt Bibeln vandrade i öknen och bodde i enkla hyddor. På våren firas pesach, som handlar om hur folket lämnade Egypten, där de hade varit slavar. Högtiden handlar alltså om frihet.',
 'Alla judar firar inte på samma sätt. En del följer alla regler, medan andra mest äter en god middag med familjen. En symbol som de flesta känner igen är davidsstjärnan, en stjärna med sex spetsar, som också finns på Israels flagga.',
 ], [
  ch('q1', 'detail', 'När börjar sabbaten?', ['När solen går ner på fredagen', 'På lördagsmorgonen', 'På söndagen', 'När det blir mörkt på lördagen'],
     'Sabbaten börjar när solen går ner på fredagen och slutar när det blir mörkt på lördagen.', '{安息日|あんそくび}は{金曜日|きんようび}の{日没|にちぼつ}に{始|はじ}まり、{土曜日|どようび}に{暗|くら}くなると{終|お}わります。'),
  ch('q2', 'detail', 'Vad äter man på rosh hashana?', ['Äpple med honung', 'Challa med fisk', 'Ingenting', 'Bröd utan socker'],
     'Man äter äpple med honung och önskar varandra ett sött nytt år.', 'りんごにはちみつをつけて{食|た}べ、{甘|あま}い{新年|しんねん}になるよう{願|ねが}い{合|あ}います。'),
  tf('q3', 'usage', 'På jom kippur äter man en stor festmiddag.', False,
     'Då fastar vuxna i ungefär 25 timmar och ber både Gud och de människor de har gjort illa om förlåtelse.', 'ヨム・キプールには、{大人|おとな}は{約|やく}25{時間|じかん}{断食|だんじき}して{許|ゆる}しを{求|もと}めます。'),
  ch('q4', 'inference', 'Varför bygger man en lövhydda under sukkot?', ['Den påminner om hyddorna i öknen', 'Den skyddar mot regnet', 'Man vill se solen', 'Den används för att baka challa'],
     'Den påminner om tiden då folket enligt Bibeln vandrade i öknen och bodde i enkla hyddor.', '{聖書|せいしょ}によれば{人々|ひとびと}が{荒|あ}れ{野|の}を{旅|たび}して{簡素|かんそ}な{小屋|こや}に{住|す}んでいた{時代|じだい}を{思|おも}い{出|だ}させるからです。'),
  tf('q5', 'detail', 'Pesach handlar om frihet.', True,
     'Högtiden handlar alltså om frihet.', 'ペサハは{自由|じゆう}についての{祭|まつ}りです。'),
 ])
conv = ('Ni jämför judiska högtider med högtider i Japan och Sverige.',
 ['Vilken japansk högtid liknar rosh hashana eller jom kippur på något sätt?', 'Har du en dag i veckan som du gärna vilar på? Vad gör du då?', 'Vilken av högtiderna i texten skulle du helst vilja vara med på? Varför?', 'Varför tror du att högtider ofta handlar om mat?'])
fd(302, 'sabbat-och-hogtider-i-judendomen', 'Sabbat och högtider i judendomen', 'ユダヤ{教|きょう}の{安息日|あんそくび}と{祝祭日|しゅくさいじつ}',
   'Lär dig berätta hur judar firar sabbaten varje vecka och de stora högtiderna under året. Du kan också förklara på svenska vad högtiderna påminner om och hur de firas hemma och i synagogan.',
   'ユダヤ{人|じん}が{毎週|まいしゅう}の{安息日|あんそくび}と{一年|いちねん}の{大|おお}きな{祝祭日|しゅくさいじつ}をどのように{祝|いわ}うかを{説明|せつめい}できるようになります。また、それぞれの{祭|まつ}りが{何|なに}を{思|おも}い{出|だ}させるのか、{家庭|かてい}やシナゴーグでどう{祝|いわ}われるのかを、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'B1', reading, conv, tags=['historia', 'religion', 'judendom'])

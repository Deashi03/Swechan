import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.skyddsrond.1', examples=[{'sv': 'På skyddsronden såg de att det stod lådor framför en dörr som måste vara fri om det börjar brinna.', 'ja': '{安全巡視|あんぜんじゅんし}で、{火事|かじ}のときに{空|あ}けておかなければならないドアの{前|まえ}に{箱|はこ}が{置|お}いてあるのが{見|み}つかりました。'},
    {'sv': 'Chefen och skyddsombudet går en skyddsrond två gånger om året.', 'ja': '{上司|じょうし}と{安全衛生委員|あんぜんえいせいいいん}は、{年|ねん}に{二回|にかい}{安全巡視|あんぜんじゅんし}をします。'}])
fix('s.utbränd.1', explanation={'sv': 'Den som är utbränd har haft för mycket stress under lång tid och har inte längre någon energi kvar. Man kan inte koncentrera sig, glömmer saker, sover dåligt och orkar inte arbeta. Det kan ta lång tid att bli frisk.',
    'ja': '「utbränd」は、{長|なが}い{間|あいだ}ストレスが{多|おお}すぎて、もう{力|ちから}が{残|のこ}っていない{状態|じょうたい}です。{集中|しゅうちゅう}できない、{物忘|ものわす}れをする、よく{眠|ねむ}れない、{働|はたら}けない、などが{起|お}こります。{回復|かいふく}するには{長|なが}い{時間|じかん}がかかることがあります。'})
reading = ('En säker arbetsplats', [
 'Lars arbetar på ett bygge i Malmö. Han är också skyddsombud. Det betyder att han ska se till att arbetsmiljön är bra och att hans kollegor kan arbeta i säkerhet. Arbetsgivaren har ändå huvudansvaret för arbetsmiljön.',
 'Varje månad går Lars och chefen en skyddsrond. Förra gången hittade de en trasig stege. De gjorde en riskbedömning och bestämde att stegen skulle bort direkt. – Det är bättre att förebygga än att vänta på en olycka, säger Lars.',
 'För några veckor sedan föll en tung låda ner från en hylla, precis bredvid en ny kollega. Ingen skadades, men det var ett allvarligt tillbud. Lars rapporterade det, och arbetsgivaren anmälde det till myndigheten.',
 'På bygget måste alla ha skyddsutrustning: hjälm, skyddsglasögon och hörselskydd när det är högt ljud. Många arbetsskador beror också på tunga lyft och dåliga arbetsställningar. Därför har firman köpt nya hjälpmedel, så att man inte behöver lyfta allt själv. Nu är arbetet mer ergonomiskt.',
 'Men en bra arbetsmiljö handlar inte bara om kroppen. Lars kompis Olle arbetade för mycket i flera år och blev till slut utbränd. Han hade också stora lån på huset, och som låntagare kände han ännu mer stress när räntan gick upp. – Stress är också en risk, säger Lars. Den måste man prata om på jobbet.'],
 [ch('q1', 'detail', 'Vad hittade Lars och chefen på den senaste skyddsronden?', ['En trasig stege', 'En farlig maskin', 'En låda på golvet', 'Ett trasigt fönster'],
     'Förra gången hittade de en trasig stege.', '{壊|こわ}れたはしごを{見|み}つけました。'),
  ch('q2', 'usage', 'Varför kallas det som hände med lådan ett tillbud?', ['Det blev nästan en olycka, men ingen skadades.', 'Någon skadades allvarligt.', 'Lådan var för tung att lyfta.', 'Lådan var trasig.'],
     'Ingen skadades, men det var ett allvarligt tillbud.', '{事故|じこ}になりかけたけれど、{誰|だれ}もけがをしなかったからです。'),
  ch('q3', 'inference', 'Varför har firman köpt nya hjälpmedel?', ['Många arbetsskador beror på tunga lyft.', 'Kollegorna ville ha nya hjälmar.', 'Det var för mycket ljud.', 'En myndighet kom på besök.'],
     'Många arbetsskador beror också på tunga lyft och dåliga arbetsställningar.', '{重|おも}い{物|もの}を{持|も}ち{上|あ}げることが、{多|おお}くの{労働災害|ろうどうさいがい}の{原因|げんいん}だからです。'),
  tf('q4', 'detail', 'Skyddsombudet har huvudansvaret för arbetsmiljön.', False,
     'Arbetsgivaren har ändå huvudansvaret för arbetsmiljön.', '{主|おも}な{責任|せきにん}は{雇用主|こようぬし}にあります。'),
  tf('q5', 'inference', 'Lars tycker att stress hör till arbetsmiljön.', True,
     'Den måste man prata om på jobbet.', 'ラーシュは、ストレスも{職場環境|しょくばかんきょう}のリスクで、{職場|しょくば}で{話|はな}し{合|あ}うべきだと{考|かんが}えています。')])
conv = ('Ni pratar om arbetsmiljö och säkerhet på jobbet.',
 ['Hur ser en bra arbetsmiljö ut för dig?', 'Vilken skyddsutrustning behövs i olika yrken?',
  'Har du varit med om ett tillbud eller en olycka på jobbet eller i skolan?', 'Vad kan man göra för att inte bli utbränd?'])
v3(242, 'arbetsmiljo-och-sakerhet', 'Arbetsmiljö och säkerhet', '{職場環境|しょくばかんきょう}と{安全|あんぜん}',
   'Här lär du dig att tala om säkerhet och hälsa på jobbet. Du förstår vad ett skyddsombud gör, kan berätta om risker, olyckor och tillbud och vet vilken skyddsutrustning som behövs.',
   '{職場|しょくば}の{安全|あんぜん}と{健康|けんこう}について{話|はな}せるようになります。{安全衛生委員|あんぜんえいせいいいん}の{役割|やくわり}がわかり、リスクや{事故|じこ}、ヒヤリハットについて{話|はな}し、どんな{保護具|ほごぐ}が{必要|ひつよう}かがわかるようになります。',
   'B2', reading, conv, tags=['vardag', 'arbete', 'arbetsmiljö'],
   factSources=[{'text': 'Arbetsgivaren har huvudansvaret för arbetsmiljön. Allvarliga olyckor och allvarliga tillbud ska anmälas till Arbetsmiljöverket utan dröjsmål.', 'source': 'Arbetsmiljölagen (1977:1160), 3 kap. 2 och 3 a §§', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Skyddsombud ska utses på arbetsställen med minst fem arbetstagare och kan stoppa arbete vid omedelbar och allvarlig fara.', 'source': 'Arbetsmiljölagen (1977:1160), 6 kap. 2 och 7 §§', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Arbetsgivaren ska regelbundet undersöka arbetsförhållandena, bedöma risker och åtgärda det som behövs (systematiskt arbetsmiljöarbete). Skyddsronder är ett vanligt sätt att undersöka arbetsmiljön.', 'source': 'Arbetsmiljöverkets föreskrifter om systematiskt arbetsmiljöarbete (AFS 2023:1)', 'checked': '2026-12-02', 'recheck': 'årligen'}, {'text': 'Arbetsskador anmäls till Försäkringskassan.', 'source': 'Försäkringskassan: Arbetsskada', 'checked': '2026-12-02', 'recheck': 'årligen'}])

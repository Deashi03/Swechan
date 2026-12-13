import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.visa-uppskattning.1', explanation={
    'sv': 'Att visa uppskattning är att visa någon att man är glad för det hen gör, med ett tack, några vänliga ord eller en liten present. Då känner den andra att någon har sett hen.',
    'ja': '「visa uppskattning」は、お{礼|れい}や{優|やさ}しい{言葉|ことば}、ちょっとしたプレゼントで、{相手|あいて}のしてくれることをうれしく{思|おも}っていると{示|しめ}すことです。そうすると{相手|あいて}は、{自分|じぶん}を{見|み}てくれている{人|ひと}がいると{感|かん}じます。'})
fix('s.uppmärksamma.1', synonyms=[{'senseId': 's.erkänsla.1', 'relation': 'related'}], usageNote={
    'sv': 'När någon uppmärksammar ens arbete får man känslan av att andra har sett vad man har gjort.',
    'ja': '{誰|だれ}かが{自分|じぶん}の{仕事|しごと}を{取|と}り{上|あ}げてくれると、{自分|じぶん}のしたことをほかの{人|ひと}が{見|み}てくれたという{気持|きも}ちになれます。'})
fix('s.ta-för-givet.1', usageNote={
    'sv': 'Ta för givet är att inte ens tänka på att något kan vara annorlunda. Anta är att tro något, men veta att man inte är säker. Förutsätta ligger nära ta för givet, men är mer formellt.',
    'ja': 'ta för givet は、ほかの{可能性|かのうせい}をまったく{考|かんが}えないことです。anta は、{確|たし}かではないとわかっていながらそう{思|おも}うことです。förutsätta は ta för givet に{近|ちか}いですが、もっと{改|あらた}まった{言|い}い{方|かた}です。'})
reading = ('Ett tack till Lars', [
 'Lars är sjuttio år och bor på första våningen i ett hus med tolv lägenheter. Varje vinter går han ut tidigt på morgonen och tar bort snön framför porten. Han gör det för alla, och ingen har bett honom om det.',
 'De flesta grannar har bara tagit för givet att snön försvinner. Men en morgon i januari är det Maja som lägger märke till att Lars går långsamt och håller handen mot ryggen. Hon förstår att arbetet är tungt för honom.',
 'Maja pratar med de andra grannarna. – Vi borde uppmärksamma det han gör, säger hon. Alla tycker att det är en bra idé. De köper blommor och choklad och skriver ett kort: ”Hjärtligt tack för att du tar hand om oss varje vinter!”',
 'På lördagen ringer de på hos Lars, och Maja ger honom presenten. – Det här är en liten uppmärksamhet som tack för all hjälp, säger hon. Lars blir tyst en stund. Han hade inte trott att någon hade sett det.',
 '– Jag uppskattar det här mycket, säger han till slut. Lars känner sig uppskattad, och grannarna känner tacksamhet. Nästa vinter hjälper några av dem honom med snön. Maja tycker att det är lätt att visa uppskattning, men att man ofta glömmer det.'],
 [ch('q1', 'detail', 'Vad gör Lars varje vinter?', ['Han tar bort snön framför porten', 'Han bakar till grannarna', 'Han lagar grannarnas cyklar', 'Han städar i tvättstugan'],
     'Varje vinter går han ut tidigt på morgonen och tar bort snön framför porten.', '{毎年|まいとし}{冬|ふゆ}になると、{朝早|あさはや}く{外|そと}に{出|で}て、{玄関|げんかん}の{前|まえ}の{雪|ゆき}をどけます。'),
  tf('q2', 'detail', 'Maja lägger märke till att Lars går långsamt.', True,
     'Men en morgon i januari är det Maja som lägger märke till att Lars går långsamt och håller handen mot ryggen.', 'マヤは、ラーシュがゆっくり{歩|ある}き、{腰|こし}に{手|て}を{当|あ}てていることに{気|き}づきます。'),
  ch('q3', 'usage', 'Grannarna ger Lars ”en liten uppmärksamhet”. Vad är det?', ['En liten present', 'Ett kort möte', 'En fråga om snön', 'En ny granne'],
     'De köper blommor och choklad och skriver ett kort: ”Hjärtligt tack för att du tar hand om oss varje vinter!”', '「en liten uppmärksamhet」は、{花|はな}やチョコレートのような、ちょっとしたプレゼントのことです。'),
  ch('q4', 'inference', 'Varför har grannarna inte tackat Lars tidigare?', ['De har tagit för givet att snön försvinner', 'De tycker inte om honom', 'De har aldrig sett snön', 'Lars har bett dem att inte göra det'],
     'De flesta grannar har bara tagit för givet att snön försvinner.', 'ほとんどの{住人|じゅうにん}は、{雪|ゆき}がなくなるのを{当|あ}たり{前|まえ}のことだと{思|おも}っていました。'),
  tf('q5', 'inference', 'Lars väntade sig en present från grannarna.', False,
     'Han hade inte trott att någon hade sett det.', 'ラーシュは、{誰|だれ}かが{気|き}づいているとは{思|おも}っていませんでした。')])
conv = ('Ni pratar om att tacka och visa uppskattning.',
 ['Vem i ditt liv tar du ibland för givet?', 'Hur visar man uppskattning på jobbet i Japan och i Sverige?',
  'Vad är en bra liten uppmärksamhet att ge en granne?', 'När kände du dig senast riktigt uppskattad?'])
vd(136, 'tacka-nagon-som-hjalper-till', 'Tacka någon som hjälper till', '{手伝|てつだ}ってくれる{人|ひと}にお{礼|れい}をする',
   'Lär dig visa att du är glad för det andra gör, med ord och med en liten present, och prata om saker man tar för givet.',
   'ほかの{人|ひと}がしてくれることへの{感謝|かんしゃ}を、{言葉|ことば}やちょっとしたプレゼントで{示|しめ}し、{当|あ}たり{前|まえ}だと{思|おも}っていることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['tacksamhet', 'grannar', 'uppskattning'])

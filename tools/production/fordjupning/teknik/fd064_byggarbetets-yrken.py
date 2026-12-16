import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.platschef.1', examples=[
 {'sv': 'Platschefen går runt på bygget varje morgon.', 'ja': '{現場所長|げんばしょちょう}は{毎朝|まいあさ}、{現場|げんば}を{見|み}て{回|まわ}ります。'},
 {'sv': 'Ring platschefen om materialet inte kommer i tid.', 'ja': '{資材|しざい}が{時間|じかん}どおりに{届|とど}かなかったら、{現場所長|げんばしょちょう}に{電話|でんわ}してください。'}])
reading = ('Vem gör vad på bygget?', [
 'Ett stort bygge, till exempel ett hus med fyrtio lägenheter, kräver många olika yrken. Arbetet följer en viss ordning, och varje yrke har sin uppgift. Därför är det viktigt att alla vet vem som gör vad och när.',
 'Först gör betongarbetarna grunden. Sedan reser man stommen, och kranföraren lyfter tunga delar på plats från kranen högt uppe. Murare bygger väggar av sten eller tegel, till exempel i trapphuset.',
 'När huset har fått tak och fönster kommer fler hantverkare. Plåtslagaren lägger plåt på taket och runt fönstren. Plattsättaren sätter kakel och plattor i badrummen, och golvläggaren lägger golv i rummen. Elektriker, rörmokare och målare kommer ofta från mindre företag som byggföretaget har anlitat.',
 'Platschefen har ansvar för hela bygget: planen, pengarna, säkerheten och personalen. Hon eller han har också kontakt med kunden. Varje grupp av arbetare har dessutom en arbetsledare, som varje morgon berättar vad gruppen ska göra och ser till att arbetet blir rätt gjort.',
 'I dag måste byggföretagen också tänka på klimatet. Betong och stål ger ett stort klimatavtryck, alltså mycket utsläpp av koldioxid när de tillverkas. Därför bygger man allt oftare höga hus med stomme av trä, och man försöker använda gammalt material en gång till. Det ställer nya krav på dem som arbetar på bygget.'],
 [ch('q1', 'detail', 'Vem gör grunden?', ['Betongarbetarna', 'Murarna', 'Plåtslagaren', 'Golvläggaren'],
     'Först gör betongarbetarna grunden.', '{最初|さいしょ}にコンクリート{工|こう}が{基礎|きそ}をつくります。'),
  tf('q2', 'detail', 'Plattsättaren lägger plåt på taket.', False,
     'Plåtslagaren lägger plåt på taket och runt fönstren.', '{屋根|やね}に{金属板|きんぞくばん}を{張|は}るのは{板金工|ばんきんこう}です。タイル{職人|しょくにん}は{浴室|よくしつ}にタイルを{張|は}ります。'),
  ch('q3', 'usage', 'Vem har ansvar för hela bygget?', ['Platschefen', 'Arbetsledaren', 'Kranföraren', 'Muraren'],
     'Platschefen har ansvar för hela bygget: planen, pengarna, säkerheten och personalen.', '{現場所長|げんばしょちょう}は、{計画|けいかく}、お{金|かね}、{安全|あんぜん}、{人員|じんいん}など、{現場|げんば}{全体|ぜんたい}に{責任|せきにん}を{持|も}ちます。'),
  tf('q4', 'inference', 'Ett hus med stomme av trä kan ge mindre utsläpp än ett hus av betong.', True,
     'Betong och stål ger ett stort klimatavtryck, alltså mycket utsläpp av koldioxid när de tillverkas.', 'コンクリートや{鋼|はがね}は{作|つく}るときに{二酸化炭素|にさんかたんそ}を{多|おお}く{出|だ}すので、{木|き}の{骨組|ほねぐ}みのほうが{排出|はいしゅつ}を{減|へ}らせます。'),
  ch('q5', 'inference', 'Varför har varje grupp en arbetsledare?', ['Så att gruppen vet vad den ska göra varje dag', 'Så att platschefen inte behöver träffa kunden', 'Så att kranen kan köras', 'Så att grunden blir klar snabbare'],
     'Varje grupp av arbetare har dessutom en arbetsledare, som varje morgon berättar vad gruppen ska göra och ser till att arbetet blir rätt gjort.', '{作業|さぎょう}リーダーは{毎朝|まいあさ}、グループが{何|なに}をするかを{伝|つた}え、{作業|さぎょう}が{正|ただ}しく{行|おこな}われるようにします。')])
conv = ('Ni pratar om yrken på ett bygge och om att arbeta med händerna.',
 ['Vilket yrke på ett bygge skulle du vilja prova?', 'Har du anlitat en hantverkare? Hur gick det?',
  'Är det vanligt att börja som lärling i Japan?', 'Vad tror du är svårast med att vara platschef?'])
fd(64, 'byggarbetets-yrken', 'Byggarbetets yrken', '{建設|けんせつ}{現場|げんば}の{職業|しょくぎょう}',
   'Lär dig berätta vilka yrken som finns på ett bygge, i vilken ordning de arbetar, vem som leder arbetet och hur klimatet påverkar hur man bygger.',
   '{建設|けんせつ}{現場|げんば}にどんな{職業|しょくぎょう}があり、どの{順番|じゅんばん}で{働|はたら}くか、{誰|だれ}が{作業|さぎょう}を{指揮|しき}するか、そして{気候|きこう}への{配慮|はいりょ}が{建|た}て{方|かた}にどう{影響|えいきょう}するかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['byggteknik', 'yrken'])

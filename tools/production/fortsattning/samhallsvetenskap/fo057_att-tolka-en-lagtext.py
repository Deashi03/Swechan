import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.rättsverkan.1', explanation={
    'sv': 'Rättsverkan är vad något betyder juridiskt. När man gifter sig får det rättsverkan, till exempel för vem som får pengarna och sakerna när den andra dör. Ett avtal om något som är förbjudet har däremot ingen rättsverkan, eftersom det inte gäller.',
    'ja': '「rättsverkan（{法的効果|ほうてきこうか}）」は、あることが{法律|ほうりつ}{上|じょう}どんな{意味|いみ}をもつかということです。{結婚|けっこん}すると、たとえば{相手|あいて}が{亡|な}くなったときにだれがお{金|かね}や{物|もの}を{受|う}け{取|と}るかについて{法的効果|ほうてきこうか}が{生|しょう}じます。{一方|いっぽう}、{禁止|きんし}されていることについての{契約|けいやく}は{有効|ゆうこう}ではないので、{法的効果|ほうてきこうか}はありません。'})
fix('s.presumtion.1', examples=[
    {'sv': 'Det finns en presumtion om att den som anklagas för ett brott inte har gjort det.', 'ja': '{訴|うった}えられた{人|ひと}は{罪|つみ}を{犯|おか}していないと{推定|すいてい}されます。'},
    {'sv': 'Presumtionen gäller tills motsatsen har bevisats.', 'ja': 'その{推定|すいてい}は、{反対|はんたい}のことが{証明|しょうめい}されるまで{有効|ゆうこう}です。'}],
    explanation={
    'sv': 'En presumtion är en utgångspunkt i juridiken. Man börjar med att räkna med att något är på ett visst sätt, och den som påstår något annat måste visa det. Den mest kända är att den som anklagas för ett brott räknas som om hon inte har gjort det, tills en domstol har kommit fram till något annat.',
    'ja': '「presumtion（{推定|すいてい}）」は、{法律|ほうりつ}{上|じょう}の{出発点|しゅっぱつてん}です。まず、ある{状態|じょうたい}だと{考|かんが}えることから{始|はじ}め、{違|ちが}うと{主張|しゅちょう}する{人|ひと}がそれを{示|しめ}さなければなりません。もっとも{有名|ゆうめい}なのは、{裁判所|さいばんしょ}が{判断|はんだん}するまで、{犯罪|はんざい}で{訴|うった}えられた{人|ひと}はそれをしていないものとして{扱|あつか}われる、という{原則|げんそく}です。'})
reading = ('Hur man läser en lag', [
 'En lag består av paragrafer. Varje paragraf har ett nummer och skrivs med §, till exempel 4 §. När en jurist vill visa var en regel står, talar hon om vilket lagrum det gäller. När en myndighet fattar ett beslut ska den ofta skriva vilket lagrum beslutet bygger på.',
 'När man tolkar en lag börjar man med ordalydelsen, alltså exakt vilka ord som står i texten. Om orden är tydliga är det oftast de som gäller. Men ibland är ordalydelsen oklar. Då måste man fundera på vad lagen vill uppnå.',
 'Det är också viktigt att veta vilken sorts regel det är. En tvingande regel gäller även om parterna har kommit överens om något annat i ett avtal. Många lagar som skyddar konsumenter är tvingande. En dispositiv regel gäller bara om avtalet inte säger något annat. Parterna kan alltså själva välja bort den.',
 'Ett avtal har rättsverkan, det vill säga att det leder till rättigheter och skyldigheter enligt lagen. Lagen skyddar ofta den som har handlat i god tro, alltså utan att veta att något var fel. Om du köper en cykel i god tro och senare får veta att någon hade tagit den från en annan person, kan du inte straffas, men du kan ändå behöva lämna tillbaka cykeln.',
 'Tiden spelar också roll. Många skulder preskriberas efter tio år, om den som har lånat ut pengarna inte har krävt tillbaka dem. Det finns också presumtioner. Den mest kända är att den som anklagas för ett brott räknas som om hon inte har gjort det, tills en domstol har kommit fram till något annat. Allt detta finns för att domstolarna ska kunna döma enligt lag och rätt.'],
 [ch('q1', 'detail', 'Var börjar man när man tolkar en lag?', ['Med ordalydelsen', 'Med lagar i andra länder', 'Med det man själv tycker', 'Med det sista stycket'],
     'När man tolkar en lag börjar man med ordalydelsen, alltså exakt vilka ord som står i texten.', '{法律|ほうりつ}を{解釈|かいしゃく}するときは、まず{文言|もんごん}、つまり{書|か}かれているそのままの{言葉|ことば}から{始|はじ}めます。'),
  tf('q2', 'detail', 'En dispositiv regel gäller även om avtalet säger något annat.', False,
     'En dispositiv regel gäller bara om avtalet inte säger något annat.', '{任意規定|にんいきてい}は、{契約|けいやく}に{別|べつ}のことが{書|か}かれていない{場合|ばあい}だけ{適用|てきよう}されます。'),
  ch('q3', 'usage', 'Vilket ord passar? Läs … 5 i lagen.', ['paragraf', 'ordalydelse', 'presumtion', 'rättsverkan'],
     'Varje paragraf har ett nummer och skrivs med §, till exempel 4 §.', '{番号|ばんごう}のついた{法律|ほうりつ}の{部分|ぶぶん}は「paragraf（{条|じょう}）」です。'),
  tf('q4', 'inference', 'Ett avtal kan inte ta bort en regel som skyddar konsumenter.', True,
     'Många lagar som skyddar konsumenter är tvingande.', '{消費者|しょうひしゃ}を{守|まも}る{法律|ほうりつ}の{多|おお}くは{強行規定|きょうこうきてい}なので、{契約|けいやく}でなくすことはできません。'),
  ch('q5', 'inference', 'Vad händer med den som i god tro köper en cykel som någon har tagit från en annan person?', ['Hon straffas inte, men kan behöva lämna tillbaka cykeln', 'Hon straffas lika hårt som den som tog cykeln', 'Hon får alltid behålla cykeln', 'Hon får pengar av polisen'],
     'Om du köper en cykel i god tro och senare får veta att någon hade tagit den från en annan person, kan du inte straffas, men du kan ändå behöva lämna tillbaka cykeln.', '{盗品|とうひん}だと{知|し}らずに{買|か}った{人|ひと}は{罰|ばっ}せられませんが、{自転車|じてんしゃ}を{返|かえ}さなければならないことがあります。')])
conv = ('Ni läser en kort lagtext tillsammans och försöker förstå den.',
 ['Har du läst en lagtext någon gång? Var den lätt eller svår att förstå?', 'Varför tror du att lagar som skyddar konsumenter är tvingande?',
  'Är det rättvist att skulder och brott kan preskriberas? Varför eller varför inte?', 'Hur skriver man en paragraf i en japansk lag?'])
fo(57, 'att-tolka-en-lagtext', 'Att tolka en lagtext', '{法律|ほうりつ}の{条文|じょうぶん}を{解釈|かいしゃく}する',
   'Lär dig läsa och tolka en lagtext: hitta rätt ställe, förstå vilken sorts regel det är och vad den leder till.',
   '{法律|ほうりつ}の{条文|じょうぶん}を{読|よ}んで{解釈|かいしゃく}し、{正|ただ}しい{箇所|かしょ}を{見|み}つけ、どんな{種類|しゅるい}の{規定|きてい}で、どんな{結果|けっか}をもたらすかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['juridik'])

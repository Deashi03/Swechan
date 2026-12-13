import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.följa-med.2', examples=[{'sv': 'En liten bok följer med telefonen.', 'ja': '{電話|でんわ}には{小|ちい}さな{説明書|せつめいしょ}が{付|つ}いてきます。'}])
reading = ('En kväll som inte blev som vi trodde', [
 'I fredags hade Lisa fest hemma. Kenji ringde sin vän Jonas. – Vill du följa med till Lisa i kväll? – Ja, jag kommer med, sa Jonas. Men jag kan inte stanna så länge.',
 'Festen var trevlig. Vid tio sa Anna: – Vi drar iväg till en bar i stan. Häng med! Kenji ville gärna, men Jonas var trött. – Jag går hem nu, sa han. Han tog sin jacka och gick iväg.',
 'Kenji, Anna och Per gav sig av mot stan. Men efter en stund började det regna mycket. Ingen av dem hade paraply, så de vände hem igen.',
 'Anna bodde på andra sidan parken, och det var mörkt. Kenji följde hem henne. – Var är Per? frågade hon plötsligt. Ingen hade sett honom gå. – Han smet nog när vi stod under trädet, sa Kenji och skrattade.',
 'På lördagen skickade Per ett meddelande: ”Förlåt att jag bara försvann! Jag var blöt och ville sova.”'],
 [ch('q1', 'detail', 'Varför stannade Jonas inte länge på festen?', ['Han var trött.', 'Han var sjuk.', 'Han tyckte inte om Lisa.', 'Han skulle till en bar.'],
     'Kenji ville gärna, men Jonas var trött.', 'ジョナスは{疲|つか}れていたので、{早|はや}く{帰|かえ}りました。'),
  tf('q2', 'detail', 'Kenji, Anna och Per kom fram till baren i stan.', False,
     'Ingen av dem hade paraply, så de vände hem igen.', '{雨|あめ}が{降|ふ}ってきて{傘|かさ}がなかったので、{途中|とちゅう}で{引|ひ}き{返|かえ}しました。'),
  ch('q3', 'usage', 'Anna säger ”Häng med!”. Vad vill hon?', ['Att de andra ska följa med henne.', 'Att de andra ska gå hem.', 'Att de andra ska vänta på henne.', 'Att de andra ska ta av sig jackan.'],
     'Vi drar iväg till en bar i stan. Häng med!', '「Häng med!」は「いっしょに{来|き}て！」というくだけた{言|い}い{方|かた}です。'),
  tf('q4', 'inference', 'Per sa hej då till de andra innan han gick.', False,
     'Ingen hade sett honom gå.', 'ペールが{帰|かえ}るところは{誰|だれ}も{見|み}ていません。こっそり{抜|ぬ}け{出|だ}したのです。'),
  ch('q5', 'inference', 'Varför följde Kenji hem Anna?', ['Det var mörkt, och hon skulle gå genom parken.', 'Han bodde hos henne.', 'Hon hade glömt sin nyckel.', 'Han ville låna ett paraply.'],
     'Anna bodde på andra sidan parken, och det var mörkt.', 'アンナは{公園|こうえん}の{向|む}こうに{住|す}んでいて、{外|そと}は{暗|くら}かったので、ケンジが{家|いえ}まで{送|おく}りました。')])
conv = ('Ni pratar om fester och kvällar ute: när ni går hem, hur ni tar er hem och vad ni säger när ni går.',
 ['Brukar du gå hem tidigt eller sent från en fest?', 'Har du någon gång smitit från en fest? Varför?',
  'Följer du hem en vän när det är mörkt ute?', 'Vad säger man i Japan när man går från en fest före de andra?'])
vd(125, 'folja-med-och-ga-hem', 'Följa med och gå hem', '{一緒|いっしょ}に{行|い}く・{家|いえ}に{帰|かえ}る',
   'Lär dig fråga om någon vill följa med, säga att du går hem och berätta hur och när folk lämnar en fest.',
   '{誰|だれ}かを{誘|さそ}ったり、{帰|かえ}ると{伝|つた}えたり、パーティーから{人|ひと}がいつどのように{帰|かえ}ったかを{説明|せつめい}したりできるようになります。',
   'B1', reading, conv, tags=['vardag', 'rörelse', 'fest'])

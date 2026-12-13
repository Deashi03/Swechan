import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.iakttagelse.1', examples=[{'sv': 'Hon berättade för polisen om sina iakttagelser från balkongen.', 'ja': '{彼女|かのじょ}はバルコニーから{見|み}たことを{警察|けいさつ}に{話|はな}しました。'},
    {'sv': 'Läraren gjorde en intressant iakttagelse: barnen var lugnare efter rasten.', 'ja': '{先生|せんせい}は{興味深|きょうみぶか}いことに{気|き}づきました。{子|こ}どもたちは{休|やす}み{時間|じかん}のあと、より{落|お}ち{着|つ}いていたのです。'}],
    explanation={'sv': 'En iakttagelse är det man har sett när man har tittat noga på något. Polisen vill höra vad människor själva har sett, inte vad de har hört från andra eller läst på nätet.',
    'ja': '「iakttagelse」は、{何|なに}かを{注意|ちゅうい}して{見|み}て{気|き}づいたことです。{警察|けいさつ}は、ほかの{人|ひと}から{聞|き}いたことやネットで{読|よ}んだことではなく、{人々|ひとびと}が{自分|じぶん}で{見|み}たことを{聞|き}きたいのです。'})

reading = ('Sinnena eller förnuftet?', [
 'Kunskapsteori är den del av filosofin som frågar vad kunskap är och hur vi kan veta något. Är det skillnad på en gissning och ett vetande? Om jag förmodar att det regnar i Kiruna i dag, så tror jag det, men jag vet det inte. Ingen här kan med säkerhet säga hur det är där.',
 'Hur får vi då kunskap om världen? Yuki tänker på hur ett litet barn lär sig. Barnet tar i allt, smakar och lyssnar. Det får sinnesintryck med alla sina sinnen och lär sig av erfarenhet. Den engelske filosofen John Locke menade att allt vi vet kommer från erfarenhet och iakttagelser. När vi föds har vi enligt honom inga idéer alls.',
 'Andra filosofer tänkte annorlunda. Redan Platon menade att sinnena ofta lurar oss. Han trodde att förnuftet ger mer säker kunskap. Att två plus två är fyra vet vi inte genom att titta, utan genom logik. Där kan vi få full visshet.',
 'Kant försökte förena de två sidorna. Han menade att all kunskap börjar med erfarenhet, men att förnuftet ordnar det vi upplever. Utan sinnena har förnuftet inget att arbeta med. Utan förnuftet är sinnesintrycken bara en massa intryck utan ordning.',
 'Filosofen Descartes från Frankrike ville bara bygga på det som han kunde veta helt säkert. Han tänkte sig att en stark makt lurade alla hans sinnen hela tiden. Även då var han inte helt maktlös: han kunde fortfarande tänka. Därför skrev han: ”Jag tänker, alltså är jag.”',
 ], [
 tf('q1', 'usage', 'Den som förmodar något vet det helt säkert.', False,
    'Om jag förmodar att det regnar i Kiruna i dag, så tror jag det, men jag vet det inte.',
    '「förmoda」は「たぶん〜だと{思|おも}う」という{意味|いみ}で、{確|たし}かに{知|し}っているわけではありません。'),
 ch('q2', 'detail', 'Var kommer all kunskap ifrån enligt Locke?', ['Från erfarenhet och iakttagelser', 'Från förnuftet', 'Från idéer vi föds med', 'Från matematiken'],
    'Den engelske filosofen John Locke menade att allt vi vet kommer från erfarenhet och iakttagelser.',
    'ロックは、すべての{知識|ちしき}は{経験|けいけん}と{観察|かんさつ}から{来|く}ると{考|かんが}えました。'),
 ch('q3', 'detail', 'Hur vet vi att två plus två är fyra, enligt texten?', ['Genom logik', 'Genom att titta', 'Genom att gissa', 'Genom att lyssna'],
    'Att två plus två är fyra vet vi inte genom att titta, utan genom logik.',
    '{見|み}ることではなく、{論理|ろんり}によってわかります。'),
 tf('q4', 'inference', 'Kant menade att både erfarenhet och förnuft behövs för kunskap.', True,
    'Han menade att all kunskap börjar med erfarenhet, men att förnuftet ordnar det vi upplever.',
    'カントは{経験|けいけん}と{理性|りせい}の{両方|りょうほう}が{必要|ひつよう}だと{考|かんが}えました。'),
 ch('q5', 'inference', 'Varför var Descartes inte helt maktlös?', ['Han kunde fortfarande tänka', 'Han kunde lita på sina sinnen', 'Han hade en stark makt', 'Han kunde matematik'],
    'Även då var han inte helt maktlös: han kunde fortfarande tänka.',
    'すべての{感覚|かんかく}がだまされていても、{考|かんが}えることはまだできたからです。'),
 ])
conv = ('Ni diskuterar om vi får kunskap genom erfarenhet eller genom förnuft.', ['Vad vet du med säkerhet, och vad är bara en gissning?', 'Kan man lita på sina sinnen?', 'Tror du att människan föds med några idéer?', 'Har du någon gång känt dig maktlös inför något du inte kunde veta?'])
fo(53, 'erfarenhet-och-fornuft', 'Erfarenhet och förnuft', '{経験|けいけん}と{理性|りせい}',
   'Lär dig skilja mellan att tro och att veta, och förklara hur filosofer som Locke, Platon, Kant och Descartes har svarat på frågan om kunskap kommer från sinnena eller från förnuftet.',
   '{信|しん}じることと{知|し}ることを{区別|くべつ}し、{知識|ちしき}は{感覚|かんかく}から{来|く}るのか{理性|りせい}から{来|く}るのかという{問|と}いに、ロック、プラトン、カント、デカルトなどの{哲学者|てつがくしゃ}がどう{答|こた}えてきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['filosofi', 'kunskapsteori'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.poet.1', explanation={'sv': 'En poet skriver dikter, och en författare skriver oftast prosa, till exempel romaner. Man kan också säga att någon har ett poetiskt sätt att tala.',
    'ja': '「poet」は{詩|し}を{書|か}く{人|ひと}で、「författare」はたいてい{小説|しょうせつ}などの{散文|さんぶん}を{書|か}く{人|ひと}です。{話|はな}し{方|かた}が{詩的|してき}な{人|ひと}について「poetisk」と{言|い}うこともあります。'})
fix('s.haiku.1', defSv='En kort dikt från Japan med tre rader, där raderna har fem, sju och fem korta ljud.',
    defJa='{日本|にほん}の{短|みじか}い{詩|し}。3{行|ぎょう}からなり、それぞれの{行|ぎょう}は5・7・5の{音|おん}でできている。',
    explanation={'sv': 'På japanska räknar man korta ljud. På svenska räknar man i stället delar av ord, så att ordet sommar har två delar, och därför blir en svensk haiku ofta lite längre. Haikun handlar ofta om naturen och om en kort stund. Många svenska skolbarn får skriva en haiku på svensklektionerna.',
    'ja': '{日本語|にほんご}では{音|おん}（モーラ）を{数|かぞ}えますが、スウェーデン{語|ご}では{音節|おんせつ}を{数|かぞ}えます。たとえば「sommar」は2{音節|おんせつ}です。そのため、スウェーデン{語|ご}の{俳句|はいく}は{少|すこ}し{長|なが}くなりがちです。{俳句|はいく}は{自然|しぜん}や{短|みじか}い{一瞬|いっしゅん}をよく{詠|よ}みます。スウェーデンの{多|おお}くの{子|こ}どもが、{国語|こくご}の{授業|じゅぎょう}で{俳句|はいく}を{作|つく}ります。'})

reading = ('En kväll med poesi', [
 'Det är poesikväll på biblioteket, och Kenji har tagit med sig sin svensklärare Anna. En ung poet ska läsa ur sin första diktsamling. Rummet är fullt, och alla sitter tysta när hon börjar läsa.',
 'Poeten läser upp en dikt om sin mormor. Den har tre strofer, och varje strof har fyra verser. Raderna rimmar inte, men det finns en upprepning: ”Hon väntar, hon väntar” kommer tillbaka flera gånger. Kenji tycker att det låter nästan som musik.',
 'Efteråt pratar de om lyrik. – Gamla svenska dikter har nästan alltid rim, säger Anna. Hus rimmar på mus, och hjärta rimmar på smärta. Modern poesi är friare, och många poeter använder ordlekar i stället. En klassiker som nästan alla svenskar känner till är Karin Boyes dikt ”Ja visst gör det ont”.',
 'Kenji berättar om haiku. – På japanska räknar vi korta ljud, inte delar av ord som på svenska, säger han. Anna berättar att Tomas Tranströmer, som fick Nobelpriset 2011, också skrev haikuer på svenska.',
 'Till sist sjunger en kvinna en dikt. Hon brukar tonsätta dikter av unga poeter. På vägen hem försöker Kenji skriva en egen haiku om den första snön. Det är svårt att räkna rätt på svenska, men han tänker läsa upp den nästa gång.',
 ], [
 ch('q1', 'detail', 'Vad läser den unga poeten ur?', ['Sin första diktsamling', 'En roman', 'En gammal tidning', 'En lärobok'],
    'En ung poet ska läsa ur sin första diktsamling.',
    '{若|わか}い{詩人|しじん}は{自分|じぶん}の{最初|さいしょ}の{詩集|ししゅう}から{読|よ}みます。', correct=0),
 ch('q2', 'detail', 'Hur många strofer har dikten om mormor?', ['Tre', 'Två', 'Fyra', 'Fem'],
    'Den har tre strofer, och varje strof har fyra verser.',
    'その{詩|し}には3つの{詩節|しせつ}があります。', correct=1),
 ch('q3', 'usage', 'Vilka ord rimmar enligt Anna?', ['Hjärta och smärta', 'Hus och hjärta', 'Mus och mormor', 'Dikt och poet'],
    'Hus rimmar på mus, och hjärta rimmar på smärta.',
    '「hjärta」と「smärta」が{韻|いん}を{踏|ふ}んでいます。', correct=2),
 tf('q4', 'detail', 'Raderna i dikten om mormor rimmar.', False,
    'Raderna rimmar inte, men det finns en upprepning: ”Hon väntar, hon väntar” kommer tillbaka flera gånger.',
    '{行|ぎょう}は{韻|いん}を{踏|ふ}んでいませんが、くり{返|かえ}しがあります。'),
 tf('q5', 'inference', 'Kenji vill själv vara med och läsa upp nästa gång.', True,
    'Det är svårt att räkna rätt på svenska, men han tänker läsa upp den nästa gång.',
    'ケンジは、{次|つぎ}の{会|かい}で{自分|じぶん}の{俳句|はいく}を{読|よ}み{上|あ}げるつもりです。'),
 ])
conv = ('Ni pratar om dikter och poesi.', ['Har du någon favoritdikt, på svenska eller på ditt eget språk?', 'Tycker du att en dikt måste rimma?', 'Har du skrivit en haiku eller en annan dikt någon gång?', 'Vilken sång känner du till som från början var en dikt?'])
fo(247, 'lyrik-och-poesi', 'Lyrik och poesi', '{叙情詩|じょじょうし}と{詩|し}',
   'Du lär dig tala om lyrik: hur en dikt är uppbyggd i rader och strofer, vad rim och upprepning gör med texten och hur japansk haiku fungerar på svenska, och du övar på att berätta vad du upplevde på en kväll med poesi.',
   '{詩|し}について{話|はな}せるようになります。{詩|し}が{行|ぎょう}と{詩節|しせつ}でどのように{組|く}み{立|た}てられているか、{韻|いん}やくり{返|かえ}しが{文章|ぶんしょう}にどんな{効果|こうか}をもたらすか、{日本|にほん}の{俳句|はいく}がスウェーデン{語|ご}でどのように{作|つく}られるかを{学|まな}び、{朗読会|ろうどくかい}で{感|かん}じたことを{伝|つた}える{練習|れんしゅう}をします。',
   'B2', reading, conv, tags=['litteratur', 'böcker', 'poesi'], factSources=[{'text': 'Tomas Tranströmer fick Nobelpriset i litteratur 2011.', 'source': 'Svenska Akademien; Nobelprize.org', 'checked': '2026-11-26', 'recheck': 'aldrig'}, {'text': 'Tranströmer skrev haikudikter, bland annat i diktsamlingen Den stora gåtan (2004).', 'source': 'Nationalencyklopedin, Tomas Tranströmer', 'checked': '2026-11-26', 'recheck': 'aldrig'}, {'text': 'Karin Boyes dikt Ja visst gör det ont finns i diktsamlingen För trädets skull från 1935.', 'source': 'Nationalencyklopedin, Karin Boye', 'checked': '2026-12-13', 'recheck': 'aldrig'}])

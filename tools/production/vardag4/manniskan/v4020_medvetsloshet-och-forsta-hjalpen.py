import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.medvetslöshet.1', explanation={'sv': 'Medvetslöshet kan komma av många saker, till exempel ett slag mot huvudet, lågt blodsocker eller hjärtstopp. En kort svimning är vanlig och ofta inte farlig, men om personen inte vaknar snabbt är det allvarligt. En stor fara är att tungan faller bakåt och stänger luftvägarna.',
    'ja': '「medvetslöshet」は、{頭|あたま}への{打撃|だげき}・{低血糖|ていけっとう}・{心停止|しんていし}など、さまざまな{原因|げんいん}で{起|お}こります。{短|みじか}い{失神|しっしん}はよくあり、たいてい{危険|きけん}ではありませんが、すぐに{目|め}を{覚|さ}まさなければ{深刻|しんこく}です。{大|おお}きな{危険|きけん}の1つは、{舌|した}が{後|うし}ろに{落|お}ちて{気道|きどう}をふさぐことです。'})
fix('s.fria-luftvägar.1', explanation={'sv': 'Fria luftvägar betyder att luften kan gå fritt genom munnen och halsen ner till lungorna. Hos en medvetslös person kan tungan falla bakåt och stänga vägen. Därför böjer man huvudet bakåt och lyfter hakan. Det är det första man ska se till vid första hjälpen, före allt annat.',
    'ja': '「fria luftvägar」は、{口|くち}と{喉|のど}を{通|とお}って{肺|はい}まで{空気|くうき}が{自由|じゆう}に{通|とお}れる{状態|じょうたい}です。{意識|いしき}のない{人|ひと}は、{舌|した}が{後|うし}ろに{落|お}ちて{通|とお}り{道|みち}をふさぐことがあります。そのため、{頭|あたま}を{後|うし}ろに{傾|かたむ}けてあごを{持|も}ち{上|あ}げます。{応急手当|おうきゅうてあて}では、ほかの{何|なに}よりも{先|さき}にこれを{確|たし}かめます。'})
reading = ('En man på perrongen', [
 'Omar väntar på tåget en kall morgon. Plötsligt ramlar en äldre man ner på perrongen bredvid honom. Han ligger helt stilla. Är det en svimning, eller är det något värre?',
 'Omar sätter sig på knä och ruskar mannen försiktigt i axlarna. – Hallå, hör du mig? Mannen svarar inte. Han är inte vid medvetande. Omar ber en kvinna att ringa 112 och berätta att en man har ramlat och inte svarar.',
 'Sedan gör Omar det han lärde sig på en kurs på jobbet. Han lägger handen på mannens panna, böjer huvudet bakåt och lyfter hakan. Så får mannen fria luftvägar. Nu måste han känna efter om mannen andas. Han lyssnar och tittar på bröstet. Jo, mannen andas normalt.',
 'Omar lägger mannen i stabilt sidoläge, så att han kan andas även om han kräks. Hela tiden pratar han lugnt med honom. Efter några minuter ser Omar att mannen vaknar till. – Var är jag? frågar han.',
 'Sedan kommer ambulansen. – Bra gjort, säger en av dem. Vid medvetslöshet är det viktigt att någon gör något direkt. Omar sätter sig på tåget. Hans händer skakar lite, men han är glad att han gick kursen.'],
 [ch('q1', 'detail', 'Vad gör Omar först?', ['Han ruskar mannen i axlarna.', 'Han lägger mannen i stabilt sidoläge.', 'Han går på tåget.', 'Han ger mannen vatten.'],
     'Omar sätter sig på knä och ruskar mannen försiktigt i axlarna.', 'まず{男性|だんせい}の{肩|かた}をそっとゆさぶります。'),
  tf('q2', 'detail', 'Mannen svarar när Omar pratar med honom första gången.', False,
     'Mannen svarar inte.', '{男性|だんせい}は{答|こた}えず、{意識|いしき}がありません。'),
  ch('q3', 'usage', 'Varför lyfter Omar hakan?', ['Så att mannen får fria luftvägar', 'Så att mannen vaknar till', 'Så att mannen kan se tåget', 'Så att mannens huvud blir varmt'],
     'Så får mannen fria luftvägar.', 'あごを{持|も}ち{上|あ}げると、{空気|くうき}の{通|とお}り{道|みち}が{確保|かくほ}されます。'),
  tf('q4', 'inference', 'Mannen har fått hjärtstopp.', False,
     'Jo, mannen andas normalt.', '{男性|だんせい}はふつうに{呼吸|こきゅう}しているので、{心停止|しんていし}ではありません。'),
  ch('q5', 'inference', 'Hur känner sig Omar efteråt?', ['Lite nervös men glad', 'Arg på mannen', 'Trött och ledsen', 'Rädd för tåget'],
     'Hans händer skakar lite, men han är glad att han gick kursen.', '{手|て}が{少|すこ}し{震|ふる}えていますが、{講習|こうしゅう}を{受|う}けてよかったと{思|おも}っています。')],
)
conv = ('Ni pratar om första hjälpen och om vad man gör om någon blir medvetslös.',
 ['Har du gått en kurs i första hjälpen? Vad lärde du dig?', 'Vad skulle du göra om någon ramlade bredvid dig?',
  'Varför är det svårt för många att hjälpa en främling?', 'Hur ringer man efter hjälp i Sverige och i Japan?'])
v4(20, 'medvetsloshet-och-forsta-hjalpen', 'Medvetslöshet och första hjälpen', '{意識不明|いしきふめい}と{応急手当|おうきゅうてあて}',
   'Lär dig vad man gör när någon har svimmat eller är medvetslös, och förstå orden som används vid första hjälpen.',
   '{人|ひと}が{気絶|きぜつ}したり{意識|いしき}を{失|うしな}ったりしたときにすることと、{応急手当|おうきゅうてあて}で{使|つか}う{言葉|ことば}が{分|わ}かるようになります。',
   'B2', reading, conv, tags=['vardag', 'hälsa', 'första hjälpen'],
   factSources=[('Är en person medvetslös men andas normalt lägger man personen i stabilt sidoläge och ringer 112.', '1177: Första hjälpen vid medvetslöshet', 'årligen')])

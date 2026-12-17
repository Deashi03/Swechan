import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('En bättre arbetsplats hemma', [
 'Aiko jobbar hemma två dagar i veckan. Hon har en liten bärbar dator, men skärmen är bara 13 tum. På jobbet har hon en stationär dator med en stor skärm. Nu vill hon ha en större skärm hemma också.',
 'I butiken jämför hon olika skärmar. En skärm på 27 tum har hög upplösning. Den har många fler pixlar än hennes gamla skärm, så text och bilder blir skarpa i stället för suddiga. Hon köper den.',
 'Aiko har haft ont i armen en tid. – Det är nog musarm, säger hennes läkare. Du behöver en mer ergonomisk arbetsplats och fler pauser. Därför köper Aiko också en ergonomisk mus och en bättre stol.',
 'Hon har en surfplatta också. På den ritar hon med en pekpenna, och hon har ett skärmskydd, så att skärmen inte går sönder. På kvällen använder hon mörkt läge, eftersom det är skönare för ögonen.',
 'Nu har Aiko en smartklocka på armen. Varje timme säger klockan att hon ska resa sig och röra på sig. – Det är lite irriterande, skrattar hon. Men armen mår mycket bättre.',
 ], [
  ch('q1', 'detail', 'Hur stor är skärmen på Aikos bärbara dator?', ['13 tum', '27 tum', '24 tum', '15 tum'],
     'Hon har en liten bärbar dator, men skärmen är bara 13 tum.', 'ノートパソコンの{画面|がめん}は13インチしかありません。'),
  ch('q2', 'inference', 'Varför blir text och bilder skarpa på den nya skärmen?', ['Den har fler pixlar.', 'Den är mörkare.', 'Den har ett skärmskydd.', 'Den är lättare.'],
     'Den har många fler pixlar än hennes gamla skärm, så text och bilder blir skarpa i stället för suddiga.', '{新|あたら}しい{画面|がめん}はピクセルがずっと{多|おお}いので、{文字|もじ}や{画像|がぞう}がくっきり{見|み}えます。'),
  ch('q3', 'usage', 'Vad betyder det att Aiko har musarm?', ['Hon har ont i armen av att använda musen mycket.', 'Hon har köpt en ny mus.', 'Hon har en klocka på armen.', 'Hon kan inte använda datorn.'],
     '– Det är nog musarm, säger hennes läkare.', '{医者|いしゃ}は、マウスをたくさん{使|つか}ったせいで{腕|うで}が{痛|いた}いのだろうと{言|い}います。'),
  tf('q4', 'detail', 'Aiko ritar med en pekpenna på surfplattan.', True,
     'På den ritar hon med en pekpenna, och hon har ett skärmskydd, så att skärmen inte går sönder.', 'アイコはタブレットにタッチペンで{絵|え}を{描|か}きます。'),
  tf('q5', 'inference', 'Smartklockan hjälper Aiko att ta pauser.', True,
     'Varje timme säger klockan att hon ska resa sig och röra på sig.', 'スマートウォッチが{毎時間|まいじかん}、{立|た}って{体|からだ}を{動|うご}かすように{知|し}らせてくれます。'),
 ])
conv = ('Ni pratar om datorer, skärmar och hur man sitter bra när man arbetar.',
 ['Använder du helst en bärbar eller en stationär dator? Varför?', 'Har du mörkt läge på mobilen eller datorn?',
  'Vad gör du för att inte få ont när du sitter länge vid datorn?', 'Har du en smartklocka? Vad använder du den till?'])
v2(194, 'skarmar-och-upplosning', 'Skärmar och upplösning', '{画面|がめん}と{解像度|かいぞうど}',
   'Lär dig jämföra skärmar och datorer, berätta vad du behöver och prata om hur du gör arbetsplatsen bra för kroppen.',
   '{画面|がめん}やパソコンを{比|くら}べて{必要|ひつよう}なものを{話|はな}し、{体|からだ}にやさしい{作業環境|さぎょうかんきょう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['datorer', 'teknik', 'hårdvara'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Regler och problem i ett naturreservat', [
 'Ett naturreservat är ett område där naturen skyddas enligt lag. I Sverige finns det flera tusen naturreservat. Många av dem har bildats för att skydda gammal skog. En urskog är en skog som människor nästan aldrig har förändrat. Riktig urskog finns det mycket lite kvar av, men det finns mer gammelskog, där träden är mycket gamla och där man inte har huggit på länge. Där lever många sällsynta svampar, insekter och fåglar.',
 'Allemansrätten gör att alla får röra sig fritt i naturen, också på mark som någon annan äger. Man får gå, plocka bär och svamp och tälta en natt, om man inte stör någon. Man får också elda, om det inte är torrt och om man är försiktig. Men allemansrätten betyder också ett ansvar: man ska inte skada naturen eller djuren.',
 'I ett naturreservat kan reglerna vara strängare. Det kan vara förbjudet att elda utanför särskilda platser, och man kanske bara får tälta där det finns ett vindskydd. Hundar ska ofta vara kopplade hela året. Reglerna står på skyltar vid ingångarna till reservatet.',
 'Naturreservaten hotas också av främmande arter. Minken kommer från Nordamerika och har rymt från farmer där man födde upp den för att få päls. Den äter fågelägg och små djur på öarna i skärgården. Signalkräftan bär på en sjukdom som dödar den inhemska flodkräftan.',
 'Mördarsnigeln är mest ett problem i trädgårdar, men den finns också i naturen nära städerna. Den kom till Sverige på 1970-talet, troligen med jord och växter. Att få bort främmande arter från ett reservat är ofta en viktig del av skötseln.'],
 [ch('q1', 'detail', 'Vad är skillnaden mellan urskog och gammelskog enligt texten?', ['Urskogen har människor nästan aldrig förändrat', 'Gammelskog har yngre träd', 'Urskog finns bara i naturreservat', 'Det finns mer urskog än gammelskog'],
     'En urskog är en skog som människor nästan aldrig har förändrat.', '{原生林|げんせいりん}は、{人|ひと}がほとんど{手|て}を{加|くわ}えたことのない{森|もり}です。'),
  tf('q2', 'usage', 'Enligt allemansrätten får man tälta en natt, om man inte stör någon.', True,
     'Man får gå, plocka bär och svamp och tälta en natt, om man inte stör någon.', '{誰|だれ}にも{迷惑|めいわく}をかけなければ、ひと{晩|ばん}テントを{張|は}って{泊|と}まることができます。'),
  ch('q3', 'detail', 'Var står reglerna för ett naturreservat?', ['På skyltar vid ingångarna', 'I allemansrätten', 'I vindskyddet', 'På kommunens hemsida'],
     'Reglerna står på skyltar vid ingångarna till reservatet.', '{規則|きそく}は{保護区|ほごく}の{入|い}り{口|ぐち}の{看板|かんばん}に{書|か}いてあります。'),
  ch('q4', 'inference', 'Varför är minken ett problem i skärgården?', ['Den äter fågelägg och små djur', 'Den bär på kräftpest', 'Den äter upp växter i trädgårdar', 'Den gör jorden rikare'],
     'Den äter fågelägg och små djur på öarna i skärgården.', 'ミンクは{群島|ぐんとう}の{島|しま}で{鳥|とり}の{卵|たまご}や{小|ちい}さな{動物|どうぶつ}を{食|た}べてしまいます。'),
  tf('q5', 'detail', 'Mördarsnigeln har alltid funnits i Sverige.', False,
     'Den kom till Sverige på 1970-talet, troligen med jord och växter.', 'スペインナメクジは1970{年代|ねんだい}に、おそらく{土|つち}や{植物|しょくぶつ}といっしょにスウェーデンに{来|き}ました。')])
conv = ('Ni pratar om att vara ute i naturen och om allemansrätten.',
 ['Har du tältat eller sovit i ett vindskydd? Hur var det?', 'Finns det något som liknar allemansrätten i Japan?',
  'Tycker du att hundar alltid ska vara kopplade i naturen?', 'Vilket naturreservat eller vilken nationalpark skulle du vilja besöka?'])
fd(485, 'naturreservat', 'Naturreservat', '{自然保護区|しぜんほごく}',
   'Lär dig förklara vad allemansrätten tillåter, vilka regler som gäller i ett naturreservat och vilka hot reservaten möter.',
   '{自然享受権|しぜんきょうじゅけん}で{何|なに}が{許|ゆる}されているか、{自然保護区|しぜんほごく}にはどんな{規則|きそく}があるか、{保護区|ほごく}がどんな{脅威|きょうい}にさらされているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['naturvård', 'friluftsliv'])

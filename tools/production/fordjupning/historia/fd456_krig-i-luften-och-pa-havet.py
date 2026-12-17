import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Flygplanen förändrar kriget', [
 'Efter första världskriget förstod alla stora länder att flygplanen skulle bli viktiga i nästa krig. Många länder fick därför ett eget flygvapen, en del av försvaret med flygplan för krig. Det svenska flygvapnet bildades 1926.',
 'Man byggde också stora bombplan som kunde flyga långt in i ett annat land och släppa bomber över fabriker, hamnar och städer. Under andra världskriget bombade båda sidor fiendens städer, och hundratusentals människor som inte var soldater dog. Bombplanen startade från en flygbas, ofta långt bakom fronten.',
 'För att kunna bomba utan stora förluster behövde man luftherravälde, alltså makten i luften. Sommaren 1940 försökte Tyskland få luftherravälde över Storbritannien, så att en armé skulle kunna gå i land där. Under flera månader pågick luftstrider över södra England. Tyskland lyckades inte, och planen att gå i land fick vänta. På marken försökte luftvärnet skjuta ner fiendens plan, och på natten letade starka lampor efter dem på himlen.',
 'Flygplanen ändrade också kriget till sjöss. Förr var slagskeppen de viktigaste fartygen i en flotta. De var mycket stora och tunga, med tjockt pansar och stora kanoner. Men i december 1941 anföll flygplan från Japan USA:s flotta i en hamn på Hawaii och sänkte flera slagskepp.',
 'Mot slutet av kriget sänktes också Japans största slagskepp av flygplan, långt innan det hade nått sitt mål. Efter kriget byggde nästan ingen fler slagskepp. Nu var det flygplanen som hade makten, både på land och till sjöss.'],
 [ch('q1', 'detail', 'När bildades det svenska flygvapnet?', ['1926', '1914', '1940', '1941'],
     'Det svenska flygvapnet bildades 1926.', 'スウェーデン{空軍|くうぐん}は1926{年|ねん}に{作|つく}られました。'),
  ch('q2', 'usage', 'Vad betyder luftherravälde?', ['Makten i luften', 'Ett stort bombplan', 'En flygbas långt bakom fronten', 'Ett vapen mot fartyg'],
     'För att kunna bomba utan stora förluster behövde man luftherravälde, alltså makten i luften.', '{大|おお}きな{損害|そんがい}なしに{爆撃|ばくげき}するには、{制空権|せいくうけん}、つまり{空|そら}での{支配|しはい}が{必要|ひつよう}でした。'),
  tf('q3', 'inference', 'Tyskland fick luftherravälde över Storbritannien 1940.', False,
     'Tyskland lyckades inte, och planen att gå i land fick vänta.', 'ドイツは{成功|せいこう}せず、{上陸|じょうりく}の{計画|けいかく}は{延期|えんき}されました。'),
  ch('q4', 'detail', 'Vad gjorde luftvärnet?', ['Det sköt mot fiendens flygplan från marken', 'Det släppte bomber över städer', 'Det byggde nya flygbaser', 'Det sänkte slagskepp'],
     'På marken försökte luftvärnet skjuta ner fiendens plan, och på natten letade starka lampor efter dem på himlen.', '{地上|ちじょう}では{対空|たいくう}{部隊|ぶたい}が{敵|てき}の{飛行機|ひこうき}を{撃|う}ち{落|お}とそうとし、{夜|よる}には{強|つよ}いライトが{空|そら}を{探|さが}しました。'),
  tf('q5', 'inference', 'Efter andra världskriget var slagskeppen inte längre de viktigaste fartygen.', True,
     'Efter kriget byggde nästan ingen fler slagskepp.', '{戦後|せんご}、{戦艦|せんかん}を{新|あたら}しく{造|つく}る{国|くに}はほとんどありませんでした。')])
conv = ('Ni pratar om kriget i luften och på havet.',
 ['Varför tror du att flygplanen blev så viktiga i andra världskriget?', 'Vad vet du om vad som hände i Japans städer under kriget?',
  'Är det rätt att bomba städer i krig? Varför eller varför inte?', 'Hur ser ett lands flygvapen ut i dag, tror du?'])
fd(456, 'krig-i-luften-och-pa-havet', 'Krig i luften och på havet', '{空|そら}と{海|うみ}の{戦争|せんそう}',
   'Lär dig förklara hur flygplanen förändrade kriget under andra världskriget, både över städerna och till sjöss. Du kan också beskriva varför makten i luften blev så viktig.',
   '{第二次世界大戦|だいにじせかいたいせん}で、{飛行機|ひこうき}が{都市|とし}の{上空|じょうくう}でも{海|うみ}の{上|うえ}でも{戦争|せんそう}をどう{変|か}えたかを{説明|せつめい}できるようになります。また、{空|そら}の{支配|しはい}がなぜそれほど{大切|たいせつ}になったかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', 'andra världskriget'])

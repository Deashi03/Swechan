import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.fönsterbåge.1', explanation={
 'sv': 'En fönsterbåge är den del av fönstret som håller glaset och som sitter i fönstrets fasta ram. I gamla hus är fönsterbågarna ofta av trä av mycket hög kvalitet, som kan hålla i hundratals år om man målar och lagar dem. Därför säger experter på gamla hus ofta att man ska renovera gamla fönsterbågar i stället för att byta dem.',
 'ja': '「fönsterbåge」は、{窓|まど}のガラスを{支|ささ}え、{窓|まど}の{固定|こてい}された{枠|わく}（karm）にはまっている{部分|ぶぶん}です。{古|ふる}い{家|いえ}の{窓枠|まどわく}はとても{質|しつ}のよい{木|き}でできていることが{多|おお}く、{塗|ぬ}ったり{直|なお}したりすれば{何百年|なんびゃくねん}ももちます。そのため、{古|ふる}い{建物|たてもの}の{専門家|せんもんか}は、{古|ふる}い{窓枠|まどわく}を{取|と}り{替|か}えずに{修理|しゅうり}するようによく{勧|すす}めます。'})
fix('s.fönsterbleck.1', explanation={
 'sv': 'Fönsterblecket sitter utanför fönstret, medan fönsterbrädan sitter på insidan, där man kan ställa blommor. Det skyddar väggen under fönstret mot vatten. Om fönsterblecket lutar åt fel håll kan vattnet rinna in i väggen och skada den.',
 'ja': '{水切|みずき}りは{窓|まど}の{外側|そとがわ}にあり、{花|はな}などを{置|お}ける{窓台|まどだい}（fönsterbräda）は{内側|うちがわ}にあります。{水切|みずき}りは{窓|まど}の{下|した}の{壁|かべ}を{水|みず}から{守|まも}ります。{水切|みずき}りが{逆|ぎゃく}に{傾|かたむ}いていると、{水|みず}が{壁|かべ}の{中|なか}に{入|はい}り、{壁|かべ}を{傷|いた}めることがあります。'})
reading = ('Fönstret och ytterdörren', [
 'Ett fönster består av flera delar. Den fasta ramen som sitter i väggen kallas karm. I karmen sitter fönsterbågen, den ram som håller glaset och som man kan öppna. Varje skiva av glas kallas en ruta. I gamla hus är fönsterbågarna ofta av trä av mycket hög kvalitet, och om man målar och lagar dem kan de hålla i hundratals år.',
 'Glas leder värme ganska bra, men luften mellan två rutor isolerar. Därför har nya hus i Sverige ofta treglasfönster, med tre rutor och luft eller gas emellan. Gamla fönster med en enda ruta släpper ut mycket mer värme. Ett treglasfönster gör också att det blir tystare inne.',
 'Under fönstret på utsidan sitter ett fönsterbleck, en smal bit plåt som lutar utåt. Det får regnvattnet att rinna bort från väggen. Runt fönster och dörrar sätter man också en tätningslist av gummi, så att det inte drar in kall luft. Med åren blir tätningslisten hård, och då bör man byta den.',
 'Ytterdörren ska både hålla värmen inne och skydda mot inbrott. En säkerhetsdörr är en stark dörr med extra lås, som gör det svårt att bryta sig in. Många ytterdörrar har ett titthål, så att man kan se vem som står utanför innan man öppnar. Under dörren finns en tröskel som stoppar kall luft. I nya bostäder görs trösklarna ofta låga, så att man kan komma fram med rullstol eller barnvagn.',
 'Många som bor i lägenhet vill glasa in sin balkong. Då sätter man upp glas runt balkongen, så att den skyddas mot vind och regn. Man kan sitta ute en större del av året, och glaset kan ofta skjutas åt sidan på sommaren. I ett flerbostadshus behöver man oftast tillstånd från föreningen och ibland bygglov från kommunen.'],
 [ch('q1', 'detail', 'Vad kallas den del av fönstret som håller glaset och som man kan öppna?', ['Fönsterbågen', 'Karmen', 'Fönsterblecket', 'Tröskeln'],
     'I karmen sitter fönsterbågen, den ram som håller glaset och som man kan öppna.', 'ガラスを{支|ささ}え、{開|あ}けることができる{枠|わく}は「fönsterbåge」です。'),
  tf('q2', 'detail', 'Ett treglasfönster gör att det blir tystare inne.', True,
     'Ett treglasfönster gör också att det blir tystare inne.', '{三重|さんじゅう}ガラスの{窓|まど}にすると、{家|いえ}の{中|なか}が{静|しず}かにもなります。'),
  ch('q3', 'usage', 'Vilket uttryck passar? Vi vill … balkongen, så att vi kan sitta ute även i april.', ['glasa in', 'lägga om', 'måla om', 'tilläggsisolera'],
     'Många som bor i lägenhet vill glasa in sin balkong.', '「glasa in」は、バルコニーなどのまわりにガラスを{取|と}り{付|つ}けて{囲|かこ}うことです。'),
  tf('q4', 'inference', 'Ett fönsterbleck som lutar in mot väggen fungerar bra.', False,
     'Under fönstret på utsidan sitter ett fönsterbleck, en smal bit plåt som lutar utåt.', '{水切|みずき}りは{雨水|あまみず}を{壁|かべ}から{遠|とお}ざけるために{外|そと}に{向|む}かって{傾|かたむ}いています。{内側|うちがわ}に{傾|かたむ}いていると{水|みず}が{壁|かべ}に{流|なが}れてしまいます。'),
  ch('q5', 'inference', 'Varför görs trösklarna låga i nya bostäder?', ['Så att man kan komma fram med rullstol', 'Så att det drar mer', 'Så att dörren blir starkare', 'Så att man ser bättre genom titthålet'],
     'I nya bostäder görs trösklarna ofta låga, så att man kan komma fram med rullstol eller barnvagn.', '{車|くるま}いすやベビーカーで{通|とお}れるように、{新|あたら}しい{住宅|じゅうたく}では{敷居|しきい}を{低|ひく}くします。')])
conv = ('Ni pratar om fönster, dörrar och balkonger där ni bor.',
 ['Hur många rutor har fönstren där du bor?', 'Har din ytterdörr ett titthål? Använder du det?',
  'Skulle du vilja glasa in en balkong? Varför?', 'Vad är viktigast för dig hos en ytterdörr: att den är säker, varm eller vacker?'])
fd(33, 'fonster-och-ytterdorrar', 'Fönster och ytterdörrar', '{窓|まど}と{玄関|げんかん}ドア',
   'Lär dig beskriva vad delarna i ett fönster heter, hur fönster och dörrar håller värmen och vatten ute och vad som gör en ytterdörr säker.',
   '{窓|まど}の{各部分|かくぶぶん}の{名前|なまえ}、{窓|まど}やドアがどのように{熱|ねつ}を{逃|に}がさず{水|みず}を{防|ふせ}ぐか、そして{玄関|げんかん}ドアを{安全|あんぜん}にするものを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['byggteknik', 'fönster'])

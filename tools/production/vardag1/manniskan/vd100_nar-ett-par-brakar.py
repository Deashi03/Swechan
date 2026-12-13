import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.försvara-sig.1', defSv='Förklara att man inte har gjort fel när någon anklagar en.',
    defJa='{責|せ}められたときに、{自分|じぶん}は{悪|わる}くないと{説明|せつめい}する。')
reading = ('När det blir bråk', [
 'Johan och Sara har bott ihop i tre år. Oftast går det bra, men ibland tjafsar de om disken eller om vem som ska handla. Det är mest tjafs om småsaker.',
 'En kväll i höstas blev det värre. De kom för sent till en middag hos Saras mamma. Johan skyllde på Sara, och Sara anklagade honom för att aldrig planera något. Hennes röst var full av förebråelse.',
 'Johan försvarade sig i stället för att lyssna. Sedan sa han att hennes jobb var tråkigt. Det var respektlöst, och han visste det. Sara smällde igen dörren till sovrummet, och Johan fick sova på soffan.',
 'Sara kunde inte sova på länge. Hon var rädd att det var något större, kanske otrohet. Men nästa morgon pratade de lugnt med varandra. Johan sa förlåt. Han hade haft mycket stress på jobbet och sovit dåligt.',
 'Nu försöker de lyssna mer på varandra. – Jag blir ledsen när du inte hör av dig, säger Sara. – Och jag blir arg när jag känner mig dum, säger Johan. Det är inte alltid lätt, men det går bättre.'],
 [ch('q1', 'detail', 'Vad hände den kvällen i höstas?', ['De kom för sent till en middag', 'Johan glömde disken', 'Sara kom inte hem', 'De tappade bort nyckeln'],
     'De kom för sent till en middag hos Saras mamma.', 'サラのお{母|かあ}さんの{家|いえ}での{夕食|ゆうしょく}に{遅|おく}れました。'),
  tf('q2', 'detail', 'Johan lyssnade när Sara var arg.', False,
     'Johan försvarade sig i stället för att lyssna.', 'ヨハンは{話|はなし}を{聞|き}かずに、{自分|じぶん}は{悪|わる}くないと{言|い}い{返|かえ}しました。'),
  ch('q3', 'usage', 'Johan ”skyllde på” Sara. Vad betyder det?', ['Han sa att det var Saras fel', 'Han sa förlåt till Sara', 'Han hjälpte Sara', 'Han ringde till Sara'],
     'Johan skyllde på Sara, och Sara anklagade honom för att aldrig planera något.', '「skylla på」は「〜のせいにする」という{意味|いみ}です。ヨハンは{遅|おく}れたのをサラのせいにしました。'),
  ch('q4', 'inference', 'Varför var Johan så arg, enligt texten?', ['Han hade stress på jobbet', 'Det handlade om otrohet', 'Han tyckte inte om Saras mamma', 'Han ville sova på soffan'],
     'Han hade haft mycket stress på jobbet och sovit dåligt.', '{仕事|しごと}でストレスが{多|おお}く、よく{眠|ねむ}れていなかったからです。'),
  tf('q5', 'inference', 'Johan och Sara vill att det ska bli bättre mellan dem.', True,
     'Nu försöker de lyssna mer på varandra.', '{今|いま}、{二人|ふたり}はお{互|たが}いの{話|はなし}をもっと{聞|き}こうとしています。')])
conv = ('Ni pratar om bråk i ett förhållande och om hur man blir sams igen.',
 ['Vad bråkar par ofta om?', 'Vad gör du när du blir arg på någon du tycker om?', 'Är det bättre att säga ”jag blir ledsen när …” än ”du gör alltid …”? Varför?', 'Hur blir man sams efter ett bråk?'])
vd(100, 'nar-ett-par-brakar', 'När ett par bråkar', 'カップルがけんかするとき',
   'Lär dig berätta om ett bråk mellan två som bor ihop: vem som säger vad, hur det blir värre och hur man blir sams igen.',
   '{一緒|いっしょ}に{住|す}む{二人|ふたり}のけんかについて、{誰|だれ}が{何|なに}を{言|い}うか、どのようにひどくなるか、どうやって{仲直|なかなお}りするかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['relationer', 'konflikt'])

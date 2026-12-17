import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.tät.2', explanation={
    'sv': 'Man säger till exempel tät skog och tätt hår. I en tät skog står träden nära varandra, och det kommer in lite ljus. Motsatsen är en skog där träden står långt ifrån varandra.',
    'ja': '「tät skog（{密|みつ}な{森|もり}）」「tätt hår（{濃|こ}い{髪|かみ}）」のように{言|い}います。{密|みつ}な{森|もり}では{木|き}と{木|き}が{近|ちか}くに{立|た}っていて、{光|ひかり}があまり{入|はい}りません。{反対|はんたい}は、{木|き}と{木|き}のあいだが{離|はな}れている{森|もり}です。'})
reading = ('En dag vid havet', [
 'En varm dag i juli tar Saki och Lisa bussen till en strand utanför Göteborg. Först går de en bit på strandpromenaden. Bakom stranden finns en tät skog med höga träd, och där är det svalt.',
 'På en skylt vid stranden står badtemperaturen: 18 grader. – Det är kallt, säger Saki. Hon står länge i vattnet upp till knäna. – Kom nu, var inte en sådan badkruka! ropar Lisa. Hon hoppar i från bryggan och simmar ut.',
 'Lisa berättar om badvett. – Man ska inte bada ensam, och man ska aldrig hoppa i vatten som man inte känner till. Saki är simkunnig, men hon simmar ändå nära stranden.',
 'Efter badet sätter de upp ett parasoll och lägger sig i var sin solstol. Saki tar på sig solskydd, för solen är stark. – I Japan vill många inte bli bruna av solen, säger hon.',
 'På eftermiddagen blir det molnigt, och de går tillbaka längs strandpromenaden. – Nästa gång hoppar jag i, säger Saki. – Det tror jag när jag ser det, säger Lisa och skrattar.'],
 [ch('q1', 'detail', 'Hur varmt var vattnet?', ['18 grader', '25 grader', '12 grader', '30 grader'],
     'På en skylt vid stranden står badtemperaturen: 18 grader.', '{浜辺|はまべ}の{看板|かんばん}によると、{水温|すいおん}は18{度|ど}でした。'),
  ch('q2', 'usage', 'Varför kallar Lisa Saki för badkruka?', ['Saki vill inte gå i det kalla vattnet', 'Saki kan inte simma', 'Saki har glömt sitt solskydd', 'Saki vill gå hem'],
     'Hon står länge i vattnet upp till knäna.', 'サキは{冷|つめ}たい{水|みず}にひざまで{入|はい}ったまま、なかなか{泳|およ}ぎ{始|はじ}めませんでした。'),
  tf('q3', 'detail', 'Enligt Lisa ska man aldrig hoppa i vatten som man inte känner till.', True,
     '– Man ska inte bada ensam, och man ska aldrig hoppa i vatten som man inte känner till.', 'リサは、{一人|ひとり}で{泳|およ}がないこと、よく{知|し}らない{水|みず}に{飛|と}び{込|こ}まないことを{話|はな}しています。'),
  tf('q4', 'inference', 'Saki simmar nära stranden eftersom hon inte kan simma.', False,
     'Saki är simkunnig, men hon simmar ändå nära stranden.', 'サキは{泳|およ}げますが、それでも{岸|きし}の{近|ちか}くで{泳|およ}いでいます。'),
  ch('q5', 'inference', 'Varför tar Saki på sig solskydd?', ['Solen är stark', 'Vattnet är kallt', 'Det blir molnigt', 'Hon ska simma långt'],
     'Saki tar på sig solskydd, för solen är stark.', '{日差|ひざ}しが{強|つよ}いので、{日焼|ひや}け{止|ど}めを{塗|ぬ}りました。')])
conv = ('Ni pratar om stränder och om att bada.',
 ['Hur kallt får vattnet vara för att du ska bada?', 'Är du en badkruka, eller hoppar du i direkt?',
  'Vilket badvett lärde du dig som barn?', 'Vad tar du med dig till stranden?'])
vd(171, 'en-dag-pa-badstranden', 'En dag på badstranden', '{海水浴場|かいすいよくじょう}での{一日|いちにち}',
   'Lär dig att prata om en dag på stranden: hur varmt vattnet är, vad man tar med sig och hur man badar säkert.',
   '{浜辺|はまべ}での{一日|いちにち}について、{水|みず}がどのくらい{温|あたた}かいか、{何|なに}を{持|も}っていくか、どうすれば{安全|あんぜん}に{泳|およ}げるかを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sommar', 'bad'])

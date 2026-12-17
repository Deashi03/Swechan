import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.slå-in.2', defSv='Slå sönder något, till exempel ett fönster eller en dörr.',
    examples=[{'sv': 'Någon hade slagit in fönstret på bilen.', 'ja': '{誰|だれ}かが{車|くるま}の{窓|まど}ガラスをたたき{割|わ}っていました。'}])
fix('s.inbjudningskort.1', examples=[{'sv': 'Leo fick ett inbjudningskort till Idas kalas.', 'ja': 'レオはイーダのパーティーの{招待状|しょうたいじょう}をもらいました。'}])
reading = ('Ida fyller sex år', [
 'Ida fyller år på lördag. Då blir hon sex. Hon har länge önskat sig en cykel, och hon har ritat en önskelista med bilder. Pappa Kenji slår in presenterna på fredagskvällen, när Ida sover.',
 'Ida har gett inbjudningskort till alla i sin klass. Hennes födelsedagskalas blir ett riktigt barnkalas med tolv barn. Mamma Karin har bakat en stor födelsedagstårta med sex ljus.',
 'På morgonen kommer familjen in i Idas rum med sång och frukost på sängen. Alla sjunger ”Ja, må hon leva”, och sedan hurrar de fyra gånger. Lite senare ringer mormor för att gratulera.',
 'På eftermiddagen kommer barnen. Ida blåser ut ljusen, och alla äter tårta. Sedan leker de. Det roligaste är fiskdammen: barnen fiskar över en filt, och på andra sidan sitter Kenji och ger dem små presenter.',
 'När barnen går hem får alla en liten present. Ida är trött men glad. – Det här var den bästa dagen i mitt liv, säger födelsedagsbarnet.'],
 [ch('q1', 'detail', 'Vad har Ida önskat sig?', ['En cykel', 'En hund', 'Ett spel', 'En docka'],
     'Hon har länge önskat sig en cykel, och hon har ritat en önskelista med bilder.', '{長|なが}い{間|あいだ}、{自転車|じてんしゃ}を{欲|ほ}しがっています。'),
  tf('q2', 'detail', 'Ida bjöd bara sina bästa vänner till kalaset.', False,
     'Ida har gett inbjudningskort till alla i sin klass.', 'クラスの{全員|ぜんいん}に{招待状|しょうたいじょう}を{渡|わた}しました。'),
  ch('q3', 'inference', 'Varför slår Kenji in presenterna på kvällen?', ['Ida sover då och ser dem inte', 'Han jobbar hela dagen', 'Affären stänger sent', 'Karin vill inte hjälpa till'],
     'Pappa Kenji slår in presenterna på fredagskvällen, när Ida sover.', 'イーダが{寝|ね}ていて、プレゼントを{見|み}られないからです。'),
  ch('q4', 'usage', 'Varför ringer mormor?', ['För att säga grattis till Ida', 'För att bjuda Ida på kalas', 'För att hon har glömt något', 'För att fråga om tårtan'],
     'Lite senare ringer mormor för att gratulera.', '「gratulera」は「おめでとう」と{言|い}うことです。おばあちゃんはお{祝|いわ}いを{言|い}うために{電話|でんわ}します。'),
  tf('q5', 'inference', 'Ida tyckte om sin födelsedag.', True,
     '– Det här var den bästa dagen i mitt liv, säger födelsedagsbarnet.', '「{人生|じんせい}で{最高|さいこう}の{日|ひ}」と{言|い}っています。')])
conv = ('Ni pratar om hur man firar födelsedagar.',
 ['Hur firade du din födelsedag när du var barn?', 'Vad önskade du dig mest när du var liten?', 'Hur firar man födelsedagar i Japan? Finns det något som liknar fiskdamm?', 'Vad tycker du om att bjuda hela klassen till ett barnkalas?'])
vd(94, 'fira-en-fodelsedag', 'Fira en födelsedag', '{誕生日|たんじょうび}を{祝|いわ}う',
   'Lär dig berätta hur man firar en födelsedag i Sverige, från presenter och inbjudningar till sång och tårta.',
   'プレゼントや{招待|しょうたい}から、{歌|うた}やケーキまで、スウェーデンでの{誕生日|たんじょうび}の{祝|いわ}い{方|かた}を{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['familj', 'fest'])

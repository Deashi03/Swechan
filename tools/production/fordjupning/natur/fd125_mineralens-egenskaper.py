import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur känner man igen ett mineral?', [
 'Ett mineral har en bestämd kemisk sammansättning och egenskaper som man kan testa. Det viktigaste testet gäller hårdhet. Mohs hårdhetsskala har tio steg: talk är 1 och diamant är 10. Ett mineral kan repa alla mineral som är mjukare än det själv. Talk kan man repa med nageln, men kvarts kan man inte ens repa med en kniv.',
 'Hårdheten påverkar också hur man kan använda en sten. Täljsten innehåller mycket talk och är så mjuk att man kan skära i den med kniv. Den håller värmen länge, och därför bygger man kaminer av den. Kvartsit har däremot bildats av sandsten med mycket kvarts. Den är mycket hård, hårdare än granit.',
 'Ett annat test är glansen. Vissa mineral är blanka som metall, andra som glas. Glimmerskiffer glittrar i solen, eftersom den innehåller många små, platta korn av glimmer. Bergkristall är ren kvarts som är klar som glas. Förr trodde man att den var is som aldrig kunde smälta.',
 'Lägger man en genomskinlig bit kalkspat på en text, ser man varje bokstav två gånger. Kalkspat är ganska mjuk och har hårdheten 3.',
 'Ett tredje test är streckfärgen. Man drar mineralet mot en vit platta av porslin och tittar på strecket. En gul och blank sten som ger ett svart streck är inte guld, för guld ger ett gult streck.'],
 [ch('q1', 'detail', 'Vilket mineral är mjukast på Mohs hårdhetsskala?', ['Talk', 'Kvarts', 'Diamant', 'Kalkspat'],
     'Mohs hårdhetsskala har tio steg: talk är 1 och diamant är 10.', 'モース{硬度|こうど}でいちばんやわらかいのは{滑石|かっせき}で、{硬度|こうど}は1です。'),
  tf('q2', 'detail', 'Man kan repa kvarts med en kniv.', False,
     'Talk kan man repa med nageln, men kvarts kan man inte ens repa med en kniv.', '{石英|せきえい}はナイフでも{傷|きず}がつきません。'),
  ch('q3', 'inference', 'Varför bygger man kaminer av täljsten?', ['Den håller värmen länge', 'Den är mycket hård', 'Den glittrar i solen', 'Den är klar som glas'],
     'Den håller värmen länge, och därför bygger man kaminer av den.', 'ソープストーンは{熱|ねつ}を{長|なが}くたもつので、{暖炉|だんろ}に{使|つか}われます。'),
  ch('q4', 'usage', 'Vad kallas ren kvarts som är klar som glas?', ['Bergkristall', 'Kvartsit', 'Glimmerskiffer', 'Talk'],
     'Bergkristall är ren kvarts som är klar som glas.', 'ガラスのように{透明|とうめい}な{純粋|じゅんすい}な{石英|せきえい}を「bergkristall（{水晶|すいしょう}）」と{言|い}います。'),
  tf('q5', 'inference', 'En gul sten med svart streckfärg är inte guld.', True,
     'En gul och blank sten som ger ett svart streck är inte guld, för guld ger ett gult streck.', '{金|きん}の{条痕色|じょうこんしょく}は{黄色|きいろ}なので、{黒|くろ}い{線|せん}が{出|で}る{石|いし}は{金|きん}ではありません。')])
conv = ('Ni pratar om hur man undersöker stenar och mineral.',
 ['Vilka saker hemma kan man använda för att testa hårdhet?', 'Har du sett en bergkristall eller en kamin av täljsten?',
  'Tycker du att det är svårt att se skillnad på olika stenar?', 'Varför tror du att guld och vissa andra mineral är så dyra?'])
fd(125, 'mineralens-egenskaper', 'Mineralens egenskaper', '{鉱物|こうぶつ}の{性質|せいしつ}',
   'Lär dig undersöka ett mineral med enkla tester för hårdhet, glans och streckfärg, och förklara hur egenskaperna påverkar vad man använder en sten till.',
   '{硬|かた}さ、つや、{条痕色|じょうこんしょく}の{簡単|かんたん}なテストで{鉱物|こうぶつ}を{調|しら}べ、その{性質|せいしつ}によって{石|いし}の{使|つか}い{道|みち}が{決|き}まることを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['natur', 'geologi', 'mineral'])

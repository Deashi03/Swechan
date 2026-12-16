import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.sätta-gränser.1', explanation={'sv': 'Att sätta gränser betyder att man bestämmer vad som är okej för en och säger nej till det som inte är det, till exempel att inte svara på mejl på kvällen eller inte låta någon behandla en illa. Det är viktigt för att man inte ska gå in i väggen. Föräldrar sätter också gränser för sina barn.',
 'ja': '「sätta gränser」は、{夜|よる}はメールに{返事|へんじ}しない、{人|ひと}にひどい{扱|あつか}いをさせないなど、{自分|じぶん}にとって{何|なに}が{大丈夫|だいじょうぶ}かを{決|き}め、そうでないことには{断|ことわ}ることです。{燃|も}え{尽|つ}きないために{大切|たいせつ}です。{親|おや}が{子|こ}どもにルールを{決|き}めるという{意味|いみ}でも{使|つか}います。'})

reading = ('Där drar jag gränsen', [
 'Sofia har en ny kollega, Markus. Han är trevlig, men lite gränslös. Han frågar om hennes lön och om hennes pojkvän, och han tar sig friheter: han äter hennes yoghurt i kylskåpet och läser papper på hennes bord.',
 'En dag läser han ett mejl på hennes skärm när hon är borta. Då tycker Sofia att han går över gränsen. Hon känner efter och förstår att det här är en personlig gräns för henne.',
 '– Jag vill inte att du läser mina mejl, säger hon lugnt. Jag tycker om att prata med dig, men jag drar gränsen här. Markus blir röd och säger förlåt.',
 'På kvällen träffar Sofia sin vän Elsa. Elsas pojkvän ringer tre gånger. Han vill veta var hon är och vem hon är med. Han blir arg om hon inte svarar, och sedan skuldbelägger han henne: – Du bryr dig inte om mig!',
 '– Han är kontrollerande, säger Sofia försiktigt. Du ska inte behöva känna så. Elsa säger att hon ibland känner sig utnyttjad också, för hon betalar alltid när de går ut.',
 '– Du har rätt att sätta gränser, säger Sofia. Om du vill kan vi prata mer om det i morgon.'],
 [ch('q1', 'detail', 'Vad gör Markus med Sofias yoghurt?', ['Han äter den', 'Han slänger den', 'Han köper en ny', 'Han ger den till Elsa'],
     'Han frågar om hennes lön och om hennes pojkvän, och han tar sig friheter: han äter hennes yoghurt i kylskåpet och läser papper på hennes bord.', 'マルクスは{冷蔵庫|れいぞうこ}にあるソフィアのヨーグルトを{勝手|かって}に{食|た}べます。'),
  ch('q2', 'usage', 'Vad betyder det att Markus går över gränsen?', ['Han gör något som inte längre är okej', 'Han reser till ett annat land', 'Han springer för fort', 'Han byter jobb'],
     'Då tycker Sofia att han går över gränsen.', '「gå över gränsen」は、もう{許|ゆる}されないことをするという{意味|いみ}です。'),
  tf('q3', 'detail', 'Markus blir arg när Sofia säger ifrån.', False,
     'Markus blir röd och säger förlåt.', 'マルクスは{顔|かお}を{赤|あか}くして{謝|あやま}ります。'),
  ch('q4', 'inference', 'Varför tycker Sofia att Elsas pojkvän är kontrollerande?', ['Han vill alltid veta var Elsa är och vem hon är med', 'Han betalar alltid när de går ut', 'Han ringer aldrig', 'Han läser hennes mejl på jobbet'],
     'Han vill veta var hon är och vem hon är med.', '{彼|かれ}はエルサがどこにいて、{誰|だれ}といるかをいつも{知|し}りたがります。'),
  ch('q5', 'usage', 'Vad gör pojkvännen när han skuldbelägger Elsa?', ['Han får henne att känna att det är hennes fel', 'Han ber om ursäkt', 'Han betalar middagen', 'Han lyssnar på henne'],
     'Han blir arg om hon inte svarar, och sedan skuldbelägger han henne: – Du bryr dig inte om mig!', '「{僕|ぼく}のことなんかどうでもいいんだ」と{言|い}って、エルサに{罪悪感|ざいあくかん}を{抱|いだ}かせます。'),
 ])
conv = ('Ni pratar om personliga gränser och om hur man säger ifrån.',
 ['Vad är en personlig gräns för dig?', 'Hur säger man ifrån till en kollega som är gränslös?',
  'Har du någon gång känt dig utnyttjad?', 'Är det lättare att sätta gränser i Sverige eller i Japan?'])
v2(251, 'dar-drar-jag-gransen', 'Sätta gränser', '{境界線|きょうかいせん}を{引|ひ}く',
   'Lär dig säga ifrån när någon går för långt och förstå ord för beteenden som inte är okej i en relation.',
   '{誰|だれ}かがやりすぎたときにはっきり{言|い}い、{人間関係|にんげんかんけい}でよくない{行動|こうどう}を{表|あらわ}す{言葉|ことば}がわかるようになります。',
   'B2', reading, conv, tags=['relationer', 'gränser', 'arbete'])

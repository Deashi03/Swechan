import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från flodmynningen ut mot oceanen', [
 'När en flod når havet, går vattnet långsammare, och sanden och leran som floden har tagit med sig sjunker till botten. Med tiden kan det bildas ett delta, där floden delar sig i många armar. Ett delta breder ut sig mer och mer ut i havet, om floden tar med sig mycket material.',
 'Nilens delta i Egypten är ett känt exempel. Förr steg floden varje sommar och översvämmade marken. När vattnet sjönk undan på hösten, låg ett lager av bördig lera kvar på åkrarna. I flodmynningar och i deltan bildas också sandbankar, där vattnet är mycket grunt. De kan vara farliga för båtar.',
 'Där flodvatten och havsvatten blandas, blir vattnet lite salt. Det kallas bräckvatten. Östersjön är ett stort exempel. Den är ett innanhav, som nästan har land runt sig och bara har en smal väg ut till Atlanten. Eftersom många floder rinner ut i den, är vattnet mycket mindre salt än i oceanerna. Därför lever både fiskar från sötvatten och fiskar från havet där.',
 'Utanför kusten fortsätter kontinenten en bit under vattnet. Den delen kallas kontinentalsockeln, och där är havet sällan djupare än ett par hundra meter. Längre ut sjunker botten brant ner mot oceanens djup. På kontinentalsockeln finns mycket fisk, och där har man också hittat olja och gas.',
 'Det som flyter på havsytan kan resa mycket långt med strömmarna. Ett isberg från Grönland kan driva söderut i flera år, och bara en liten del av det syns ovanför vattnet. En flaskpost som någon har kastat i havet kan komma i land på andra sidan jorden. Men det mesta vattnet når havet på ett mindre synligt sätt: regn sipprar ner i marken, blir grundvatten och rinner till slut ut i floderna.'],
 [ch('q1', 'detail', 'Varför bildas ett delta där en flod når havet?', ['Vattnet går långsammare och sanden sjunker till botten', 'Havet trycker in sand i floden', 'Isberg tar med sig sand', 'Vattnet blir salt'],
     'När en flod når havet, går vattnet långsammare, och sanden och leran som floden har tagit med sig sjunker till botten.', '{川|かわ}が{海|うみ}に{着|つ}くと{流|なが}れが{遅|おそ}くなり、{運|はこ}んできた{砂|すな}や{泥|どろ}が{底|そこ}に{沈|しず}みます。'),
  tf('q2', 'detail', 'Bördig lera låg kvar på åkrarna när Nilens vatten sjönk undan.', True,
     'När vattnet sjönk undan på hösten, låg ett lager av bördig lera kvar på åkrarna.', '{秋|あき}に{水|みず}が{引|ひ}くと、{畑|はたけ}には{肥|こ}えた{泥|どろ}の{層|そう}が{残|のこ}りました。'),
  ch('q3', 'usage', 'Vad är bräckvatten?', ['Vatten som är lite salt', 'Vatten utan salt', 'Vatten som är saltare än havet', 'Vatten som har frusit'],
     'Där flodvatten och havsvatten blandas, blir vattnet lite salt. Det kallas bräckvatten.', '{川|かわ}の{水|みず}と{海|うみ}の{水|みず}がまざると、{少|すこ}し{塩|しお}からい{水|みず}になります。それが{汽水|きすい}です。'),
  ch('q4', 'inference', 'Varför finns det mycket fisk på kontinentalsockeln?', ['Havet är inte så djupt där', 'Där finns bräckvatten', 'Det finns isberg där', 'Det finns olja där'],
     'Den delen kallas kontinentalsockeln, och där är havet sällan djupare än ett par hundra meter.', '{大陸棚|たいりくだな}では、{海|うみ}の{深|ふか}さがたいてい{数百|すうひゃく}メートル{以下|いか}なので、{魚|さかな}が{多|おお}くいます。'),
  tf('q5', 'detail', 'Det mesta av ett isberg syns ovanför vattnet.', False,
     'Ett isberg från Grönland kan driva söderut i flera år, och bara en liten del av det syns ovanför vattnet.', '{氷山|ひょうざん}は、{水面|すいめん}の{上|うえ}に{見|み}えるのはごく{一部|いちぶ}だけです。')])
conv = ('Ni pratar om floder, hav och vad som flyter med strömmarna.',
 ['Har du badat i Östersjön? Märkte du att vattnet inte var så salt?', 'Vilka stora floder och deltan har du sett?',
  'Skulle du vilja skicka en flaskpost? Vad skulle du skriva?', 'Varför tror du att många stora städer ligger vid en flodmynning?'])
fd(500, 'dar-floder-moter-havet', 'Där floder möter havet', '{川|かわ}が{海|うみ}に{出会|であ}うところ',
   'Lär dig förklara vad som händer där en flod når havet, hur ett innanhav som Östersjön fungerar och hur vatten och föremål rör sig i havet.',
   '{川|かわ}が{海|うみ}に{着|つ}くところで{何|なに}が{起|お}きるか、バルト{海|かい}のような{内海|ないかい}のしくみ、そして{水|みず}やものが{海|うみ}の{中|なか}をどう{動|うご}くかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['geografi', 'hav'])

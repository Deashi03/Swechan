import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.Konkurrensverket.1', examples=[
    {'sv': 'Konkurrensverket vill ta reda på om företagen har samarbetat om priserna.', 'ja': '{競争庁|きょうそうちょう}は、{会社|かいしゃ}が{値段|ねだん}について{協力|きょうりょく}していたかを{調|しら}べようとしています。'}])
fix('s.avreglering.1', examples=[
    {'sv': 'Efter avregleringen kunde man välja mellan flera elbolag.', 'ja': '{規制緩和|きせいかんわ}の{後|あと}、いくつもの{電力会社|でんりょくがいしゃ}から{選|えら}べるようになりました。'},
    {'sv': 'Efter avregleringen kom flera nya företag in på marknaden.', 'ja': '{規制緩和|きせいかんわ}の{後|あと}、いくつもの{新|あたら}しい{会社|かいしゃ}が{市場|しじょう}に{参入|さんにゅう}しました。'}],
    explanation={'sv': 'En avreglering betyder att staten slutar bestämma över en marknad och släpper in fler företag. I Sverige har man till exempel gjort avregleringar av el och telefon. Tanken är att konkurrensen ska ge lägre priser och fler val, men alla är inte överens om att det alltid blir bättre.',
    'ja': '「avreglering（{規制緩和|きせいかんわ}）」は、{国|くに}が{市場|しじょう}を{管理|かんり}するのをやめ、より{多|おお}くの{会社|かいしゃ}を{参入|さんにゅう}させることです。スウェーデンでは、{電力|でんりょく}や{電話|でんわ}などで{規制緩和|きせいかんわ}が{行|おこな}われました。{競争|きょうそう}によって{値段|ねだん}が{下|さ}がり、{選択肢|せんたくし}が{増|ふ}えるという{考|かんが}えですが、いつも{良|よ}くなるとは{限|かぎ}らないという{意見|いけん}もあります。'})
reading = ('Hur konkurrens påverkar priserna', [
 'Ett lands ekonomi kan delas in i två stora delar: den privata sektorn med alla företag och den offentliga sektorn med stat, regioner och kommuner. Alla företag tillsammans kallas näringslivet. Inom näringslivet finns många branscher, till exempel byggbranschen och restaurangbranschen.',
 'I varje bransch måste företagen tänka på sin prissättning. Priset ska täcka vad varan kostar att göra, men kunderna får inte tycka att det är för dyrt. Om många företag säljer samma sak kan konkurrensen pressa priserna. Ibland blir det priskrig, när företagen sänker priserna mer och mer för att ta kunder från varandra.',
 'Konkurrens är alltså ofta bra för kunderna. Men om ett eller två företag dominerar en marknad kan de höja priserna, eftersom kunderna inte har så många andra val.',
 'Ännu värre är det när företag i hemlighet kommer överens om priserna i stället för att konkurrera. Det kallas en kartell och är förbjudet. I Sverige är det Konkurrensverket som ska upptäcka karteller och se till att företagen konkurrerar på ett rättvist sätt.',
 'Staten kan också öka konkurrensen genom avreglering. Då tar staten bort regler eller ett monopol så att fler företag får sälja, som när svenskarna fick välja elbolag själva. Alla är dock inte överens om att avregleringar alltid har gett lägre priser.'],
 [ch('q1', 'detail', 'Vad kallas alla företag i ett land tillsammans?', ['Näringslivet', 'Den offentliga sektorn', 'En bransch', 'En kartell'],
     'Alla företag tillsammans kallas näringslivet.', 'すべての{会社|かいしゃ}をまとめて「näringsliv（{産業界|さんぎょうかい}）」と{言|い}います。'),
  tf('q2', 'detail', 'En kartell är tillåten om företagen är små.', False,
     'Det kallas en kartell och är förbjudet.', 'カルテルは{禁止|きんし}されています。'),
  ch('q3', 'usage', 'Vad heter det när företag sänker priserna mer och mer för att ta kunder från varandra?', ['Priskrig', 'Avreglering', 'Prissättning', 'Sektor'],
     'Ibland blir det priskrig, när företagen sänker priserna mer och mer för att ta kunder från varandra.', '{客|きゃく}を{奪|うば}い{合|あ}うために{値段|ねだん}を{下|さ}げ{続|つづ}けることを「priskrig（{値下|ねさ}げ{競争|きょうそう}）」と{言|い}います。'),
  tf('q4', 'inference', 'Ett företag som dominerar en marknad kan ofta ta högre priser.', True,
     'Men om ett eller två företag dominerar en marknad kan de höja priserna, eftersom kunderna inte har så många andra val.', '{客|きゃく}にほかの{選択肢|せんたくし}が{少|すく}ないので、{支配的|しはいてき}な{会社|かいしゃ}は{値段|ねだん}を{上|あ}げられます。'),
  ch('q5', 'inference', 'Varför gör staten en avreglering?', ['För att fler företag ska få konkurrera', 'För att skapa en kartell', 'För att ett företag ska dominera', 'För att höja priserna'],
     'Då tar staten bort regler eller ett monopol så att fler företag får sälja, som när svenskarna fick välja elbolag själva.', '{規則|きそく}や{独占|どくせん}をなくして、より{多|おお}くの{会社|かいしゃ}が{競争|きょうそう}できるようにするためです。')])
conv = ('Ni pratar om priserna i butiker och vad som gör att något blir dyrt eller billigt.',
 ['Har du märkt ett priskrig någon gång? Vad hände?', 'Är det bra eller dåligt att några stora kedjor dominerar en marknad?',
  'Vilken bransch skulle du vilja arbeta i? Varför?', 'Ska staten sköta el och tåg, eller ska företag konkurrera?'])
fo(132, 'konkurrens-pa-marknaden', 'Konkurrens på marknaden', '{市場|しじょう}での{競争|きょうそう}',
   'Lär dig förklara hur konkurrens påverkar priserna och vad samhället gör när den inte fungerar.',
   '{競争|きょうそう}が{値段|ねだん}にどう{影響|えいきょう}するか、また{競争|きょうそう}がうまくいかないとき{社会|しゃかい}が{何|なに}をするかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekonomi'])

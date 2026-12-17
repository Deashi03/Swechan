import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.kasta-en-blick.1', usageNote={'sv': 'Den som kastar en blick tittar bara en kort stund, och ofta helt öppet.',
    'ja': 'kasta en blick は、ほんの{短|みじか}い{間|あいだ}だけ{見|み}ることで、たいていは{隠|かく}さずに{見|み}ます。'})
reading = ('Möten på skärmen', [
 'Yuki har telefonskräck. Hon tycker inte om att ringa till folk hon inte känner, och hon skickar hellre ett mejl eller ett sms. Men i chatten blir det ibland fel. En gång gjorde autokorrigeringen om ”hej” till ”hem”, och kollegan undrade om Yuki ville gå hem.',
 'Hennes kollega Johan skriver nästan aldrig några skiljetecken. Han skickar också meddelanden vid okristliga tider, till exempel klockan halv sex på morgonen. Yuki har bett honom att vänta till efter åtta.',
 'I veckan hade gruppen ett videomöte. Johan delade skärmen och visade några bilder från ett möte med en kund. Han hade frågat om lov innan han tog dem. Kunden hade också sagt att han fick skicka vidare bilderna till gruppen.',
 'Yuki kastade en blick på klockan mitt i mötet. Mötet hade redan hållit på i en timme. Det är svårt att möta blicken på en skärm, tänkte hon, för man tittar på kameran eller på ansiktena, aldrig på båda.',
 'Efter mötet berättade Yuki om en film som hon hade sett, där en flicka neg för drottningen. – Gör man fortfarande så i Sverige? frågade hon. – Bara för kungen och drottningen, skrattade Johan. Och knappt ens då.'],
 [ch('q1', 'detail', 'Vad gör Yuki hellre än att ringa?', ['Skickar ett mejl eller ett sms', 'Går dit själv', 'Skriver ett brev', 'Ber Johan att ringa'],
     'Hon tycker inte om att ringa till folk hon inte känner, och hon skickar hellre ett mejl eller ett sms.', 'ユキは{知|し}らない{人|ひと}に{電話|でんわ}するのが{苦手|にがて}で、メールやショートメッセージを{送|おく}るほうを{選|えら}びます。'),
  ch('q2', 'usage', 'Vad betyder det att Johan skickar meddelanden vid okristliga tider?', ['Han skickar dem när det är för tidigt eller för sent.', 'Han skickar dem bara på söndagar.', 'Han skickar dem till kyrkan.', 'Han skickar dem för sällan.'],
     'Han skickar också meddelanden vid okristliga tider, till exempel klockan halv sex på morgonen.', '「okristliga tider」は、{朝|あさ}5{時半|じはん}のような、{早|はや}すぎたり{遅|おそ}すぎたりする{非常識|ひじょうしき}な{時間|じかん}のことです。'),
  tf('q3', 'inference', 'Autokorrigeringen gjorde att kollegan förstod fel.', True,
     'En gång gjorde autokorrigeringen om ”hej” till ”hem”, och kollegan undrade om Yuki ville gå hem.', 'オートコレクトで「hej」が「hem」に{変|か}わったので、{同僚|どうりょう}はユキが{家|いえ}に{帰|かえ}りたいのかと{思|おも}いました。'),
  tf('q4', 'detail', 'Johan tog bilderna utan att fråga kunden.', False,
     'Han hade frågat om lov innan han tog dem.', 'ヨハンは{写真|しゃしん}を{撮|と}る{前|まえ}に{許可|きょか}をもらっていました。'),
  ch('q5', 'inference', 'Varför är det svårt att möta blicken i ett videomöte?', ['Man kan inte titta på kameran och ansiktena samtidigt.', 'Skärmen är för liten.', 'Ingen har kameran på.', 'Johan delar skärmen hela tiden.'],
     'Det är svårt att möta blicken på en skärm, tänkte hon, för man tittar på kameran eller på ansiktena, aldrig på båda.', 'カメラと{画面|がめん}の{顔|かお}を{同時|どうじ}に{見|み}ることはできないので、{視線|しせん}を{合|あ}わせるのが{難|むずか}しいのです。')])
conv = ('Ni pratar om att ringa, chatta och ha möten på nätet.',
 ['Ringer du hellre eller skriver du hellre? Varför?', 'Hur sent på kvällen är det okej att skicka ett meddelande?',
  'Vad är svårt med videomöten?', 'Har autokorrigeringen någon gång ställt till det för dig?'])
v3(144, 'telefon-chatt-och-videomoten', 'Telefon, chatt och videomöten', '{電話|でんわ}、チャット、ビデオ{会議|かいぎ}',
   'Lär dig prata om hur det känns att ringa, vad som kan bli fel i en chatt och hur man uppför sig i ett möte på nätet.',
   '{電話|でんわ}をかけるときの{気持|きも}ちや、チャットで{起|お}こりやすい{間違|まちが}い、ネット{上|じょう}の{会議|かいぎ}でのふるまい{方|かた}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kommunikation', 'netikett'])

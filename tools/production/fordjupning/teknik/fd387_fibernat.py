import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Fiber till huset', [
 'Anders och Naoko bor i ett hus utanför Sundsvall. I många år har de haft telefon och långsamt bredband via kopparnätet, det gamla nätet av kopparledningar. Men de stora bolagen håller på att ta bort kopparnätet i hela Sverige, och därför har grannarna startat en fiberförening. Den ska bygga ett eget fibernät i byn, som medlemmarna sedan äger tillsammans.',
 'Varje hus betalar en avgift för att bli ansluten. För de pengarna gräver föreningen ner fiber längs vägen fram till varje tomtgräns, där husets egen tomt börjar. Från tomtgränsen fram till huset gräver Anders själv.',
 'Det blir mycket arbete. Efter jobbet gräver Anders en smal grop genom trädgården, och där lägger han ner ett orange skyddsrör av plast. Vägen förbi huset är väl upplyst, så när det blir mörkt arbetar han vidare i ljuskäglan från lyktstolpen vid tomtgränsen.',
 'Två veckor senare kommer en tekniker. Hon blåser in fiberkabeln i röret med luft under tryck, och det tar bara några minuter. Kabeln har tunna trådar av glas som för data med ljus. Inne i huset sätter teknikern upp en mediaomvandlare på väggen i tvättstugan. Där slutar fiberkabeln, och ljuset görs om till signaler som routern kan använda. Naoko kopplar deras router till den med en nätverkskabel, och snart lyser alla lampor grönt.',
 'Nu kan de själva välja internetleverantör i det nya fibernätet. Naoko jämför priser och väljer ett abonnemang utan bindningstid. – Snabbare bredband och billigare än förut, säger hon. Anders tycker att det var värt allt grävande.'],
 [ch('q1', 'inference', 'Varför startade grannarna en fiberförening?', ['Kopparnätet ska tas bort', 'De ville sälja sina hus', 'Kommunen bad dem om det', 'Mobilnätet var för dyrt'],
     'Men de stora bolagen håller på att ta bort kopparnätet i hela Sverige, och därför har grannarna startat en fiberförening.', '{銅線|どうせん}{網|もう}が{廃止|はいし}されるからです。'),
  ch('q2', 'detail', 'Vem gräver från tomtgränsen fram till huset?', ['Anders själv', 'Föreningen', 'Teknikern', 'Kommunen'],
     'Från tomtgränsen fram till huset gräver Anders själv.', '{敷地|しきち}の{境界|きょうかい}から{家|いえ}までは、アンデシュが{自分|じぶん}で{掘|ほ}ります。'),
  ch('q3', 'usage', 'Hur kommer fiberkabeln in i skyddsröret?', ['Teknikern blåser in den', 'Anders drar in den för hand', 'Den ligger redan i röret', 'Grannarna skjuter in den'],
     'Hon blåser in fiberkabeln i röret med luft under tryck, och det tar bara några minuter.', '{技術者|ぎじゅつしゃ}が{空気|くうき}の{圧力|あつりょく}で{送|おく}り{込|こ}みます。'),
  tf('q4', 'detail', 'Mediaomvandlaren sitter i köket.', False,
     'Inne i huset sätter teknikern upp en mediaomvandlare på väggen i tvättstugan.', 'メディアコンバーターは{洗濯室|せんたくしつ}の{壁|かべ}にあります。'),
  tf('q5', 'inference', 'Naoko kan byta abonnemang när hon vill.', True,
     'Naoko jämför priser och väljer ett abonnemang utan bindningstid.', '{契約期間|けいやくきかん}の{縛|しば}りがないので、いつでも{変|か}えられます。')])
conv = ('Ni pratar om internet hemma och om att dra in fiber i ett hus eller en lägenhet.',
 ['Har du fiber hemma? Hur fick du det?', 'Skulle du kunna tänka dig att gräva själv för att få fiber?',
  'Vad är viktigast när du väljer internetleverantör: pris, hastighet eller bindningstid?', 'Hur får man internet i ett hus i Japan?'])
fd(387, 'fibernat', 'Fibernät', '{光|ひかり}ファイバー{網|もう}',
   'Du lär dig att prata om fiber till huset: hur ett fibernät byggs och betalas, vad som händer på din egen tomt och inne i huset när fibern kopplas in och hur du sedan väljer internetleverantör.',
   '{家|いえ}に{光回線|ひかりかいせん}を{引|ひ}くことについて{話|はな}せるようになります。{光|ひかり}ファイバー{網|もう}がどのように{作|つく}られ、{費用|ひよう}がどう{払|はら}われるのか、{光回線|ひかりかいせん}をつなぐときに{自分|じぶん}の{敷地|しきち}や{家|いえ}の{中|なか}で{何|なに}が{起|お}こるのか、そしてそのあとインターネット{業者|ぎょうしゃ}をどう{選|えら}ぶのかを{学|まな}びます。',
   'B2', reading, conv, tags=['fiber', 'internet', 'teknik'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att ta ut utan att ta slut på', [
 'Skog och fisk är förnybara resurser. De växer till igen, men bara om vi inte tar mer än naturen hinner ge tillbaka. Att förvalta en resurs betyder att ta hand om den så att den räcker länge, även för kommande generationer.',
 'I svensk skog gör en skördare det mesta av arbetet. Maskinen tar ner trädet, tar bort grenarna och delar stammen i bitar, allt på några sekunder. De tjockaste delarna blir plankor. Tunna träd och toppar kallas massaved och körs till ett pappersbruk, där de blir papper och kartong.',
 'Det vanligaste sättet är att ta ner alla träd på en gång. Efteråt ligger ett kalhygge kvar, en öppen yta med stubbar. Enligt lagen måste skogsägaren se till att ny skog växer upp. Därför återplanterar man med små plantor. Efter tio eller tjugo år gör man en gallring: man tar bort en del av de unga träden, så att de som står kvar får mer ljus och växer bättre.',
 'Många vill se mer hyggesfritt skogsbruk. Då tar man bara ut några träd i taget, och det finns alltid skog kvar. Det är bättre för djur, växter och friluftsliv, men det kan vara dyrare och svårare att planera.',
 'Med fisken är det liknande. Om fångsten varje år är större än det antal fiskar som växer upp, blir det till slut för få kvar. Det har hänt med torsken i Östersjön. Där har EU infört ett fiskeförbud i stora delar av havet, för att ge torsken en chans att bli fler igen.'],
 [ch('q1', 'detail', 'Vart körs massaveden?', ['Till ett pappersbruk', 'Till ett sågverk för plankor', 'Till kalhygget', 'Till ett värmeverk'],
     'Tunna träd och toppar kallas massaved och körs till ett pappersbruk, där de blir papper och kartong.', '{細|ほそ}い{木|き}や{先端|せんたん}はパルプ{材|ざい}と{呼|よ}ばれ、{製紙工場|せいしこうじょう}に{運|はこ}ばれます。'),
  tf('q2', 'detail', 'Skogsägaren måste se till att ny skog växer upp efter ett kalhygge.', True,
     'Enligt lagen måste skogsägaren se till att ny skog växer upp.', '{法律|ほうりつ}により、{森林所有者|しんりんしょゆうしゃ}は{新|あたら}しい{森|もり}が{育|そだ}つようにしなければなりません。'),
  ch('q3', 'usage', 'Varför gör man en gallring?', ['För att träden som står kvar ska få mer ljus', 'För att ta ner alla träd på en gång', 'För att plantera nya träd', 'För att göra papper av unga träd'],
     'Efter tio eller tjugo år gör man en gallring: man tar bort en del av de unga träden, så att de som står kvar får mer ljus och växer bättre.', '{間伐|かんばつ}では{若|わか}い{木|き}の{一部|いちぶ}を{取|と}り{除|のぞ}き、{残|のこ}った{木|き}がもっと{光|ひかり}を{受|う}けてよく{育|そだ}つようにします。'),
  tf('q4', 'inference', 'I ett hyggesfritt skogsbruk blir det aldrig ett kalhygge.', True,
     'Då tar man bara ut några träd i taget, och det finns alltid skog kvar.', '{皆伐|かいばつ}をしない{林業|りんぎょう}では、{一度|いちど}に{数本|すうほん}だけ{切|き}るので、いつも{森|もり}が{残|のこ}ります。'),
  ch('q5', 'inference', 'Varför finns det ett fiskeförbud för torsk i Östersjön?', ['Fångsten har varit större än det som växer upp', 'Torsken är giftig att äta', 'Ingen vill köpa torsk', 'Det finns för många torskar'],
     'Om fångsten varje år är större än det antal fiskar som växer upp, blir det till slut för få kvar.', '{毎年|まいとし}の{漁獲|ぎょかく}が{育|そだ}つ{魚|さかな}の{数|かず}より{多|おお}いと、やがて{魚|さかな}が{少|すく}なくなりすぎます。')])
conv = ('Ni pratar om hur man kan använda skog och fisk utan att de tar slut.',
 ['Har du sett ett kalhygge eller en skördare? Vad tänkte du?', 'Vilket skogsbruk tycker du är bäst? Varför?',
  'Vilken fisk äter man mycket i Japan? Finns det tillräckligt av den?', 'Vem ska bestämma hur mycket man får fiska: länderna, EU eller fiskarna själva?'])
fd(511, 'att-forvalta-skog-och-fisk', 'Att förvalta skog och fisk', '{森|もり}と{魚|さかな}の{資源管理|しげんかんり}',
   'Lär dig beskriva hur skogen avverkas och planteras igen och hur man kan förvalta skog och fisk så att de inte tar slut.',
   '{森|もり}がどのように{伐採|ばっさい}され、また{植|う}えられるかを{説明|せつめい}し、{森|もり}や{魚|さかな}がなくならないように{管理|かんり}する{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['miljö', 'skog', 'fiske'],
   factSources=[('EU har infört ett fiskeförbud för torsk i stora delar av Östersjön.', 'Havs- och vattenmyndigheten, havochvatten.se (torskfiske i Östersjön)', 'årligen')])

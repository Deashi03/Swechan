import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Mindre mat i soporna', [
 'Sara och Kenji bor tillsammans i en lägenhet i Malmö. En kväll ser de hur mycket mat de slänger varje vecka. – Vi har för mycket matsvinn, säger Sara.',
 'De bestämmer sig för att ändra några saker. Innan de handlar tittar de i kylen och skriver en inköpslista. Då köper de inte saker som de redan har hemma.',
 'De försöker också ta vara på resterna. Överblivet ris blir stekt ris nästa dag, och gamla grönsaker blir soppa. – I Japan säger man mottainai, säger Kenji. Det betyder ungefär att det är synd att slösa.',
 'En morgon hittar Sara en mjölk som är utgången. Hon luktar och smakar på den. Den är fin, så hon slänger den inte.',
 'Det som inte går att äta, till exempel skal, är matavfall. När de har ätit skrapar de tallrikarna, och resten lägger de i en särskild påse. I deras kommun blir matavfallet till biogas.',
 'Saras mamma har en kompost i trädgården. – Där blir matavfallet till jord, säger hon. Den använder jag till blommorna.',
 ], [
  ch('q1', 'detail', 'Vad gör Sara och Kenji innan de handlar?', ['De skriver en inköpslista.', 'De slänger maten i kylen.', 'De lagar soppa.', 'De ringer Saras mamma.'],
     'Innan de handlar tittar de i kylen och skriver en inköpslista.', '{買|か}い{物|もの}の{前|まえ}に{冷蔵庫|れいぞうこ}を{見|み}て、{買|か}い{物|もの}リストを{書|か}きます。'),
  ch('q2', 'usage', 'Vad betyder mottainai, enligt Kenji?', ['Att det är synd att slösa', 'Att maten är god', 'Att man ska handla mer', 'Att maten är utgången'],
     'Det betyder ungefär att det är synd att slösa.', '「もったいない」は、{無駄|むだ}にするのは{惜|お}しいという{意味|いみ}だとケンジは{説明|せつめい}します。'),
  tf('q3', 'detail', 'Sara slänger mjölken för att den är utgången.', False,
     'Den är fin, så hon slänger den inte.', 'サラはにおいをかいで{味|あじ}を{確|たし}かめ、{大丈夫|だいじょうぶ}だったので{捨|す}てません。'),
  ch('q4', 'detail', 'Vad blir matavfallet till i deras kommun?', ['Biogas', 'Jord', 'Soppa', 'Papper'],
     'I deras kommun blir matavfallet till biogas.', '{彼|かれ}らの{市|し}では、{生|なま}ごみはバイオガスになります。'),
  tf('q5', 'inference', 'Saras mamma använder jorden från komposten.', True,
     'Den använder jag till blommorna.', 'お{母|かあ}さんはコンポストでできた{土|つち}を{花|はな}に{使|つか}っています。'),
 ])
conv = ('Ni pratar om mat som blir över och om hur man kan slänga mindre.',
 ['Vad gör du med mat som blir över?', 'Skriver du en inköpslista innan du handlar?', 'Slänger du mat som är utgången, eller luktar och smakar du först?', 'Hur sorterar man matavfall där du bor?'])
v2(61, 'matsvinn-och-rester', 'Matsvinn och rester', '{食品|しょくひん}ロスと{残|のこ}り{物|もの}',
   'Lär dig prata om hur man kan slänga mindre mat: planera inköpen, använda rester och sortera det som inte går att äta.',
   '{買|か}い{物|もの}を{計画|けいかく}したり、{残|のこ}り{物|もの}を{使|つか}ったり、{食|た}べられないものを{分別|ぶんべつ}したりして、{捨|す}てる{食|た}べ{物|もの}を{減|へ}らす{方法|ほうほう}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['mat', 'miljö', 'hemmet'])

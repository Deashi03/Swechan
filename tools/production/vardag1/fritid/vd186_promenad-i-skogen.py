import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.frisk-luft.1', defSv='Ren luft utomhus. Man mår ofta bättre av att vara ute i den en stund.',
    defJa='{外|そと}のきれいな{空気|くうき}。しばらく{外|そと}にいると、{気分|きぶん}がよくなることが{多|おお}い。')
fix('s.snår.1', defSv='En plats där små träd och andra växter står så tätt att det är svårt att gå där.',
    defJa='{小|ちい}さな{木|き}やほかの{植物|しょくぶつ}がびっしり{生|は}えていて、{歩|ある}きにくい{所|ところ}。')
reading = ('En söndag i skogen', [
 'Yuki har bott i Sverige i ett år. Hon jobbar mycket och sitter vid datorn hela dagarna. En söndag frågar hennes kollega Karin: – Vill du följa med på en skogspromenad? Du behöver lite frisk luft.',
 'De tar bussen till skogen utanför stan. Först går de på en bred skogsväg av grus. Efter en stund säger Karin att de ska vika av till en smal stig. Stigen går genom en tät skog, och det är nästan mörkt mellan träden.',
 'Sedan kommer de ut i en glänta. Solen skiner, och vid kanten står en liten dunge med björkar. – Här brukar jag dricka kaffe, säger Karin. Efter fikat går de vidare. Stigen blir smalare, och snart måste de ta sig fram genom ett snår. En stor trädstam ligger över stigen, och Yuki kliver över den.',
 'Det har regnat i veckan, så marken är lerig. Stenarna är våta och hala. I leran ser Yuki djurspår. – Det är en älg, säger Karin. Hon berättar också att hon har ett hemligt svampställe i skogen, men hon vill inte säga var.',
 'På vägen hem är Yuki trött men glad. – Jag tänkte inte på jobbet en enda gång, säger hon. – Det är därför jag går i skogen, svarar Karin. Där blir huvudet lugnt igen. Yuki skrattar. – I Japan kallar vi det skogsbad, säger hon.'],
 [ch('q1', 'detail', 'Varför tycker Karin att Yuki ska följa med?', ['Yuki behöver lite frisk luft', 'Yuki vill plocka bär', 'Yuki har aldrig sett en älg', 'Yuki ska lära sig vägen'],
     'Du behöver lite frisk luft.', '{少|すこ}し{外|そと}の{空気|くうき}を{吸|す}ったほうがいいからです。'),
  ch('q2', 'detail', 'Vad gör de efter fikat i gläntan?', ['De tar sig fram genom ett snår', 'De tar bussen hem', 'De går tillbaka på skogsvägen', 'De letar svamp'],
     'Stigen blir smalare, och snart måste de ta sig fram genom ett snår.', 'やぶの{中|なか}を{苦労|くろう}して{進|すす}まなければなりません。'),
  ch('q3', 'inference', 'Varför är marken lerig?', ['Det har regnat i veckan', 'Det har snöat på natten', 'Karin har hällt ut vatten', 'Älgar har gått där'],
     'Det har regnat i veckan, så marken är lerig.', '{今週|こんしゅう}は{雨|あめ}が{降|ふ}ったので、{地面|じめん}がぬかるんでいます。'),
  tf('q4', 'detail', 'Karin berättar var hennes svampställe är.', False,
     'Hon berättar också att hon har ett hemligt svampställe i skogen, men hon vill inte säga var.', '{秘密|ひみつ}の{場所|ばしょ}なので、どこかは{教|おし}えません。'),
  tf('q5', 'usage', 'När Yuki kliver över trädstammen, tar hon ett långt steg över den.', True,
     'En stor trädstam ligger över stigen, och Yuki kliver över den.', '「kliva över」は、{大|おお}きな{一歩|いっぽ}でまたいで{越|こ}えることです。')])
conv = ('Ni pratar om att gå på promenad i skogen.',
 ['Brukar du gå på skogspromenader? Var och med vem?', 'Går du helst på en skogsväg eller på en smal stig? Varför?',
  'Vad gör du för att bli lugn i huvudet?', 'Har du provat skogsbad? Hur var det?'])
vd(186, 'promenad-i-skogen', 'Promenad i skogen', '{森|もり}の{中|なか}の{散歩|さんぽ}',
   'Lär dig att beskriva en promenad i skogen: vägen man går, hur marken ser ut och hur man kommer förbi det som ligger i vägen.',
   '{森|もり}の{散歩|さんぽ}について、{歩|ある}く{道|みち}、{地面|じめん}の{様子|ようす}、{道|みち}をふさぐものをどう{越|こ}えるかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['natur', 'friluftsliv'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Vår galax och dess grannar', [
 'En mörk natt långt från ljuset i städerna ser stjärnhimlen helt annorlunda ut. Då syns en svag, ljus strimma över himlen. Det är Vintergatan, den galax som solen och jorden hör till. Vi ser den från insidan, och därför ser den ut som ett band av ljus. Bandet består av miljarder stjärnor som ligger så långt bort att man inte kan se dem var för sig.',
 'Galaxer har olika former. En spiralgalax är platt som en skiva och har spiralarmar som går ut från mitten. I armarna finns mycket gas och stoft, och där föds många nya stjärnor. En stavspiralgalax har dessutom en lång stav av stjärnor genom mitten, och armarna börjar vid stavens ändar. Vintergatan är en sådan galax. En elliptisk galax har ingen skiva och inga armar, utan ser ut som ett ägg. Där finns mest gamla stjärnor.',
 'Solen ligger i en av spiralarmarna, ungefär 26 000 ljusår från galaxens centrum. I centrum finns ett supermassivt svart hål, med en massa som är fyra miljoner gånger större än solens. Man kan inte se det, men man kan se hur stjärnorna nära det rör sig mycket snabbt i sina banor.',
 'Enligt Einsteins teori är rummet och tiden inte skilda saker, utan bildar tillsammans rumtiden. En stor massa böjer rumtiden, och det är det vi känner som tyngdkraft. När två svarta hål snurrar runt varandra och till slut går ihop, skickar de ut gravitationsvågor, som går genom rumtiden som vågor på vatten.',
 'Einstein förutsade gravitationsvågorna redan 1916, men de är så svaga att det tog nästan hundra år att mäta dem. År 2015 lyckades forskare i USA för första gången fånga en gravitationsvåg från två svarta hål som hade gått ihop långt bort i universum.'],
 [ch('q1', 'detail', 'Varför ser Vintergatan ut som ett band av ljus?', ['Vi ser den från insidan', 'Den är mycket liten', 'Den är elliptisk', 'Den ligger nära jorden'],
     'Vi ser den från insidan, och därför ser den ut som ett band av ljus.', 'わたしたちは{銀河|ぎんが}を{内側|うちがわ}から{見|み}ているので、{光|ひかり}の{帯|おび}のように{見|み}えます。'),
  ch('q2', 'usage', 'Vilken sorts galax är Vintergatan?', ['En stavspiralgalax', 'En elliptisk galax', 'En galax utan form', 'En galax utan stjärnor'],
     'En stavspiralgalax har dessutom en lång stav av stjärnor genom mitten, och armarna börjar vid stavens ändar. Vintergatan är en sådan galax.', '{天|あま}の{川|がわ}{銀河|ぎんが}は{棒渦巻銀河|ぼううずまきぎんが}です。'),
  tf('q3', 'detail', 'I en elliptisk galax finns mest unga stjärnor.', False,
     'Där finns mest gamla stjärnor.', '{楕円銀河|だえんぎんが}には、おもに{古|ふる}い{星|ほし}があります。'),
  ch('q4', 'inference', 'Hur vet man att det finns ett svart hål i Vintergatans centrum?', ['Stjärnorna nära det rör sig mycket snabbt', 'Man kan se det med blotta ögat', 'Det lyser starkare än solen', 'Det skickar ut ljus'],
     'Man kan inte se det, men man kan se hur stjärnorna nära det rör sig mycket snabbt i sina banor.', 'ブラックホールそのものは{見|み}えませんが、その{近|ちか}くの{星|ほし}がとても{速|はや}く{動|うご}いていることがわかります。'),
  tf('q5', 'detail', 'Man mätte en gravitationsvåg för första gången 2015.', True,
     'År 2015 lyckades forskare i USA för första gången fånga en gravitationsvåg från två svarta hål som hade gått ihop långt bort i universum.', '2015{年|ねん}、アメリカの{研究者|けんきゅうしゃ}が{初|はじ}めて{重力波|じゅうりょくは}をとらえました。')])
conv = ('Ni pratar om stjärnhimlen och om galaxer.',
 ['Har du sett Vintergatan på himlen? Var var du då?', 'Vad heter Vintergatan på japanska, och finns det en saga om den?',
  'Tycker du att det är lätt eller svårt att förstå tanken på rumtid?', 'Tror du att det finns liv i andra galaxer?'])
fd(503, 'vintergatan-och-andra-galaxer', 'Vintergatan och andra galaxer', '{天|あま}の{川|がわ}{銀河|ぎんが}とほかの{銀河|ぎんが}',
   'Lär dig beskriva hur Vintergatan och andra galaxer ser ut, vad som finns i galaxens centrum och vad gravitationsvågor är.',
   '{天|あま}の{川|がわ}{銀河|ぎんが}やほかの{銀河|ぎんが}の{形|かたち}、{銀河|ぎんが}の{中心|ちゅうしん}にあるもの、そして{重力波|じゅうりょくは}とは{何|なに}かを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['astronomi', 'galaxer'])

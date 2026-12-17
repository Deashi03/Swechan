import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Från ägg till fjäril', [
 'Klass 9B har ett projekt om insekternas livscykel. Läraren Johan har några larver i en låda med nät. Johan förklarar att många insekter går igenom fyra stadier: ägg, larv, puppa och fullbildad insekt. Det kallas fullständig förvandling.',
 'Först lägger fjärilen ägg på ett blad. När ett ägg är kläckt kommer en liten larv ut. Larverna äter nästan hela tiden och växer snabbt. Efter några veckor slutar de äta och förpuppar sig.',
 'I puppan byggs larvens kropp om till en fjäril. Den här stora förändringen kallas metamorfos. Efter ett par veckor kommer en fullbildad fjäril ut.',
 'Men alla insekter blir inte puppor. Gräshoppor och trollsländor har ofullständig förvandling. Ur ägget kommer en nymf som liknar en liten vuxen insekt utan vingar. Nymfen ömsar skinn flera gånger innan den blir fullbildad. Trollsländans nymfer lever i vatten, ofta i ett år eller längre.',
 'Skalbaggar har också fullständig förvandling. Hos ollonborren lever larverna tre eller fyra år i jorden innan de förpuppar sig. Ekoxen, Sveriges största skalbagge, är larv ännu längre, i gamla döda ekar. Hos lysmasken äter larverna sniglar, och de vuxna honorna lyser i gräset på natten under sommaren.',
 'Flugor har samma slags förvandling. Dagsländan lever däremot länge i vattnet som nymf, men den vuxna dagsländan lever bara några timmar eller dagar. – Varje art har sin egen livscykel, säger Johan.',
 ],
 [
  ch('q1', 'detail', 'Vilka är de fyra stadierna i en fullständig förvandling?', ['Ägg, larv, puppa och fullbildad insekt', 'Ägg, nymf, puppa och larv', 'Larv, nymf, kokong och ägg', 'Ägg, larv, nymf och fjäril'],
     '… ägg, larv, puppa och fullbildad insekt. Det kallas fullständig förvandling.', '{卵|たまご}、{幼虫|ようちゅう}、さなぎ、{成虫|せいちゅう}です。'),
  ch('q2', 'usage', 'Vad gör larverna innan de förpuppar sig?', ['De slutar äta', 'De lägger ägg', 'De får vingar', 'De flyger iväg'],
     'Efter några veckor slutar de äta och förpuppar sig.', '{食|た}べるのをやめます。'),
  ch('q3', 'detail', 'Var lever trollsländans nymfer?', ['I vatten', 'I en kokong', 'Under barken', 'I en myrstack'],
     'Trollsländans nymfer lever i vatten, ofta i ett år eller längre.', '{水|みず}の{中|なか}です。'),
  tf('q4', 'detail', 'Gräshoppor blir puppor.', False,
     'Men alla insekter blir inte puppor. Gräshoppor och trollsländor har ofullständig förvandling.', 'バッタはさなぎになりません。'),
  tf('q5', 'inference', 'Ekoxen behöver gamla döda ekar för att kunna leva.', True,
     'Ekoxen, Sveriges största skalbagge, är larv ännu längre, i gamla döda ekar.', 'ヨーロッパミヤマクワガタの{幼虫|ようちゅう}は{古|ふる}い{枯|か}れたオークの{木|き}の{中|なか}で{育|そだ}つので、そうした{木|き}がないと{生|い}きられません。'),
 ])
conv = ('Ni pratar om insekternas livscykel och om förvandlingar i naturen.',
 ['Har du sett en larv bli en fjäril?', 'Vilken insekt tycker du har den mest spännande livscykeln?', 'Varför tror du att larver och fullbildade insekter ser så olika ut?', 'Hur skyddar du dig mot myggor på sommaren?'])
fs = [{'text': 'Ollonborrens larver lever tre till fyra år i jorden. Ekoxen är Sveriges största skalbagge, och larven utvecklas i flera år i död ekved. Lysmaskens larver äter sniglar, och de vingslösa honorna lyser på sommarnätterna.', 'source': 'Artdatabanken, SLU (artfakta ollonborre, ekoxe, lysmask)', 'checked': '2026-12-17', 'recheck': 'aldrig'}, {'text': 'Insekter med fullständig förvandling (till exempel fjärilar, skalbaggar, bin, myror, flugor och myggor) går igenom stadierna ägg, larv, puppa och fullbildad insekt.', 'source': 'Nationalencyklopedin, ”metamorfos”; Encyclopaedia Britannica, ”metamorphosis”', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Larven slutar äta före förpuppningen; hos många nattfjärilar spinner larven en kokong av silke runt puppan. I puppan omvandlas kroppen, och den kläckta fjärilen låter vingarna torka innan den flyger.', 'source': 'Encyclopaedia Britannica, ”lepidopteran”, ”pupa”', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Insekter med ofullständig förvandling (till exempel gräshoppor, trollsländor och dagsländor) har stadierna ägg, nymf och fullbildad insekt; nymfen ömsar hud flera gånger och har inget puppstadium.', 'source': 'Nationalencyklopedin, ”metamorfos”; Encyclopaedia Britannica, ”metamorphosis”', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Trollsländornas nymfer lever i vatten, ofta ett till flera år beroende på art. Myggornas larver lever i vatten.', 'source': 'Nationalencyklopedin, ”trollsländor”, ”myggor”', 'checked': '2026-12-03', 'recheck': 'aldrig'}, {'text': 'Dagsländornas nymfer lever i vatten i upp till ett par år, medan de vuxna dagsländorna bara lever några timmar till några dagar.', 'source': 'Nationalencyklopedin, ”dagsländor”', 'checked': '2026-12-03', 'recheck': 'aldrig'}]
v4(201, 'metamorfos-och-livscykler', 'Metamorfos och livscykler', '{変態|へんたい}とライフサイクル',
   'Lär dig beskriva insekternas livscykler och förklara skillnaden mellan fullständig och ofullständig förvandling.',
   '{昆虫|こんちゅう}のライフサイクルを{説明|せつめい}できるようになり、{完全変態|かんぜんへんたい}と{不完全変態|ふかんぜんへんたい}のちがいを{理解|りかい}します。',
   'B2', reading, conv, tags=['natur', 'djur', 'insekter'], factSources=fs)

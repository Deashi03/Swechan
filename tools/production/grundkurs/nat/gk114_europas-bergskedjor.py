import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.omstridd.1', explanation={
 'sv': 'Något som är omstritt är något som olika grupper tycker olika om, och där frågan inte är löst. Man talar om en omstridd fråga, ett omstritt beslut eller en omstridd plats. Ordet används ofta i nyheter.',
 'ja': '「omstridd」は、いろいろなグループの{考|かんが}えが{違|ちが}っていて、まだ{解決|かいけつ}していないことを{表|あらわ}します。「en omstridd fråga（{論争|ろんそう}のある{問題|もんだい}）」「ett omstritt beslut（{物議|ぶつぎ}を{醸|かも}す{決定|けってい}）」のように{使|つか}い、ニュースによく{出|で}てきます。'})
fix('s.över-havet.1', defSv='Om hur högt något ligger: räknat från havets yta, så att man kan jämföra olika platser.',
    defJa='どのくらい{高|たか}いところにあるかについて：{海面|かいめん}から{測|はか}って。いろいろな{場所|ばしょ}を{比|くら}べるときに{使|つか}う。')
fix('s.omstridd.1', examples=[{'sv': 'Vem som äger huset är en omstridd fråga.', 'ja': 'その{家|いえ}の{所有者|しょゆうしゃ}が{誰|だれ}かは、{争|あらそ}いのある{問題|もんだい}です。'},
                             {'sv': 'Beslutet var omstritt i många år.', 'ja': 'その{決定|けってい}は{何年|なんねん}も{議論|ぎろん}の{的|まと}になりました。'}])
fix('s.järnridån.1', explanation={
    'sv': 'Ordet kommer från ett tal av Winston Churchill år 1946. Längs gränsen fanns taggtråd och soldater, så att människor från länderna i öst inte kunde fly.',
    'ja': 'この{言葉|ことば}は、1946{年|ねん}のウィンストン・チャーチルの{演説|えんぜつ}から{来|き}ています。{国境|こっきょう}には{有刺鉄線|ゆうしてっせん}が{張|は}られ、{兵士|へいし}がいて、{東側|ひがしがわ}の{国々|くにぐに}の{人々|ひとびと}が{逃|に}げられないようになっていました。'})
fix('s.mångfald.1', examples=[{'sv': 'Inom islam finns en stor mångfald av traditioner.', 'ja': 'イスラム{教|きょう}には、さまざまな{伝統|でんとう}があります。'},
                             {'sv': 'Skolan tycker att mångfalden bland eleverna är bra.', 'ja': 'その{学校|がっこう}は、{生徒|せいと}の{多様性|たようせい}をよいことだと{考|かんが}えています。'}])
fix('s.glaciär.1', defSv='En stor massa is som har bildats av snö och som långsamt rör sig nedåt i bergen eller ut mot havet.',
    examples=[{'sv': 'Glaciären ligger högt uppe mellan bergen.', 'ja': 'その{氷河|ひょうが}は{山|やま}と{山|やま}の{間|あいだ}の{高|たか}いところにあります。'}])
reading = ('Bergen i Europa', [
 'Europas största bergskedja är Alperna. De går genom åtta länder, från Frankrike i väster till Österrike och Slovenien i öster. Den högsta bergstoppen är Mont Blanc, som är ungefär 4 800 meter över havet. Mont Blanc är snötäckt hela året.',
 'Längre ner på bergen växer ofta barrskog. Högre upp finns bara gräs och små blommor, och högst upp ligger stora glaciärer. Många människor bor i byar långt ner, där det är varmare.',
 'Förr var det svårt att resa över Alperna. I dag finns det långa tunnlar. Gotthardbastunneln i Schweiz är 57 kilometer lång och är världens längsta tunnel för tåg. På vintern kommer många turister för att åka skidor.',
 'Andra stora bergskedjor i Europa är Pyrenéerna, Karpaterna och Kaukasus. I Kaukasus ligger berget Elbrus, som är 5 642 meter över havet. Men det är omstritt om Kaukasus hör till Europa. Om man räknar det till Europa, är Elbrus Europas högsta berg.',
 'Berg har ofta skilt länder från varandra. Pyrenéerna ligger till exempel mellan Spanien och Frankrike. Men under kalla kriget var det järnridån, inte ett berg, som delade Europa. I dag kan man resa fritt i stora delar av Europa och se mångfalden av språk och kulturer i bergen.'],
 [ch('q1', 'detail', 'Hur många länder går Alperna genom?', ['Åtta', 'Tre', 'Fem', 'Tolv'],
     'De går genom åtta länder, från Frankrike i väster till Österrike och Slovenien i öster.', 'アルプス{山脈|さんみゃく}は{八|はっ}か{国|こく}を{通|とお}っています。'),
  ch('q2', 'detail', 'Vad växer längre ner på bergen i Alperna?', ['Barrskog', 'Bara gräs', 'Ingenting', 'Bara små blommor'],
     'Längre ner på bergen växer ofta barrskog.', '{山|やま}の{低|ひく}いところには、よく{針葉樹林|しんようじゅりん}があります。'),
  tf('q3', 'inference', 'Alla är överens om att Elbrus är Europas högsta berg.', False,
     'Men det är omstritt om Kaukasus hör till Europa.', 'コーカサスがヨーロッパに{入|はい}るかどうかは{意見|いけん}が{分|わ}かれているので、みんなが{同|おな}じ{考|かんが}えではありません。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Det ligger snö på Mont Blanc hela året. Berget är …”', ['snötäckt', 'omstritt', 'europeiskt', 'beläget'],
     'Mont Blanc är snötäckt hela året.', 'モンブランは{一年中|いちねんじゅう}{雪|ゆき}に{覆|おお}われています。'),
  tf('q5', 'inference', 'Under kalla kriget var det ett berg som delade Europa.', False,
     'Men under kalla kriget var det järnridån, inte ett berg, som delade Europa.', '{冷戦|れいせん}の{間|あいだ}にヨーロッパを{分|わ}けていたのは、{山|やま}ではなく{鉄|てつ}のカーテンでした。')])
conv = ('Ni pratar om berg i Europa och i ert eget land.',
 ['Har du varit i Alperna eller i andra höga berg?', 'Vilket är det högsta berget i ditt land, och hur högt är det?',
  'Skulle du vilja gå upp på ett högt berg? Varför eller varför inte?', 'Har du åkt skidor? Var och hur gick det?'])
facts = [
 {'text': 'Alperna går genom Frankrike, Monaco, Schweiz, Liechtenstein, Italien, Tyskland, Österrike och Slovenien. Mont Blanc är ungefär 4 805 meter över havet; höjden ändras lite med snön på toppen och mättes 2025 till 4 807 meter.', 'source': 'Alpkonventionen; Encyclopaedia Britannica, ”Alps”, ”Mont Blanc”; departementet Haute-Savoie, mätning 2025', 'checked': '2026-12-09', 'recheck': 'årligen'},
 {'text': 'Gotthardbastunneln i Schweiz öppnade 2016 och är 57 kilometer lång, världens längsta järnvägstunnel.', 'source': 'SBB; Encyclopaedia Britannica, ”Gotthard Base Tunnel”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 {'text': 'Pyrenéerna bildar gränsen mellan Spanien och Frankrike, med Andorra mitt i bergen. Elbrus i Kaukasus är 5 642 meter över havet och är Europas högsta berg om man räknar Kaukasus till Europa.', 'source': 'Encyclopaedia Britannica, ”Pyrenees”, ”Mount Elbrus”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
]
gk(114, 'europas-bergskedjor', 'Europas bergskedjor', 'ヨーロッパの{山脈|さんみゃく}',
   'Lär dig beskriva Europas stora bergskedjor och naturen i bergen, och varför berg ofta har skilt länder och folk från varandra.',
   'ヨーロッパの{大|おお}きな{山脈|さんみゃく}と{山|やま}の{自然|しぜん}を{説明|せつめい}し、なぜ{山|やま}がしばしば{国|くに}や{人々|ひとびと}を{分|わ}けてきたのかを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'geografi', 'europa'], factSources=facts)

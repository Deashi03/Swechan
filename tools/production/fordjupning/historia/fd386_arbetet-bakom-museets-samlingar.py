import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Människorna och föremålen bakom utställningen', [
 'Ett stort museum kan äga flera hundra tusen samlingsföremål. Men bara en liten del visas i utställningarna. De flesta föremålen ligger i ett magasin, där det är mörkt, svalt och lika varmt hela året, så att de håller länge.',
 'Varje föremål får ett eget inventarienummer. Numret skrivs på föremålet eller på en liten lapp, och samma nummer står i museets lista. Om man vet numret kan man hitta allt som museet vet om föremålet. Alla föremål ägs inte heller av museet. En familj kan deponera en gammal tavla på museet. Då får museet visa och ta hand om den, men familjen äger den fortfarande.',
 'Bakom varje utställning finns många människor. En kurator planerar utställningen, väljer föremålen och skriver ofta texterna. En konservator tar hand om föremål som är gamla och sköra. Hon har bomullshandskar på sig när hon håller i dem och lagar dem varsamt om det behövs. En museipedagog tar emot grupper från skolor och ser till att besökarna lär sig något.',
 'När ett museum vill köpa något måste man också gå igenom föremålets ägarhistorik. Om det finns en lucka i den vet man inte var föremålet var under den tiden. Då kan någon ha tagit det utan lov, till exempel under ett krig.',
 'Den frågan gäller även svenska museer. Under 1600-talet tog svenska arméer mycket krigsbyte i Europa, till exempel böcker, tavlor och klockor från kyrkor. Många av sakerna finns i dag i svenska museer och bibliotek. En del människor tycker att de borde lämnas tillbaka, medan andra menar att de har blivit en del av Sveriges historia.',
 ], [
  ch('q1', 'detail', 'Var finns de flesta föremålen på ett museum?', ['I ett magasin', 'I utställningarna', 'Hos familjer', 'I andra länder'],
     'De flesta föremålen ligger i ett magasin, där det är mörkt, svalt och lika varmt hela året, så att de håller länge.', 'ほとんどの{品|しな}は、{暗|くら}くて{涼|すず}しく、{一年中|いちねんじゅう}{同|おな}じ{温度|おんど}の{収蔵庫|しゅうぞうこ}に{置|お}かれています。'),
  tf('q2', 'usage', 'Om en familj deponerar en tavla på ett museum äger museet tavlan.', False,
     'Då får museet visa och ta hand om den, men familjen äger den fortfarande.', '{博物館|はくぶつかん}はその{絵|え}を{展示|てんじ}し{管理|かんり}できますが、{持|も}ち{主|ぬし}は{家族|かぞく}のままです。'),
  ch('q3', 'detail', 'Vad gör en kurator?', ['Planerar utställningen och väljer föremålen', 'Lagar gamla föremål', 'Tar emot skolklasser', 'Bygger väggar och lampor'],
     'En kurator planerar utställningen, väljer föremålen och skriver ofta texterna.', 'キュレーターは{展示|てんじ}を{企画|きかく}し、{品|しな}を{選|えら}び、たいてい{説明文|せつめいぶん}も{書|か}きます。'),
  ch('q4', 'inference', 'Varför är en lucka i ägarhistoriken ett problem?', ['Föremålet kan ha tagits utan lov', 'Föremålet blir billigare', 'Föremålet går sönder', 'Föremålet får inget inventarienummer'],
     'Då kan någon ha tagit det utan lov, till exempel under ett krig.', 'その{場合|ばあい}、たとえば{戦争中|せんそうちゅう}に{誰|だれ}かが{無断|むだん}で{持|も}ち{去|さ}ったのかもしれません。'),
  tf('q5', 'inference', 'Alla är överens om vad man ska göra med svenskt krigsbyte från 1600-talet.', False,
     'En del människor tycker att de borde lämnas tillbaka, medan andra menar att de har blivit en del av Sveriges historia.', '{返|かえ}すべきだと{考|かんが}える{人|ひと}もいれば、もうスウェーデンの{歴史|れきし}の{一部|いちぶ}になったと{考|かんが}える{人|ひと}もいます。'),
 ])
conv = ('Ni pratar om arbetet på ett museum och om vem som ska äga gamla föremål.',
 ['Vilket arbete på ett museum skulle du helst vilja ha? Varför?', 'Varför tror du att bara en liten del av föremålen visas?', 'Ska krigsbyte lämnas tillbaka till det land det kom ifrån? Vad tycker du?', 'Finns det föremål från Japan i museer i andra länder?'])
fd(386, 'arbetet-bakom-museets-samlingar', 'Arbetet bakom museets samlingar', '{博物館|はくぶつかん}のコレクションを{支|ささ}える{仕事|しごと}',
   'Lär dig hur ett museum tar hand om sina föremål och vilka människor som arbetar bakom en utställning. Du kan också diskutera varför det är viktigt att veta vem som har ägt ett föremål.',
   '{博物館|はくぶつかん}が{収蔵品|しゅうぞうひん}をどのように{管理|かんり}し、{展示|てんじ}の{裏|うら}でどんな{人|ひと}たちが{働|はたら}いているのかを{学|まな}びます。また、ある{品|しな}をだれが{持|も}っていたかを{知|し}ることがなぜ{大切|たいせつ}なのかを{話|はな}し{合|あ}えるようになります。',
   'B2', reading, conv, tags=['historia', 'museum'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.indelning.1', explanation={
    'sv': 'Ordet används när man talar om hur något är delat, till exempel ett land i mindre områden eller djur i grupper. Samma sak kan ha flera olika indelningar.',
    'ja': '{国|くに}を{小|ちい}さな{地域|ちいき}に{分|わ}けたり、{動物|どうぶつ}をグループに{分|わ}けたりするなど、{何|なに}かがどう{分|わ}けられているかを{話|はな}すときに{使|つか}います。{同|おな}じものでも、いくつもの{違|ちが}う{分|わ}け{方|かた}があります。'})
fix('s.gränsa-till.1', defSv='Ligga direkt bredvid ett annat land eller område, så att de möts.',
    defJa='ほかの{国|くに}や{地域|ちいき}のすぐとなりにあり、{接|せっ}している。')
fix('s.gränsa-till.2', examples=[{'sv': 'Det här gränsar till det omöjliga.', 'ja': 'これはほとんど{不可能|ふかのう}に{近|ちか}いです。'}])
fix('s.belägen.1',
    examples=[{'sv': 'Huset är beläget på en hög klippa.', 'ja': 'その{家|いえ}は{高|たか}い{岩|いわ}の{上|うえ}にあります。'},
              {'sv': 'Hotellet är vackert beläget vid havet.', 'ja': 'そのホテルは{海辺|うみべ}の{美|うつく}しい{場所|ばしょ}にあります。'}],
    explanation={'sv': 'Belägen betyder att något ligger på ett visst ställe. Man säger att ett hus är beläget på ett berg eller att en stad är vackert belägen vid havet. Ordet är formellt; i vardagligt språk säger man hellre att något ligger någonstans.',
                 'ja': '「belägen」は、{何|なに}かがある{場所|ばしょ}にあるという{意味|いみ}です。「{家|いえ}が{山|やま}の{上|うえ}に{位置|いち}している」「{町|まち}が{海辺|うみべ}の{美|うつく}しい{場所|ばしょ}にある」のように{言|い}います。かたい{言葉|ことば}で、ふだんの{話|はなし}では「ligger」を{使|つか}うほうがふつうです。'})
fix('s.landmassa.1',
    examples=[{'sv': 'Asien är den största landmassan på jorden.', 'ja': 'アジアは{地球上|ちきゅうじょう}でいちばん{大|おお}きな{陸地|りくち}です。'},
              {'sv': 'Grönland är en stor landmassa med mycket is.', 'ja': 'グリーンランドは{氷|こおり}の{多|おお}い{大|おお}きな{陸地|りくち}です。'}],
    explanation={'sv': 'En landmassa är ett mycket stort område av land, till exempel en världsdel eller en stor ö. Ordet används när man talar om hur stort landet är, inte om länder och var de slutar. Ordet är lite formellt.',
                 'ja': '「landmassa」は、{大陸|たいりく}や{大|おお}きな{島|しま}のような、とても{広|ひろ}い{陸地|りくち}のまとまりです。{国|くに}やその{境|さかい}ではなく、{陸地|りくち}の{広|ひろ}さについて{話|はな}すときに{使|つか}います。{少|すこ}しかたい{言葉|ことば}です。'})
fix('s.gränsdragning.1',
    defSv='Hur och var man bestämmer att ett land eller ett område ska sluta och ett annat börja.',
    defJa='ある{国|くに}や{地域|ちいき}がどこで{終|お}わり、{別|べつ}の{国|くに}や{地域|ちいき}がどこから{始|はじ}まるかを{決|き}めること。',
    examples=[{'sv': 'Gränsdragningen mellan Indien och Pakistan ledde till krig.', 'ja': 'インドとパキスタンの{国境|こっきょう}の{画定|かくてい}は、{戦争|せんそう}につながりました。'},
              {'sv': 'Gränsdragningen efter kriget skapade nya problem.', 'ja': '{戦後|せんご}の{国境|こっきょう}の{画定|かくてい}が、{新|あたら}しい{問題|もんだい}を{生|う}みました。'}],
    explanation={'sv': 'I Afrika och Asien bestämde länder i Europa ofta var ett land skulle sluta och ett annat börja, utan att man tänkte på var olika folk bodde. Därför kan ett land i dag ha många folkgrupper, och ett folk kan bo i flera länder. Det har lett till krig och andra problem.',
                 'ja': 'アフリカやアジアでは、さまざまな{民族|みんぞく}がどこに{住|す}んでいるかを{考|かんが}えずに、ヨーロッパの{国々|くにぐに}が{国|くに}の{境|さかい}を{決|き}めることがよくありました。そのため、{今日|こんにち}{一|ひと}つの{国|くに}に{多|おお}くの{民族|みんぞく}がいたり、{一|ひと}つの{民族|みんぞく}がいくつもの{国|くに}に{住|す}んでいたりします。それが{戦争|せんそう}やほかの{問題|もんだい}につながってきました。'})
reading = ('Var börjar och slutar Europa?', [
 'Europa är en av jordens världsdelar, och den är den näst minsta av dem. Men Europa är inte en egen landmassa. Europa och Asien ligger på samma stora landmassa, som man ibland kallar Eurasien. Därför är man inte helt överens om gränsdragningen mellan de två världsdelarna.',
 'Ofta säger man att Europa slutar vid Uralbergen och Uralfloden i Ryssland, vid Kaspiska havet och vid bergen i Kaukasus. Ryssland och Turkiet är belägna i båda världsdelarna. Den största delen av Rysslands yta ligger i Asien, men de flesta människor i Ryssland bor i den europeiska delen.',
 'Det finns ingen indelning av Europa som alla använder. FN delar Europa i fyra regioner: Nordeuropa, Västeuropa, Sydeuropa och Östeuropa. Andra talar också om Centraleuropa, till exempel om Tyskland, Polen och Österrike. Under kalla kriget var Europa delat i en östra och en västra del, och många tänker fortfarande så.',
 'Europa har en lång kustlinje, och de flesta europeiska länder ligger vid havet. Men några länder är inlandsstater, till exempel Schweiz, Österrike och Ungern. Schweiz gränsar till fem länder: Tyskland, Frankrike, Italien, Österrike och Liechtenstein.',
 'Europa är inte stort, men det finns många olika kulturer här. Det finns mer än fyrtio länder och många fler språk. Två grannländer kan ha helt olika språk, mat och traditioner.'],
 [ch('q1', 'detail', 'Vad säger texten om Europa och Asien?', ['De ligger på samma landmassa', 'De ligger långt från varandra', 'De är lika stora', 'Ett stort hav skiljer dem åt'],
     'Europa och Asien ligger på samma stora landmassa, som man ibland kallar Eurasien.', 'ヨーロッパとアジアは{同|おな}じ{大|おお}きな{陸塊|りくかい}の{上|うえ}にあります。'),
  ch('q2', 'detail', 'Hur många regioner delar FN Europa i?', ['Fyra', 'Två', 'Sju', 'Fem'],
     'FN delar Europa i fyra regioner: Nordeuropa, Västeuropa, Sydeuropa och Östeuropa.', '{国連|こくれん}はヨーロッパを{四|よっ}つの{地域|ちいき}に{分|わ}けています。'),
  ch('q3', 'usage', 'Vad betyder det att Schweiz är en inlandsstat?', ['Landet har ingen kust', 'Landet ligger på en ö', 'Landet är mycket litet', 'Landet har många sjöar'],
     'Men några länder är inlandsstater, till exempel Schweiz, Österrike och Ungern.', '{内陸国|ないりくこく}とは、{海|うみ}に{面|めん}していない{国|くに}のことです。'),
  tf('q4', 'detail', 'Den största delen av Rysslands yta ligger i Europa.', False,
     'Den största delen av Rysslands yta ligger i Asien, men de flesta människor i Ryssland bor i den europeiska delen.', 'ロシアの{面積|めんせき}の{大部分|だいぶぶん}はアジアにあります。'),
  tf('q5', 'inference', 'Alla är överens om var Europa slutar och Asien börjar.', False,
     'Därför är man inte helt överens om gränsdragningen mellan de två världsdelarna.', '{二|ふた}つの{大陸|たいりく}の{境|さかい}の{引|ひ}き{方|かた}については、{意見|いけん}が{完全|かんぜん}には{一致|いっち}していません。')])
conv = ('Ni pratar om Europas regioner och om var Europa börjar och slutar.',
 ['Vilka europeiska länder har du besökt eller vill du besöka?', 'Vilka grannländer har ditt land?',
  'Hör Ryssland och Turkiet till Europa, tycker du? Varför?', 'Vilka skillnader mellan europeiska länder har du märkt?'])
facts = [
 {'text': 'Europa räknas som den näst minsta världsdelen till ytan, efter Oceanien. Gränsen mot Asien är en överenskommelse och dras oftast längs Uralbergen, Uralfloden, Kaspiska havet och Kaukasus.', 'source': 'Nationalencyklopedin, ”Europa”; Encyclopaedia Britannica, ”Europe”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 {'text': 'Ungefär tre fjärdedelar av Rysslands yta ligger i Asien, men ungefär tre fjärdedelar av befolkningen bor i den europeiska delen. En liten del av Turkiet ligger väster om Bosporen, i Europa.', 'source': 'Encyclopaedia Britannica, ”Russia”, ”Turkey”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 {'text': 'FN:s statistiska indelning delar Europa i Nordeuropa, Västeuropa, Sydeuropa och Östeuropa.', 'source': 'United Nations Statistics Division, ”Standard country or area codes for statistical use (M49)”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
 {'text': 'Schweiz gränsar till Tyskland, Frankrike, Italien, Österrike och Liechtenstein. Schweiz, Österrike och Ungern har ingen kust. Europa har mellan 44 och 50 självständiga stater, beroende på hur man räknar.', 'source': 'Encyclopaedia Britannica, ”Switzerland”, ”Europe”', 'checked': '2026-12-09', 'recheck': 'aldrig'},
]
gk(108, 'europas-regioner', 'Europas regioner', 'ヨーロッパの{地域|ちいき}',
   'Lär dig hur Europa kan delas in i regioner, varför man inte är överens om var Europa slutar och hur man beskriver ett lands läge och grannländer.',
   'ヨーロッパをどのように{地域|ちいき}に{分|わ}けられるか、なぜヨーロッパの{境|さかい}について{意見|いけん}が{分|わ}かれるのか、そして{国|くに}の{位置|いち}や{隣国|りんごく}をどう{説明|せつめい}するかを{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'geografi', 'europa'], factSources=facts)

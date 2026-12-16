import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.enskilt-avlopp.1', examples=[
 {'sv': 'Sommarstugan har enskilt avlopp.', 'ja': 'その{別荘|べっそう}には{個別|こべつ}の{排水処理設備|はいすいしょりせつび}があります。'},
 {'sv': 'Kommunen kontrollerar att de enskilda avloppen gör vattnet tillräckligt rent.', 'ja': '{市|し}は、{個別|こべつ}の{排水設備|はいすいせつび}が{水|みず}を{十分|じゅうぶん}{浄化|じょうか}しているかを{確認|かくにん}します。'}])
fix('s.slamavskiljare.1', explanation={'sv': 'I en slamavskiljare sjunker det tunga i avloppsvattnet till botten och blir en tjock massa, medan vattnet rinner vidare ut i marken. Slamavskiljaren är bara det första steget i ett enskilt avlopp. Den måste tömmas regelbundet, annars följer massan med vattnet och förstör marken.',
 'ja': '{浄化槽|じょうかそう}では、{下水|げすい}の{重|おも}いものが{底|そこ}に{沈|しず}んで{汚泥|おでい}になり、{水|みず}はさらに{地中|ちちゅう}へ{流|なが}れていきます。{浄化槽|じょうかそう}は、{個別|こべつ}の{排水設備|はいすいせつび}の{最初|さいしょ}の{段階|だんかい}にすぎません。{定期的|ていきてき}にくみ{取|と}らないと、{汚泥|おでい}が{水|みず}といっしょに{流|なが}れ{出|で}て{土|つち}をだめにします。'})
fix('s.slamtömning.1', defSv='När en bil med en stor slang suger upp det som har samlats på botten av en slamavskiljare.',
 explanation={'sv': 'Vid slamtömning kommer en stor bil och suger upp det som har samlats i slamavskiljaren med en tjock slang. Kommunen bestämmer hur ofta det ska ske, ofta en gång om året för ett hus där man bor hela året. Husägaren betalar en avgift för varje slamtömning.',
 'ja': 'くみ{取|と}りでは、{大|おお}きな{車|くるま}が{来|き}て、{太|ふと}いホースで{浄化槽|じょうかそう}にたまった{汚泥|おでい}を{吸|す}い{上|あ}げます。どのくらいの{間隔|かんかく}で{行|おこな}うかは{市|し}が{決|き}め、{一年中|いちねんじゅう}{住|す}む{家|いえ}では{年|ねん}に{一度|いちど}のことが{多|おお}いです。{家|いえ}の{持|も}ち{主|ぬし}は、くみ{取|と}りのたびに{料金|りょうきん}を{払|はら}います。'})
fix('s.biologisk-rening.1', explanation={'sv': 'Vid biologisk rening gör miljarder bakterier jobbet. Man blåser in luft i bassängerna, eftersom bakterierna behöver syre, och de äter det som är löst i vattnet, bland annat kväve. Kemisk rening tar i stället bort andra ämnen med hjälp av kemikalier.',
 'ja': '{生物処理|せいぶつしょり}では、{何十億|なんじゅうおく}もの{細菌|さいきん}が{働|はたら}きます。{細菌|さいきん}には{酸素|さんそ}が{必要|ひつよう}なので{水槽|すいそう}に{空気|くうき}を{吹|ふ}きこみ、{細菌|さいきん}は{窒素|ちっそ}など{水|みず}に{溶|と}けたものを{食|た}べます。「kemisk rening（{化学処理|かがくしょり}）」は、かわりに{化学薬品|かがくやくひん}を{使|つか}ってほかの{物質|ぶっしつ}を{取|と}り{除|のぞ}きます。'})
fix('s.kemisk-rening.1', defSv='Ett reningssteg där man blandar kemikalier i vattnet, så att ämnen som skadar sjöar och hav sjunker till botten.',
 defJa='{水|みず}に{化学薬品|かがくやくひん}を{混|ま}ぜて、{湖|みずうみ}や{海|うみ}に{害|がい}を{与|あた}える{物質|ぶっしつ}を{底|そこ}に{沈|しず}める{処理|しょり}の{段階|だんかい}。',
 examples=[
 {'sv': 'Efter den kemiska reningen är vattnet nästan helt rent.', 'ja': '{化学処理|かがくしょり}の{後|あと}には、{水|みず}はほとんどきれいになっています。'},
 {'sv': 'Reningsverket fick kemisk rening på 1970-talet.', 'ja': 'その{下水処理場|げすいしょりじょう}に{化学処理|かがくしょり}が{入|はい}ったのは{一九七〇年代|せんきゅうひゃくななじゅうねんだい}です。'}],
 explanation={'sv': 'Vid kemisk rening blandar man ett ämne i vattnet, oftast ett salt av järn eller aluminium. Ämnen som annars skulle få alger att växa i sjöar och hav fastnar då i små bitar som sjunker till botten. Biologisk rening använder i stället bakterier.',
 'ja': '{化学処理|かがくしょり}では、{水|みず}にある{物質|ぶっしつ}、たいていは{鉄|てつ}やアルミニウムの{塩|えん}を{混|ま}ぜます。すると、そのままでは{湖|みずうみ}や{海|うみ}で{藻|も}を{増|ふ}やしてしまう{物質|ぶっしつ}が{小|ちい}さなかたまりにくっついて{底|そこ}に{沈|しず}みます。「biologisk rening（{生物処理|せいぶつしょり}）」は、かわりに{細菌|さいきん}を{使|つか}います。'})
fix('s.sedimentera.1', examples=[
 {'sv': 'I den lugna bassängen sedimenterar smutsen.', 'ja': '{静|しず}かな{水槽|すいそう}の{中|なか}で{汚|よご}れが{沈殿|ちんでん}します。'},
 {'sv': 'När vattnet hade stått stilla en timme hade smutsen sedimenterat.', 'ja': '{水|みず}を{一時間|いちじかん}{静|しず}かにしておくと、{汚|よご}れが{沈殿|ちんでん}していました。'}],
 explanation={'sv': 'När vatten står stilla sedimenterar små partiklar, alltså sjunker de långsamt till botten. I reningsverket låter man vattnet stå i stora bassänger så att smutsen hinner sedimentera. Ordet används mest i teknik och naturvetenskap; i vardagen säger man att något sjunker till botten.',
 'ja': '{水|みず}が{動|うご}かないと、{小|ちい}さな{粒子|りゅうし}は{沈殿|ちんでん}します。つまり、ゆっくり{底|そこ}に{沈|しず}みます。{下水処理場|げすいしょりじょう}では、{汚|よご}れが{沈殿|ちんでん}するように{大|おお}きな{水槽|すいそう}に{水|みず}をためておきます。おもに{技術|ぎじゅつ}や{自然科学|しぜんかがく}で{使|つか}う{言葉|ことば}で、ふだんは「sjunker till botten（{底|そこ}に{沈|しず}む）」と{言|い}います。'},
 frame={'subject': 'Smutsen'})
reading = ('Från smutsigt till rent vatten', [
 'Allt vatten som rinner ut ur toaletter, duschar och kök i en stad går till ett reningsverk. Där går vattnet genom flera reningssteg, och varje steg tar bort olika slags smuts.',
 'Först rinner vattnet genom ett galler, en rad med järnstänger som stoppar större saker som plast och våtservetter. Sedan kommer vattnet till ett sandfång. Där rinner det långsamt, så att sand och grus från gatorna hinner sjunka till botten. Därefter får vattnet stå stilla i stora bassänger, så att mindre partiklar hinner sedimentera.',
 'Nästa steg är biologisk rening. Där gör miljarder bakterier jobbet. Man blåser in luft i bassängerna, eftersom bakterierna behöver syre, och de äter det som är löst i vattnet. Efter det kommer kemisk rening. Man blandar ett ämne i vattnet som gör att fosfor fastnar i små bitar och sjunker till botten.',
 'Fosfor är viktigt för växter, men i sjöar och hav gör för mycket fosfor att alger växer för mycket. Det är ett stort problem i Östersjön. Därför är det viktigt att reningsverken tar bort så mycket fosfor som möjligt.',
 'Hus på landet är ofta inte kopplade till kommunens ledningar. De har i stället enskilt avlopp. Då rinner vattnet först till en slamavskiljare i marken, där det tunga sjunker till botten, och sedan ut i jorden, som gör det ännu renare. Slamavskiljaren måste tömmas regelbundet. Vid en slamtömning kommer en stor bil och suger upp det som har samlats på botten.'],
 [ch('q1', 'detail', 'Vad stoppar gallret?', ['Större saker som plast och våtservetter', 'Sand och grus', 'Fosfor', 'Bakterier'],
     'Först rinner vattnet genom ett galler, en rad med järnstänger som stoppar större saker som plast och våtservetter.', 'まず、{水|みず}はスクリーンを{通|とお}ります。スクリーンは{鉄|てつ}の{棒|ぼう}を{並|なら}べたもので、プラスチックやウェットティッシュなどの{大|おお}きなものを{止|と}めます。'),
  tf('q2', 'detail', 'Vid biologisk rening blåser man in luft eftersom bakterierna behöver syre.', True,
     'Man blåser in luft i bassängerna, eftersom bakterierna behöver syre, och de äter det som är löst i vattnet.', '{細菌|さいきん}には{酸素|さんそ}が{必要|ひつよう}なので、{水槽|すいそう}に{空気|くうき}を{吹|ふ}きこみます。{細菌|さいきん}は{水|みず}に{溶|と}けているものを{食|た}べます。'),
  ch('q3', 'usage', 'Var hinner sand och grus sjunka till botten?', ['I sandfånget', 'I gallret', 'I den kemiska reningen', 'I slamavskiljaren i staden'],
     'Där rinner det långsamt, så att sand och grus från gatorna hinner sjunka till botten.', 'そこでは{水|みず}がゆっくり{流|なが}れるので、{道路|どうろ}からの{砂|すな}や{砂利|じゃり}が{底|そこ}に{沈|しず}みます。'),
  ch('q4', 'inference', 'Varför är det viktigt att ta bort fosfor?', ['För mycket fosfor gör att alger växer i sjöar och hav', 'Fosfor skadar gallret', 'Bakterierna behöver fosfor', 'Fosfor gör vattnet varmt'],
     'Fosfor är viktigt för växter, men i sjöar och hav gör för mycket fosfor att alger växer för mycket.', 'リンは{植物|しょくぶつ}にとって{大切|たいせつ}ですが、{湖|みずうみ}や{海|うみ}にリンが{多|おお}すぎると{藻|も}が{増|ふ}えすぎます。'),
  tf('q5', 'inference', 'Ett hus med enskilt avlopp behöver aldrig någon slamtömning.', False,
     'Slamavskiljaren måste tömmas regelbundet.', '{浄化槽|じょうかそう}は{定期的|ていきてき}にくみ{取|と}らなければなりません。')])
conv = ('Ni pratar om avloppsvatten och hur det renas.',
 ['Vet du vart vattnet från din toalett tar vägen?', 'Vad borde man aldrig spola ner i toaletten?',
  'Skulle du vilja bo i ett hus med enskilt avlopp? Varför?', 'Hur kan vi minska problemen i Östersjön?'])
fd(279, 'reningsverk', 'Reningsverk', '{下水処理場|げすいしょりじょう}',
   'Lär dig förklara hur avloppsvatten renas steg för steg och hur hus på landet tar hand om sitt avlopp.',
   '{下水|げすい}がどのように{段階|だんかい}を{追|お}って{浄化|じょうか}されるか、そして{田舎|いなか}の{家|いえ}が{排水|はいすい}をどう{処理|しょり}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'vatten'])

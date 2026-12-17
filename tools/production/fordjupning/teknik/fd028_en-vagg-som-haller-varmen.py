import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.luftspalt.1', explanation={
 'sv': 'I luftspalten kan luft röra sig uppåt, så att fukt som har kommit in bakom fasaden kan torka bort. Luftspalten är ofta bara två–tre centimeter bred. Den är viktig bakom träpanel och tegel. Om man stänger luftspalten, till exempel när man tilläggsisolerar, kan väggen bli fuktig och skadas.',
 'ja': '{通気層|つうきそう}の{中|なか}では{空気|くうき}が{上|うえ}へ{流|なが}れるので、{外壁材|がいへきざい}の{裏|うら}に{入|はい}った{湿気|しっけ}が{乾|かわ}きます。{幅|はば}は2～3センチほどしかないことが{多|おお}いです。{木|き}の{羽目板|はめいた}やれんがの{裏|うら}では{特|とく}に{大切|たいせつ}です。{断熱|だんねつ}{工事|こうじ}のときなどに{通気層|つうきそう}をふさいでしまうと、{壁|かべ}が{湿|しめ}って{傷|いた}むことがあります。'})
fix('s.ångspärr.1', explanation={
 'sv': 'Inomhusluften innehåller mycket fukt från duschar, matlagning och människor. Om den fuktiga luften kommer in i den kalla isoleringen kan det bildas kondens, och väggen kan bli skadad. Därför sätter man upp en ångspärr av plast innanför isoleringen, innan man sätter upp gipsskivorna. Ångspärren sitter alltså på den varma sidan av väggen, vindskyddet på den kalla.',
 'ja': '{室内|しつない}の{空気|くうき}には、シャワーや{料理|りょうり}や{人|ひと}から{出|で}る{湿気|しっけ}がたくさん{含|ふく}まれています。この{湿|しめ}った{空気|くうき}が{冷|つめ}たい{断熱材|だんねつざい}に{入|はい}ると、{結露|けつろ}が{発生|はっせい}し、{壁|かべ}が{傷|いた}むことがあります。そこで、{石膏|せっこう}ボードを{張|は}る{前|まえ}に、{断熱材|だんねつざい}の{内側|うちがわ}にビニールの{防湿|ぼうしつ}シートを{張|は}ります。つまり{防湿|ぼうしつ}シートは{壁|かべ}の{暖|あたた}かい{側|がわ}に、{防風|ぼうふう}シートは{冷|つめ}たい{側|がわ}にあります。'})
fix('s.köldbrygga.1', examples=[
 {'sv': 'Värmekameran visade en köldbrygga runt fönstret.', 'ja': 'サーモグラフィーカメラで、{窓|まど}のまわりに{熱橋|ねっきょう}があることがわかりました。'},
 {'sv': 'Där det finns köldbryggor kan det bli fukt i väggen.', 'ja': '{熱橋|ねっきょう}があるところでは、{壁|かべ}の{中|なか}に{湿気|しっけ}がたまることがあります。'}])
fix('s.karm.1', explanation={
 'sv': 'Karmen sitter fast i väggen och rör sig inte. I ett fönster är det bågen som man öppnar, och i en dörr är det dörrbladet. Mellan karmen och väggen fyller man med isolering, och mellan karmen och bågen sitter en smal bit gummi som gör fönstret tätt. Ordet kan också betyda armstöd på en stol: en karmstol har karmar.',
 'ja': '{枠|わく}は{壁|かべ}に{固定|こてい}されていて{動|うご}きません。{窓|まど}で{開|あ}けるのは「båge（{障子|しょうじ}）」、ドアでは「dörrblad（ドア{本体|ほんたい}）」です。{枠|わく}と{壁|かべ}の{間|あいだ}には{断熱材|だんねつざい}を{詰|つ}め、{枠|わく}と{障子|しょうじ}の{間|あいだ}には、すき{間|ま}をふさぐ{細|ほそ}いゴムがついています。この{言葉|ことば}は{椅子|いす}のひじ{掛|か}けも{意味|いみ}し、「karmstol」はひじ{掛|か}け{椅子|いす}です。'})
reading = ('Väggens lager', [
 'I ett land där vintern är lång och kall är det viktigt att husen håller värmen. Det gör man med isolering, alltså material som gör att värmen inte går igenom väggen så lätt. Bra isolering innehåller mycket luft, eftersom stilla luft leder värme dåligt.',
 'Det vanligaste materialet i svenska hus är mineralull, som är gjord av sten eller glas. Den är mjuk och läggs mellan reglarna i väggen eller på vinden. Cellplast är en lätt plast med små bubblor av luft. Den säljs i hårda skivor och används ofta under golv och mot marken, där mineralull skulle bli blöt.',
 'En vägg har flera lager, och varje lager har sin uppgift. Längst in, under gipsskivan, sitter en ångspärr av plast. Den stoppar den fuktiga luften inifrån huset, så att den inte kommer in i den kalla isoleringen. Utanför isoleringen sitter ett vindskydd, som stoppar kall vind men släpper ut fukt. Mellan vindskyddet och fasaden finns en luftspalt, där luft kan röra sig och väggen kan torka.',
 'Även en bra vägg har svaga ställen. En köldbrygga är ett ställe där värmen lätt går ut, till exempel där en bit metall eller betong går genom väggen. Runt fönster och runt en dörr finns det ofta köldbryggor. Därför fyller man mellanrummet mellan karmen och väggen med isolering.',
 'Många hus som byggdes på 1960- och 1970-talen har för lite isolering. Då kan man tilläggsisolera, alltså lägga på ett extra lager. Det är ofta klokt att göra det när fasaden ändå ska bytas. Huset behöver sedan mindre energi för att vara varmt.'],
 [ch('q1', 'detail', 'Var sitter ångspärren?', ['Längst in, under gipsskivan', 'Utanför isoleringen', 'I luftspalten', 'Mellan karmen och väggen'],
     'Längst in, under gipsskivan, sitter en ångspärr av plast.', '{防湿|ぼうしつ}シートは、いちばん{内側|うちがわ}の{石膏|せっこう}ボードの{下|した}にあります。'),
  tf('q2', 'detail', 'Cellplast används ofta mot marken, där mineralull skulle bli blöt.', True,
     'Den säljs i hårda skivor och används ofta under golv och mot marken, där mineralull skulle bli blöt.', '{発泡|はっぽう}プラスチックは{硬|かた}い{板|いた}で、{鉱物繊維|こうぶつせんい}の{断熱材|だんねつざい}がぬれてしまう{床下|ゆかした}や{地面|じめん}に{接|せっ}する{部分|ぶぶん}によく{使|つか}われます。'),
  ch('q3', 'usage', 'Vilket ord passar? Huset har för lite isolering, så vi ska … det.', ['tilläggsisolera', 'måla om', 'stötta', 'lackera'],
     'Då kan man tilläggsisolera, alltså lägga på ett extra lager.', '「tilläggsisolera」は、{断熱材|だんねつざい}をもう{一層|いっそう}{足|た}すことです。'),
  tf('q4', 'inference', 'Vindskyddet ska stoppa all fukt, så att den stannar i väggen.', False,
     'Utanför isoleringen sitter ett vindskydd, som stoppar kall vind men släpper ut fukt.', '{防風|ぼうふう}シートは{冷|つめ}たい{風|かぜ}を{止|と}めますが、{湿気|しっけ}は{外|そと}に{出|だ}します。'),
  ch('q5', 'inference', 'Varför kan väggen kännas kall nära ett fönster?', ['Där finns ofta köldbryggor', 'Där finns ingen ångspärr', 'Där finns för mycket luft', 'Där är karmen gjord av cellplast'],
     'Runt fönster och runt en dörr finns det ofta köldbryggor.', '{窓|まど}やドアのまわりには{熱橋|ねっきょう}が{多|おお}く、{熱|ねつ}が{逃|に}げやすいからです。')])
conv = ('Ni pratar om hur man håller värmen inne i olika länder.',
 ['Hur varma är husen på vintern där du kommer ifrån?', 'Har du märkt någon skillnad mellan hus i Sverige och i Japan?',
  'Var i din bostad känns det kallt på vintern?', 'Tycker du att staten ska hjälpa människor att tilläggsisolera sina hus?'])
fd(28, 'en-vagg-som-haller-varmen', 'En vägg som håller värmen', '{熱|ねつ}を{逃|に}がさない{壁|かべ}',
   'Lär dig förklara hur en vägg i ett svenskt hus är byggd i lager, vad varje lager gör och var värmen lättast går ut.',
   'スウェーデンの{家|いえ}の{壁|かべ}がどのような{層|そう}でできているか、それぞれの{層|そう}の{役割|やくわり}、そして{熱|ねつ}がどこから{逃|に}げやすいかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['byggteknik', 'isolering'])

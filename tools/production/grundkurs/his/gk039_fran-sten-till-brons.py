import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.stockbåt.1', examples=[
    {'sv': 'De tog sig över sjön i en stockbåt.', 'ja': '{彼|かれ}らは{丸木舟|まるきぶね}で{湖|みずうみ}を{渡|わた}りました。'},
    {'sv': 'I blöt mark hittade man en stockbåt som var flera tusen år gammal.', 'ja': '{湿|しめ}った{土地|とち}から、{数千年前|すうせんねんまえ}の{丸木舟|まるきぶね}が{見|み}つかりました。'}])
fix('s.lerkärl.1', examples=[
    {'sv': 'Bönderna sparade säd i stora lerkärl.', 'ja': '{農民|のうみん}たちは{大|おお}きな{土器|どき}に{穀物|こくもつ}を{保存|ほぞん}しました。'},
    {'sv': 'I jorden hittade man bitar av ett gammalt lerkärl.', 'ja': '{土|つち}の{中|なか}から{古|ふる}い{土器|どき}のかけらが{見|み}つかりました。'}],
    explanation={'sv': 'Ett lerkärl är en skål eller en kruka av lera som man har bränt i eld så att den blir hård. I Norden började man göra lerkärl på stenåldern. Bitar av gamla lerkärl är bland det vanligaste man hittar i jorden, eftersom bränd lera håller i tusentals år.',
                 'ja': '「lerkärl」は、{粘土|ねんど}で{作|つく}り、{火|ひ}で{焼|や}いて{硬|かた}くした{器|うつわ}やつぼのことです。{北欧|ほくおう}では{石器時代|せっきじだい}に{土器|どき}が{作|つく}られ{始|はじ}めました。{焼|や}いた{粘土|ねんど}は{何千年|なんぜんねん}ももつので、{土器|どき}のかけらは、{地中|ちちゅう}から{見|み}つかるもっとも{一般的|いっぱんてき}なものの{一|ひと}つです。'})
fix('s.bronsålder.1', defSv='Tiden efter stenåldern, när man började göra redskap och andra saker av metall.',
    defJa='{石器時代|せっきじだい}のあとの、{金属|きんぞく}で{道具|どうぐ}などを{作|つく}り{始|はじ}めた{時代|じだい}。')
fix('s.tenn.1', explanation={
    'sv': 'Tenn är en mjuk metall som inte rostar. Om man blandar tenn med koppar får man brons. Förr gjorde man också tallrikar och ljusstakar av tenn.',
    'ja': '「tenn」は、さびないやわらかい{金属|きんぞく}です。スズを{銅|どう}と{混|ま}ぜると{青銅|せいどう}になります。{昔|むかし}は、スズで{皿|さら}や{燭台|しょくだい}なども{作|つく}りました。'})
fix('s.legering.1', examples=[
    {'sv': 'Brons är en legering av koppar och tenn.', 'ja': '{青銅|せいどう}は{銅|どう}とスズの{合金|ごうきん}です。'},
    {'sv': 'Om man blandar två metaller får man en legering.', 'ja': '{二|ふた}つの{金属|きんぞく}を{混|ま}ぜると、{合金|ごうきん}ができます。'}],
    explanation={'sv': 'En legering är en blandning av metaller. Man blandar metaller för att få bättre egenskaper, till exempel en metall som är hårdare eller som inte rostar. Brons är ett vanligt exempel på en legering.',
                 'ja': '「legering」は{金属|きんぞく}を{混|ま}ぜ{合|あ}わせたもの、つまり{合金|ごうきん}です。より{硬|かた}い{金属|きんぞく}やさびない{金属|きんぞく}など、よりよい{性質|せいしつ}を{得|え}るために{金属|きんぞく}を{混|ま}ぜます。{青銅|せいどう}は{合金|ごうきん}のよくある{例|れい}です。'})
fix('s.gjuta.2', examples=[
    {'sv': 'Han göt en ring av metall.', 'ja': '{彼|かれ}は{金属|きんぞく}で{輪|わ}を{鋳造|ちゅうぞう}しました。'},
    {'sv': 'Kyrkklockan göts av brons för flera hundra år sedan.', 'ja': 'その{教会|きょうかい}の{鐘|かね}は、{何百年|なんびゃくねん}も{前|まえ}に{青銅|せいどう}で{鋳造|ちゅうぞう}されました。'}],
    frame={'subject': 'Han', 'complement': 'en yxa'},
    explanation={'sv': 'Att gjuta metall betyder att man smälter metallen, häller den i en form och väntar tills den har blivit hård. Sedan tar man bort formen. På bronsåldern göt man yxor, knivar och andra föremål på det sättet. Verbet är starkt: gjuta, göt, gjutit.',
                 'ja': '{金属|きんぞく}を「gjuta」するとは、{金属|きんぞく}を{溶|と}かして{型|かた}に{流|なが}し{込|こ}み、{固|かた}まるまで{待|ま}つことです。そのあとで{型|かた}をはずします。{青銅器時代|せいどうきじだい}には、このようにして{斧|おの}やナイフなどを{作|つく}りました。{強変化動詞|きょうへんかどうし}で、gjuta – göt – gjutit と{変化|へんか}します。'})
fix('s.gjuta.3', defSv='Ge någon hopp eller kraft.', defJa='{人|ひと}に{希望|きぼう}や{力|ちから}を{与|あた}える。',
    examples=[{'sv': 'Hennes ord göt nytt hopp i gruppen.', 'ja': '{彼女|かのじょ}の{言葉|ことば}は、グループに{新|あら}たな{希望|きぼう}を{吹|ふ}きこみました。'}])

reading = ('Från sten till brons', [
 'På stenåldern gjorde människorna allt själva av det som fanns i naturen. Av ben gjorde de nålar, och med senor från djur kunde de sy kläder av skinn. En sena är ett starkt band i kroppen som håller fast en muskel vid ett ben.',
 'Man reste på sjöar och längs kusten i stockbåtar. En stockbåt gjorde man av en enda stor trädstam. Bönderna gjorde också lerkärl av lera som de brände i eld. I dem kunde de spara säd och laga mat.',
 'För ungefär 3 700 år sedan började bronsåldern i Norden. Brons är en legering, alltså en metall som man får när man blandar två metaller: koppar och tenn. Brons är hårdare än koppar, och den går att gjuta.',
 'Att gjuta betyder att man häller flytande metall i en form och låter den bli hård. Formen kallas gjutform och var gjord av sten eller lera. När bronsen hade blivit kall öppnade man gjutformen och tog ut en yxa, en kniv eller en nål.',
 'Man tog inte upp koppar eller tenn ur marken i Norden. Därför måste man köpa metallen från andra delar av Europa. Människorna betalade med andra varor, och handeln gav kontakter med folk långt bort.'],
 [ch('q1', 'detail', 'Vad använde man för att sy kläder på stenåldern?', ['Nålar av ben och senor från djur', 'Nålar av brons', 'Tenn och koppar', 'Lera och sten'],
     'Av ben gjorde de nålar, och med senor från djur kunde de sy kläder av skinn.', '{骨|ほね}で{針|はり}を{作|つく}り、{動物|どうぶつ}の{腱|けん}を{使|つか}って{毛皮|けがわ}の{服|ふく}を{縫|ぬ}いました。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Brons är en … av koppar och tenn.”', ['legering', 'gjutform', 'stockbåt', 'sena'],
     'Brons är en legering, alltså en metall som man får när man blandar två metaller: koppar och tenn.', '{金属|きんぞく}を{混|ま}ぜてできた{金属|きんぞく}は「legering（{合金|ごうきん}）」です。'),
  tf('q3', 'detail', 'En gjutform var gjord av trä.', False,
     'Formen kallas gjutform och var gjord av sten eller lera.', '{鋳型|いがた}は{石|いし}か{粘土|ねんど}で{作|つく}られていました。'),
  ch('q4', 'inference', 'Varför handlade människorna i Norden med andra delar av Europa?', ['De behövde koppar och tenn', 'De ville köpa stockbåtar', 'De behövde lera', 'De hade inga djur'],
     'Man tog inte upp koppar eller tenn ur marken i Norden.', '{北欧|ほくおう}では{銅|どう}もスズも{地面|じめん}から{取|と}り{出|だ}していなかったので、ほかの{地域|ちいき}から{買|か}う{必要|ひつよう}がありました。'),
  tf('q5', 'inference', 'En yxa av brons var hårdare än en yxa av koppar.', True,
     'Brons är hårdare än koppar, och den går att gjuta.', '{青銅|せいどう}は{銅|どう}より{硬|かた}く、{鋳造|ちゅうぞう}することもできます。')])
conv = ('Ni pratar om hur nya material förändrade människornas liv.',
 ['Vilken var den viktigaste uppfinningen på stenåldern eller bronsåldern, tycker du?', 'Vilka saker hemma hos dig är gjorda av metall, och vilka av lera?',
  'Har du sett en stockbåt eller gamla lerkärl på ett museum?', 'Vilket nytt material har förändrat livet i vår tid?'])
gk(39, 'fran-sten-till-brons', 'Från sten till brons', '{石|いし}から{青銅|せいどう}へ',
   'Lär dig hur människorna i Norden gjorde kläder, båtar och kärl på stenåldern, och hur de på bronsåldern började göra föremål av metall.',
   '{北欧|ほくおう}の{人々|ひとびと}が{石器時代|せっきじだい}にどのように{服|ふく}や{舟|ふね}、{器|うつわ}を{作|つく}り、{青銅器時代|せいどうきじだい}にどのように{金属|きんぞく}で{物|もの}を{作|つく}り{始|はじ}めたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'förhistoria', 'bronsåldern'],
   factSources=[('Bronsåldern i Norden varade från omkring 1700 f.Kr. till omkring 500 f.Kr.', 'Nationalencyklopedin, ”bronsålder”', 'aldrig'),
                ('Brons är en legering av koppar och tenn; metallen till bronsålderns föremål i Norden fördes in genom handel från andra delar av Europa.', 'Statens historiska museer (historiska.se), ”Bronsåldern”', 'aldrig')])

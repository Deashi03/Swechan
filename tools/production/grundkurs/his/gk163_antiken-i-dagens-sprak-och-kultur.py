import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "gud" lärs ut först senare på vägen (gudom är känt); "modig", "nordisk", "hjälte", "öde" och "program" är inte heller kända.
fix('s.myt.2', defSv='En gammal berättelse om gudomar och starka människor, som ofta förklarar hur världen och människorna blev till.',
    defJa='{神々|かみがみ}や{力|ちから}の{強|つよ}い{人間|にんげん}についての{古|ふる}い{物語|ものがたり}。{世界|せかい}や{人間|にんげん}がどのように{生|う}まれたかを{説明|せつめい}することが{多|おお}い。',
    examples=[{'sv': 'Barnen läste grekiska myter om de gamla gudomarna.', 'ja': '{子|こ}どもたちは、{昔|むかし}の{神々|かみがみ}についてのギリシャ{神話|しんわ}を{読|よ}みました。'}],
    explanation={'sv': 'En myt är en gammal berättelse som folk har berättat i hundratals eller tusentals år. Den handlar ofta om gudomar, monster och starka människor, och den kan förklara varför det regnar eller varför människor dör. Alla folk har myter, till exempel de grekiska och de japanska myterna och de gamla myterna från Norden.',
                 'ja': '{神話|しんわ}は、{何百年|なんびゃくねん}、{何千年|なんぜんねん}も{語|かた}り{継|つ}がれてきた{古|ふる}い{物語|ものがたり}です。{神々|かみがみ}や{怪物|かいぶつ}や{力|ちから}の{強|つよ}い{人間|にんげん}が{登場|とうじょう}することが{多|おお}く、なぜ{雨|あめ}が{降|ふ}るのか、なぜ{人|ひと}は{死|し}ぬのかを{説明|せつめい}することもあります。ギリシャ{神話|しんわ}、{日本|にほん}の{神話|しんわ}、{北欧|ほくおう}の{古|ふる}い{神話|しんわ}のように、どの{民族|みんぞく}にも{神話|しんわ}があります。'})
fix('s.mytologi.1', examples=[
    {'sv': 'I den grekiska mytologin är Zeus den högsta gudomen.', 'ja': 'ギリシャ{神話|しんわ}では、ゼウスが{最高|さいこう}の{神|かみ}です。'},
    {'sv': 'Tor och Oden är gudomar i mytologin från Norden.', 'ja': 'トールとオーディンは{北欧神話|ほくおうしんわ}の{神|かみ}です。'}],
    explanation={'sv': 'Mytologi betyder alla myter som hör till ett folk eller en religion, till exempel den grekiska eller den japanska mytologin. Ordet kan också betyda läran om myter, alltså när man studerar dem.',
                 'ja': '「mytologi」は、ある{民族|みんぞく}や{宗教|しゅうきょう}に{属|ぞく}するすべての{神話|しんわ}のことで、たとえばギリシャ{神話|しんわ}や{日本|にほん}の{神話|しんわ}があります。{神話|しんわ}を{研究|けんきゅう}すること、つまり{神話学|しんわがく}という{意味|いみ}もあります。'})
fix('s.tragedi.1', explanation={'sv': 'Tragedin är en form av teater som grekerna skapade i Aten. I en tragedi försöker huvudpersonen ändra något som inte går att ändra, och därför slutar det illa. I dag använder man också ordet om en stor olycka, till exempel i nyheter: olyckan var en tragedi för hela byn.',
    'ja': '「tragedi（{悲劇|ひげき}）」は、ギリシャ{人|じん}がアテネで{生|う}み{出|だ}した{演劇|えんげき}の{形式|けいしき}です。{悲劇|ひげき}では、{主人公|しゅじんこう}が{変|か}えられないものを{変|か}えようとし、そのために{不幸|ふこう}な{結末|けつまつ}になります。{今|いま}では、ニュースで「その{事故|じこ}は{村|むら}{全体|ぜんたい}にとって{悲劇|ひげき}だった」のように、{大|おお}きな{不幸|ふこう}についても{使|つか}います。'})
fix('s.arkitektur.2', defSv='Hur ett datorsystem eller en app är byggd: vilka delar den har och hur de hänger ihop.',
    defJa='コンピューターのシステムやアプリがどのように{作|つく}られているか。どんな{部分|ぶぶん}があり、それらがどうつながっているか。')

fix('s.latin.1', usageNote={
 'sv': 'I dag talar ingen latin som modersmål, men språket lever kvar i spanska och många andra språk i Europa.',
 'ja': '{今|いま}ではラテン{語|ご}を{母語|ぼご}として{話|はな}す{人|ひと}はいませんが、スペイン{語|ご}などヨーロッパの{多|おお}くの{言語|げんご}の{中|なか}に{生|い}き{続|つづ}けています。'})
fix('s.lånord.1', examples=[
 {'sv': 'Ordet fönster är ett lånord från latin.', 'ja': '「fönster（{窓|まど}）」はラテン{語|ご}からの{外来語|がいらいご}です。'},
 {'sv': 'Många lånord i svenskan kommer från engelska.', 'ja': 'スウェーデン{語|ご}の{外来語|がいらいご}の{多|おお}くは{英語|えいご}から{来|き}ています。'}])
fix('s.lånord.1', explanation={
 'sv': 'Alla språk har lånord. Svenskan har lånat många ord från latin, engelska och flera andra språk. Japanska har också många lånord, till exempel från kinesiska och engelska. Ibland ändras uttalet eller hur man skriver ordet när det kommer in i det nya språket.',
 'ja': 'どの{言語|げんご}にも{外来語|がいらいご}があります。スウェーデン{語|ご}は、ラテン{語|ご}、{英語|えいご}をはじめ、{多|おお}くの{言語|げんご}から{多|おお}くの{言葉|ことば}を{借|か}りてきました。{日本語|にほんご}にも、{中国語|ちゅうごくご}や{英語|えいご}などから{来|き}た{言葉|ことば}がたくさんあります。{新|あたら}しい{言語|げんご}に{入|はい}るとき、{発音|はつおん}やつづりが{変|か}わることもあります。'})
reading = ('Antiken i dagens språk och kultur', [
 'Antiken tog slut för länge sedan, men mycket från den finns kvar runt omkring oss. Vi möter den i matematiken, i teatern, i språket och i husen.',
 'Grekerna var duktiga på matematik. En grekisk matematiker skrev för mer än 2 000 år sedan en stor bok om geometri, alltså om linjer, vinklar och former. Hans regler lär man sig fortfarande i skolan.',
 'Grekerna skapade också teatern. En tragedi har ett sorgligt slut, medan en komedi är rolig och slutar lyckligt. Många tragedier byggde på myter, alltså gamla berättelser om gudomar och starka människor. Alla dessa berättelser tillsammans kallas den grekiska mytologin.',
 'Romarnas språk var latin. Länge var latin språket för kyrkan och vetenskapen i Europa. Svenskan har många lånord från latin, till exempel fönster, skola och vin. Vårt alfabet kommer också från romarna, och deras bokstäver byggde i sin tur på grekiska bokstäver.',
 'Antikens arkitektur har också levt vidare. Grekerna och romarna byggde tempel med höga pelare av sten. Många banker, museer och parlament i Europa och USA har liknande pelare i dag.'],
 [ch('q1', 'detail', 'Vad handlar geometri om, enligt texten?', ['Linjer, vinklar och former', 'Gamla berättelser', 'Ord från andra språk', 'Hur man bygger tempel'],
     'En grekisk matematiker skrev för mer än 2 000 år sedan en stor bok om geometri, alltså om linjer, vinklar och former.', '{幾何学|きかがく}は{線|せん}、{角|かく}、{形|かたち}を{扱|あつか}う{数学|すうがく}の{分野|ぶんや}です。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Alla skrattade, och allt slutade lyckligt. Det var en …”', ['komedi', 'tragedi', 'myt', 'pelare'],
     'En tragedi har ett sorgligt slut, medan en komedi är rolig och slutar lyckligt.', '{面白|おもしろ}くて{幸|しあわ}せに{終|お}わる{劇|げき}は「komedi（{喜劇|きげき}）」です。'),
  tf('q3', 'detail', 'Ordet fönster är ett lånord från latin.', True,
     'Svenskan har många lånord från latin, till exempel fönster, skola och vin.', 'スウェーデン{語|ご}には、fönster（{窓|まど}）、skola（{学校|がっこう}）、vin（ワイン）など、ラテン{語|ご}からの{外来語|がいらいご}がたくさんあります。'),
  tf('q4', 'inference', 'Latin var bara viktigt i det gamla Rom.', False,
     'Länge var latin språket för kyrkan och vetenskapen i Europa.', 'ラテン{語|ご}は{長|なが}い{間|あいだ}、ヨーロッパの{教会|きょうかい}と{学問|がくもん}の{言葉|ことば}でした。'),
  ch('q5', 'inference', 'Varför har många banker och museer höga pelare i dag?', ['De bygger på idéer från antikens tempel', 'Pelarna gör huset varmare', 'Det är en regel i latin', 'Det står i en myt'],
     'Många banker, museer och parlament i Europa och USA har liknande pelare i dag.', '{古代|こだい}の{神殿|しんでん}の{建築|けんちく}は{今|いま}も{生|い}きていて、{多|おお}くの{銀行|ぎんこう}や{博物館|はくぶつかん}に{似|に}た{柱|はしら}があります。')])
conv = ('Ni letar efter spår av antiken i er egen vardag.',
 ['Vilka lånord från latin eller grekiska känner du till på svenska eller japanska?', 'Har du sett en byggnad med höga pelare? Var?',
  'Tycker du mer om en tragedi eller en komedi? Varför?', 'Vilken myt från Japan skulle du vilja berätta för en svensk?'])
gk(163, 'antiken-i-dagens-sprak-och-kultur', 'Antiken i dagens språk och kultur', '{今日|こんにち}の{言葉|ことば}と{文化|ぶんか}に{残|のこ}る{古代|こだい}',
   'Lär dig vad vi har kvar från antiken i dag: grekisk matematik och teater, myterna, latinet i svenskan och antika byggnader som förebild.',
   '{今日|こんにち}まで{残|のこ}る{古代|こだい}の{遺産|いさん}について{学|まな}びます。ギリシャの{数学|すうがく}と{演劇|えんげき}、{神話|しんわ}、スウェーデン{語|ご}の{中|なか}のラテン{語|ご}、そしてお{手本|てほん}となった{古代|こだい}の{建物|たてもの}です。',
   'B2', reading, conv, tags=['historia', 'antiken', 'språk', 'kultur'],
   factSources=[('Euklides skrev Elementa om geometri omkring 300 f.Kr.', 'Nationalencyklopedin, ”Euklides”', 'aldrig'),
                ('Det latinska alfabetet bygger (via etruskerna) på det grekiska alfabetet.', 'Nationalencyklopedin, ”latinska alfabetet”', 'aldrig'),
                ('Fönster, skola och vin är lånord från latin.', 'Svensk etymologisk ordbok (Hellquist)', 'aldrig')])

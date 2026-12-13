import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.tillgänglighet.1', examples=[
    {'sv': 'Regionen arbetar för bättre tillgänglighet på hållplatserna.', 'ja': 'レギオンは、{停留所|ていりゅうじょ}をもっと{利用|りよう}しやすくするために{取|と}り{組|く}んでいます。'},
    {'sv': 'Det nya huset är byggt med tanke på tillgänglighet, med hissar och ramper.', 'ja': '{新|あたら}しい{建物|たてもの}は、エレベーターやスロープがあり、{利用|りよう}しやすさを{考|かんが}えて{作|つく}られています。'}])
fix('s.tillgänglighet.1', explanation={
    'sv': 'Tillgänglighet är ett vanligt ord i samhället. Det handlar om att bussar, hus och webbplatser ska fungera för alla, till exempel med hissar, ljud vid hållplatserna och text som är lätt att läsa. Motsatsen är att något är svårt att nå eller använda för en del människor.',
    'ja': '「tillgänglighet」は{社会|しゃかい}でよく{使|つか}われる{言葉|ことば}です。バス、{建物|たてもの}、ウェブサイトが{誰|だれ}にとっても{使|つか}えるようにすることで、たとえばエレベーター、{停留所|ていりゅうじょ}での{音声案内|おんせいあんない}、{読|よ}みやすい{文|ぶん}などがあります。その{反対|はんたい}は、{一部|いちぶ}の{人|ひと}にとって{何|なに}かが{利用|りよう}しにくい{状態|じょうたい}です。'})
fix('s.tillgänglig.1', examples=[
    {'sv': 'Handläggaren är tillgänglig på telefon varje förmiddag.', 'ja': '{担当者|たんとうしゃ}は{毎日|まいにち}{午前中|ごぜんちゅう}、{電話|でんわ}で{連絡|れんらく}がとれます。'},
    {'sv': 'Huset är tillgängligt för personer som använder rullstol.', 'ja': 'その{建物|たてもの}は{車|くるま}いすの{人|ひと}も{利用|りよう}できます。'}],
    explanation={
    'sv': 'Tillgänglig betyder att något eller någon går att nå. En myndighet ska vara tillgänglig för människor, till exempel genom telefontider, mejl och öppettider. Ordet används också om byggnader och webbplatser som alla kan använda, även personer som har svårt att se, höra eller gå.',
    'ja': '「tillgänglig」は、{何|なに}かやだれかに{手|て}が{届|とど}く、{連絡|れんらく}できるという{意味|いみ}です。{役所|やくしょ}は、{電話|でんわ}の{受付時間|うけつけじかん}、メール、{開庁時間|かいちょうじかん}などによって、{人|ひと}びとが{利用|りよう}できるようにしなければなりません。{見|み}ることや{聞|き}くこと、{歩|ある}くことが{難|むずか}しい{人|ひと}を{含|ふく}めてだれでも{使|つか}える{建物|たてもの}やウェブサイトについても{使|つか}います。'})
fix('s.funktionsnedsättning.1', usageNote={
    'sv': 'Funktionsnedsättning säger vad man har svårt med, till exempel att minnas eller gå. En sjukdom är något annat, men en sjukdom kan ge en funktionsnedsättning.',
    'ja': '「funktionsnedsättning」は、{記憶|きおく}することや{歩|ある}くことなど、{何|なに}が{難|むずか}しいかを{表|あらわ}します。{病気|びょうき}とは{別|べつ}のものですが、{病気|びょうき}によって{障害|しょうがい}が{生|しょう}じることがあります。'})
fix('s.synnedsättning.1', explanation={
    'sv': 'Synnedsättning är ett brett ord: det gäller både den som ser lite och den som inte ser alls. Man säger hellre ”en person med synnedsättning” än att man bara talar om sjukdomen. Den som har svårt att skilja rött från grönt ser färger på ett annat sätt, men har oftast ingen synnedsättning.',
    'ja': '「synnedsättning」は{幅|はば}の{広|ひろ}い{言葉|ことば}で、{少|すこ}ししか{見|み}えない{人|ひと}にも、まったく{見|み}えない{人|ひと}にも{使|つか}います。{障害|しょうがい}だけを{話題|わだい}にするより、「en person med synnedsättning（{視覚障害|しかくしょうがい}のある{人|ひと}）」という{言|い}い{方|かた}が{好|この}まれます。{赤|あか}と{緑|みどり}の{区別|くべつ}がつきにくい{人|ひと}は{色|いろ}の{見|み}え{方|かた}が{違|ちが}いますが、たいてい{視覚障害|しかくしょうがい}はありません。'})
fix('s.hjälpmedel.1', defSv='En sak som gör det lättare för den som är gammal eller sjuk att klara vardagen, till exempel en rullstol.',
    defJa='{高齢|こうれい}の{人|ひと}や{病気|びょうき}の{人|ひと}が{日常生活|にちじょうせいかつ}を{楽|らく}に{送|おく}れるようにする{道具|どうぐ}。たとえば{車|くるま}いす。',
    examples=[{'sv': 'I badrummet har hon flera hjälpmedel, till exempel en stol i duschen.', 'ja': 'バスルームには、シャワー{用|よう}のいすなど、いくつかの{福祉用具|ふくしようぐ}があります。'},
              {'sv': 'Kommunen lånade ut ett hjälpmedel så att han kunde sitta i duschen.', 'ja': '{市|し}はシャワーで{座|すわ}れるように{補助具|ほじょぐ}を{貸|か}してくれました。'}],
    explanation={
    'sv': 'Hjälpmedel kan vara allt från en rullstol till en sked med tjockt handtag eller en stol i duschen. Många hjälpmedel kan man låna från kommunen. De gör att människor kan klara mer själva och känna sig trygga hemma.',
    'ja': '「hjälpmedel（{補助具|ほじょぐ}）」には、{車|くるま}いすから、{柄|え}の{太|ふと}いスプーンやシャワー{用|よう}のいすまで、いろいろなものがあります。{多|おお}くは{市|し}から{借|か}りることができます。これによって、{自分|じぶん}でできることが{増|ふ}え、{家|いえ}でも{安全|あんぜん}に{過|す}ごせるようになります。'})
fix('s.skärmläsare.1', defSv='En app som läser upp texten på skärmen, så att personer som inte ser kan använda datorn eller mobilen.',
    defJa='{画面|がめん}の{文字|もじ}を{読|よ}み{上|あ}げて、{目|め}の{見|み}えない{人|ひと}がパソコンやスマホを{使|つか}えるようにするアプリ。')
fix('s.alternativtext.1', explanation={
    'sv': 'En alternativtext står i ett attribut i bildens tagg och syns inte på sidan. Den ska säga vad bilden visar och varför den finns där, till exempel ”Kaféets bord ute i solen”. En bild som bara är till för att vara snygg kan ha en tom alternativtext.',
    'ja': '{代替|だいたい}テキストは{画像|がぞう}のタグの{属性|ぞくせい}に{書|か}かれ、ページには{表示|ひょうじ}されません。「{日|ひ}の{当|あ}たるカフェの{外|そと}の{席|せき}」のように、{画像|がぞう}に{何|なに}が{写|うつ}っているか、なぜそこにあるかを{書|か}きます。{飾|かざ}りのためだけの{画像|がぞう}なら、{代替|だいたい}テキストは{空|から}でもかまいません。'})

reading = ('En webb för alla', [
 'Tillgänglighet betyder att alla kan använda något, också den som har svårt att se, höra eller gå. För ett hus kan det handla om hissar och breda dörrar. För en webbplats handlar det om att sidorna ska gå att läsa och använda för alla, även personer med en funktionsnedsättning.',
 'En person med synnedsättning ser dåligt eller inte alls. Många använder då ett hjälpmedel som kallas skärmläsare. Det är en app som läser upp texten på sidan med en röst. En skärmläsare kan inte se bilder. Därför ska varje viktig bild ha en alternativtext, en kort text som säger vad bilden visar.',
 'Färgerna är också viktiga. Ljusgrå text på vit bakgrund är svår att läsa för många, särskilt för äldre personer. Det behövs en stark kontrast mellan texten och bakgrunden, till exempel svart text på vitt. Den som är färgblind har ofta svårt att skilja rött från grönt. Därför ska ett fel i ett formulär inte bara visas med röd färg, utan också med text.',
 'Alla använder inte en mus. En del navigerar på sidan bara med tangentbordet, och andra med rösten. Därför ska man kunna nå varje knapp och varje länk utan mus, och rubrikerna ska ligga i en tydlig ordning.',
 'En tillgänglig webbplats är bra för fler än man tror. Den som läser i mobilen i starkt solljus blir också hjälpt av en stark kontrast.'],
 [ch('q1', 'detail', 'Vad gör en skärmläsare?', ['Läser upp texten på sidan', 'Gör bilderna större', 'Byter färg på sidan', 'Skriver alternativtexter'],
     'Det är en app som läser upp texten på sidan med en röst.', 'スクリーンリーダーは、ページの{文字|もじ}を{音声|おんせい}で{読|よ}み{上|あ}げるアプリです。'),
  tf('q2', 'detail', 'Ljusgrå text på vit bakgrund ger en stark kontrast.', False,
     'Ljusgrå text på vit bakgrund är svår att läsa för många, särskilt för äldre personer.', '{白|しろ}い{背景|はいけい}に{薄|うす}い{灰色|はいいろ}の{文字|もじ}は、コントラストが{弱|よわ}く、{読|よ}みにくいです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Han … på sidan med tangentbordet i stället för med musen.”', ['navigerar', 'kontrasterar', 'zoomar', 'centrerar'],
     'En del navigerar på sidan bara med tangentbordet, och andra med rösten.', 'キーボードだけでページの{中|なか}を{移動|いどう}する{人|ひと}もいます。'),
  tf('q4', 'inference', 'Om ett fel i ett formulär bara visas med röd färg kan en person som är färgblind missa det.', True,
     'Den som är färgblind har ofta svårt att skilja rött från grönt.', '{色覚異常|しきかくいじょう}の{人|ひと}は{赤|あか}と{緑|みどり}の{区別|くべつ}がつきにくいので、{赤|あか}い{色|いろ}だけでは{間違|まちが}いに{気|き}づかないことがあります。'),
  ch('q5', 'inference', 'Varför ska en viktig bild ha en alternativtext?', ['En skärmläsare kan inte se bilder', 'Bilden blir snyggare', 'Sidan får bättre kontrast', 'Musen fungerar bättre'],
     'En skärmläsare kan inte se bilder.', 'スクリーンリーダーは{画像|がぞう}を{見|み}ることができないので、{代替|だいたい}テキストで{内容|ないよう}を{伝|つた}えます。')])
conv = ('Ni pratar om hur webbplatser och appar kan fungera för alla.',
 ['Har du använt en skärmläsare eller låtit telefonen läsa upp en text? Hur var det?', 'Vilka webbplatser tycker du är svåra att läsa? Varför?',
  'Vad gör man i Japan för att hus och stationer ska vara tillgängliga?', 'Vem har nytta av en tillgänglig webbplats, förutom personer med funktionsnedsättning?'])
gk(160, 'webbtillganglighet', 'Webbtillgänglighet', 'ウェブアクセシビリティ',
   'Lär dig förklara vad som gör en webbplats lätt att använda för alla, också för personer som ser dåligt eller inte använder en mus.',
   '{目|め}がよく{見|み}えない{人|ひと}やマウスを{使|つか}わない{人|ひと}も{含|ふく}めて、{誰|だれ}にとっても{使|つか}いやすいウェブサイトの{条件|じょうけん}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['webb', 'tillgänglighet', 'teknik'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.föråldrad.1', examples=[
    {'sv': 'Soldater till häst var föråldrade redan 1914.', 'ja': '{馬|うま}に{乗|の}った{兵士|へいし}は、1914{年|ねん}にはすでに{時代遅|じだいおく}れでした。'},
    {'sv': 'Fabriken hade föråldrade maskiner som ofta gick sönder.', 'ja': 'その{工場|こうじょう}の{機械|きかい}は{古|ふる}く、よく{故障|こしょう}しました。'}],
    explanation={'sv': 'Föråldrad betyder att något har blivit för gammalt för sin tid. Det kan gälla vapen, maskiner, metoder eller idéer. En föråldrad dator fungerar kanske fortfarande, men den är mycket sämre än de nya. Ordet är lite formellt; i vardagen säger man också gammaldags.',
                 'ja': '「föråldrad」は、{何|なに}かがその{時代|じだい}にとって{古|ふる}くなりすぎたという{意味|いみ}です。{武器|ぶき}、{機械|きかい}、{方法|ほうほう}、{考|かんが}え{方|かた}などに{使|つか}います。{時代遅|じだいおく}れのパソコンはまだ{動|うご}くかもしれませんが、{新|あたら}しいものよりずっと{性能|せいのう}が{劣|おと}ります。{少|すこ}しかたい{言葉|ことば}で、ふだんは「gammaldags（{古|ふる}くさい）」とも{言|い}います。'})
fix('s.tryckfrihetsmål.1', defSv='Ett mål i domstol där man prövar om en tryckt text är ett brott.',
    defJa='{印刷物|いんさつぶつ}の{内容|ないよう}が{犯罪|はんざい}にあたるかどうかを{裁判所|さいばんしょ}が{判断|はんだん}する{裁判|さいばん}。',
    examples=[{'sv': 'I ett tryckfrihetsmål är det vanliga människor som bestämmer om texten är ett brott.', 'ja': '{出版|しゅっぱん}の{自由|じゆう}に{関|かん}する{裁判|さいばん}では、{文章|ぶんしょう}が{犯罪|はんざい}かどうかを{一般|いっぱん}の{人々|ひとびと}が{決|き}めます。'},
              {'sv': 'Tryckfrihetsmålet tog två dagar.', 'ja': 'その{出版|しゅっぱん}の{自由|じゆう}に{関|かん}する{裁判|さいばん}は、{二日間|ふつかかん}かかりました。'}],
    explanation={'sv': 'Tryckfrihetsmål är ovanliga, och varje år blir det bara några få. Målet prövas i en vanlig domstol, men där sitter också en grupp vanliga människor som bestämmer om texten är brottslig. Det är bara i mål om tryckfrihet och yttrandefrihet som svenska domstolar arbetar på det sättet.',
                 'ja': '{出版|しゅっぱん}の{自由|じゆう}に{関|かん}する{裁判|さいばん}は{珍|めずら}しく、{毎年|まいとし}ほんの{数件|すうけん}しかありません。ふつうの{裁判所|さいばんしょ}で{審理|しんり}されますが、そこには{文章|ぶんしょう}が{犯罪|はんざい}にあたるかどうかを{決|き}める{一般|いっぱん}の{人々|ひとびと}（{陪審|ばいしん}）もいます。スウェーデンの{裁判所|さいばんしょ}がこのような{形|かたち}をとるのは、{出版|しゅっぱん}の{自由|じゆう}と{表現|ひょうげん}の{自由|じゆう}に{関|かん}する{裁判|さいばん}だけです。'})
fix('s.utgivningsbevis.1', examples=[
    {'sv': 'Webbplatsen har fått ett utgivningsbevis.', 'ja': 'そのウェブサイトは{発行証明書|はっこうしょうめいしょ}を{取得|しゅとく}しました。'},
    {'sv': 'En webbplats med utgivningsbevis måste ha en person som har ansvaret för allt som står där.', 'ja': '{発行証明書|はっこうしょうめいしょ}のあるウェブサイトには、{載|の}っている{内容|ないよう}すべてに{責任|せきにん}を{持|も}つ{人|ひと}がいなければなりません。'}],
    explanation={'sv': 'Tidningar, radio och tv skyddas automatiskt av grundlagarna. Den som har en egen webbplats kan söka ett utgivningsbevis hos en statlig myndighet. Då måste en person ha ansvaret för det som står på webbplatsen, men den får också samma skydd som en tidning.',
                 'ja': '{新聞|しんぶん}、ラジオ、テレビは{自動的|じどうてき}に{基本法|きほんほう}で{守|まも}られています。{自分|じぶん}のウェブサイトを{持|も}つ{人|ひと}は、{国|くに}の{機関|きかん}に{発行証明書|はっこうしょうめいしょ}を{申請|しんせい}できます。そうすると、サイトの{内容|ないよう}に{責任|せきにん}を{持|も}つ{人|ひと}が{必要|ひつよう}になりますが、{新聞|しんぶん}と{同|おな}じ{保護|ほご}も{受|う}けられます。'})
fix('s.upphovsrättsskyddad.1', defSv='Som skyddas av lagen, så att det inte får användas utan lov från den som har skapat det.',
    defJa='{法律|ほうりつ}で{守|まも}られていて、{作|つく}った{人|ひと}の{許可|きょか}なしには{使|つか}えない。')
fix('s.intrång.1', explanation={
    'sv': 'Man säger att någon gör intrång i någons rätt, i någons integritet eller på någons mark. Den som använder en bild eller en text utan lov kan behöva betala ersättning, och i allvarliga fall kan det bli straff.',
    'ja': '「intrång」は、{人|ひと}の{権利|けんり}、プライバシー、{土地|とち}などについて{使|つか}います。{写真|しゃしん}や{文章|ぶんしょう}を{許可|きょか}なしに{使|つか}った{人|ひと}は{賠償|ばいしょう}を{払|はら}わなければならないことがあり、{重|おも}い{場合|ばあい}には{罰|ばつ}を{受|う}けることもあります。'})
fix('s.piratkopiera.1', explanation={
    'sv': 'Att piratkopiera betyder att man gör kopior som inte är tillåtna, ofta för att sprida dem gratis på nätet eller sälja dem billigt. Det är ett intrång i den rätt som den som har skapat verket har. Substantivet är piratkopia.',
    'ja': '「piratkopiera」は、{許可|きょか}されていないコピーを{作|つく}ることで、ネットで{無料|むりょう}で{広|ひろ}めたり、{安|やす}く{売|う}ったりするためによく{行|おこな}われます。{作品|さくひん}を{作|つく}った{人|ひと}が{持|も}つ{権利|けんり}の{侵害|しんがい}です。{名詞|めいし}は「piratkopia（{海賊版|かいぞくばん}）」です。'})

reading = ('Text, bild och rättigheter', [
 'När studenter startar en egen tidning på nätet måste de tänka på mer än innehållet. Den som skriver en text, tar ett foto eller gör en låt är verkets upphovsperson. Verket är upphovsrättsskyddat från början, även om ingen skriver det någonstans. Att det är lätt att spara en bild från nätet betyder alltså inte att man får använda den.',
 'Om tidningen behöver bilder kan den köpa rätten att använda dem från en bildbyrå. Där får fotografen en del av pengarna. Att använda en bild utan lov är ett intrång i fotografens rätt, och tidningen kan få betala ersättning. Samma sak gäller den som piratkopierar filmer eller musik och sprider dem på nätet.',
 'En webbtidning kan också söka ett utgivningsbevis hos en statlig myndighet. Då skyddas den av grundlagen på samma sätt som en tryckt tidning. Om någon tycker att en text är ett brott, kan det bli ett tryckfrihetsmål. I ett sådant mål är det en grupp vanliga människor som bestämmer om texten är brottslig. Sådana mål är ovanliga.',
 'Även språket är viktigt. Den som skriver ska stava rätt, men reglerna ändras med tiden. Före 1906 skrev man till exempel ord som vad och gott med fler bokstäver än i dag. Det sättet att stava är i dag föråldrat.',
 'När tidningen gör ljud eller film märks det att svenska uttalas olika i olika delar av landet. En reporter från Skåne skorrar ofta på r, medan en reporter från Stockholm säger r med tungspetsen. Båda uttalen är lika rätt.',
 ], [
  ch('q1', 'detail', 'När blir ett foto upphovsrättsskyddat, enligt texten?', ['Från början', 'När det läggs ut på nätet', 'När någon köper det', 'När fotografen skriver sitt namn under'],
     'Verket är upphovsrättsskyddat från början, även om ingen skriver det någonstans.', '{作品|さくひん}は、どこにも{書|か}いていなくても、{作|つく}られたときから{著作権|ちょさくけん}で{保護|ほご}されています。'),
  ch('q2', 'usage', 'Varför vänder sig en tidning till en bildbyrå?', ['För att köpa rätten att använda bilder', 'För att sälja sina egna texter', 'För att få ett utgivningsbevis', 'För att lära sig stava'],
     'Om tidningen behöver bilder kan den köpa rätten att använda dem från en bildbyrå.', '{写真|しゃしん}を{使|つか}う{権利|けんり}を{買|か}うためです。'),
  tf('q3', 'inference', 'En tidning som använder en bild utan lov kan få betala pengar till fotografen.', True,
     'Att använda en bild utan lov är ett intrång i fotografens rätt, och tidningen kan få betala ersättning.', '{許可|きょか}なしに{写真|しゃしん}を{使|つか}うのは{権利|けんり}の{侵害|しんがい}なので、{賠償|ばいしょう}を{払|はら}うことになるかもしれません。'),
  ch('q4', 'detail', 'Vem bestämmer i ett tryckfrihetsmål om en text är brottslig?', ['En grupp vanliga människor', 'Tidningens redaktör', 'Fotografen', 'En statlig myndighet'],
     'I ett sådant mål är det en grupp vanliga människor som bestämmer om texten är brottslig.', '{一般|いっぱん}の{人々|ひとびと}のグループ（{陪審|ばいしん}）が{判断|はんだん}します。'),
  tf('q5', 'detail', 'Texten säger att det är fel att skorra på r.', False,
     'Båda uttalen är lika rätt.', 'どちらの{発音|はつおん}も{同|おな}じように{正|ただ}しいと{書|か}かれています。'),
 ])
conv = ('Ni pratar om att använda andras texter, bilder och musik och om hur språket skiljer sig åt.',
 ['Har du använt en bild från nätet utan att tänka på vem som har tagit den?', 'Vad tycker du om att piratkopiera filmer och musik?', 'Finns det ord på japanska som man stavade annorlunda förr?', 'Vilka uttal av svenska tycker du är svårast att förstå?'])
fd(4, 'text-bild-och-rattigheter', 'Text, bild och rättigheter', '{文章|ぶんしょう}・{写真|しゃしん}と{権利|けんり}',
   'Lär dig förklara vem som har rätt till en text eller en bild, hur en webbtidning skyddas av lagen och hur stavning och uttal varierar.',
   '{文章|ぶんしょう}や{写真|しゃしん}の{権利|けんり}を{誰|だれ}が{持|も}つか、ウェブ{新聞|しんぶん}が{法律|ほうりつ}でどう{守|まも}られるか、そしてつづりや{発音|はつおん}がどう{変|か}わるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['medier', 'juridik', 'språk'])

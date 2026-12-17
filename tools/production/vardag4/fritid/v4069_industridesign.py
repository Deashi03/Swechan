import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.produktutveckling.1', explanation={
    'sv': 'Produktutveckling är hela vägen från idé till färdig produkt: man ritar enkla bilder, bygger prototyper, testar, ändrar och testar igen. Ofta arbetar konstruktörer och säljare tillsammans. Ordet används också i nyheter om företag som satsar pengar på nya produkter.',
    'ja': '{製品開発|せいひんかいはつ}とは、アイデアから{完成品|かんせいひん}までのすべての{道|みち}のりです。{簡単|かんたん}な{絵|え}を{描|か}き、{試作品|しさくひん}を{作|つく}り、テストし、{変更|へんこう}して、またテストします。{設計者|せっけいしゃ}と{営業|えいぎょう}の{人|ひと}が{一緒|いっしょ}に{働|はたら}くことがよくあります。{新|あたら}しい{製品|せいひん}にお{金|かね}をかける{会社|かいしゃ}についてのニュースでも{使|つか}われます。'})
reading = ('En vattenkokare för alla', [
 'Yuki har studerat industridesign i Göteborg och har fått sitt första jobb som formgivare på ett företag som gör köksredskap. Hennes första uppgift är att formge en ny vattenkokare.',
 'Först ritar hon många enkla bilder på papper. Sedan bygger hon en modell i papp och en prototyp i plast. Tillsammans med en ingenjör konstruerar hon tekniken inuti. Produktutvecklingen tar nästan ett år.',
 'Företaget gör ett användartest med tjugo personer. Det visar att handtaget är för smalt för äldre händer och att reglaget är svårt att se. När Yuki tittar på bilderna i gråskala ser hon att reglaget nästan inte syns. Hon ger det en mörkare färg och gör handtaget tjockare och mer ergonomiskt. Nu är vattenkokaren mycket mer användarvänlig.',
 'Kokaren är av rostfritt stål och slitstark plast, så att den ska hålla länge. Yuki ger den samma runda formspråk som företagets andra produkter. – Den ser verkligen ut att höra till familjen, säger chefen.',
 'Till slut börjar en fabrik massproducera vattenkokaren. Företaget söker patent på det nya locket. När Yuki ser sin kokare i en affär första gången blir hon väldigt stolt.'],
 [ch('q1', 'detail', 'Vad är Yukis första uppgift?', ['Att formge en vattenkokare', 'Att sälja köksredskap', 'Att bygga en fabrik', 'Att testa bilar'],
     'Hennes första uppgift är att formge en ny vattenkokare.', '{最初|さいしょ}の{仕事|しごと}は{電気|でんき}ケトルのデザインです。'),
  ch('q2', 'detail', 'Varför ändrar Yuki handtaget?', ['Det var för smalt för äldre händer', 'Det var för dyrt', 'Det gick sönder i fabriken', 'Chefen tyckte att det var fult'],
     'Det visar att handtaget är för smalt för äldre händer och att reglaget är svårt att se.', '{取|と}っ{手|て}が{高齢者|こうれいしゃ}の{手|て}には{細|ほそ}すぎたからです。'),
  ch('q3', 'usage', 'Vad menar chefen när han säger att kokaren ser ut att höra till familjen?', ['Den har samma formspråk som företagets andra produkter', 'Den är gjord för barnfamiljer', 'Den har ett ansikte', 'Den är billigare än de andra'],
     'Yuki ger den samma runda formspråk som företagets andra produkter.', '{会社|かいしゃ}のほかの{製品|せいひん}と{同|おな}じデザインの{特徴|とくちょう}がある、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Produktutvecklingen tar nästan ett år.', True,
     'Produktutvecklingen tar nästan ett år.', '{製品開発|せいひんかいはつ}には{一年|いちねん}{近|ちか}くかかります。'),
  tf('q5', 'inference', 'Vattenkokaren tillverkas för hand av Yuki.', False,
     'Till slut börjar en fabrik massproducera vattenkokaren.', '{工場|こうじょう}で{大量生産|たいりょうせいさん}されます。')])
conv = ('Ni pratar om saker som ni använder varje dag och om hur de är formgivna.',
 ['Vilken sak hemma är mest användarvänlig, och varför?', 'Vilken sak är svår att använda? Hur skulle du ändra den?', 'Känner du igen ett märke på dess formspråk?', 'Vad är typiskt för japansk industridesign?'])
v4(69, 'industridesign', 'Industridesign', '{工業|こうぎょう}デザイン',
   'Hur en produkt blir till, från de första idéerna och prototyperna till test och tillverkning, och hur man talar om form, material och hur lätt en sak är att använda.',
   '{製品|せいひん}が{生|う}まれるまでの{流|なが}れ、つまり{最初|さいしょ}のアイデアやプロトタイプからテスト、{製造|せいぞう}までを{学|まな}びます。また、{形|かたち}、{素材|そざい}、{使|つか}いやすさについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['design', 'industri', 'kultur'])

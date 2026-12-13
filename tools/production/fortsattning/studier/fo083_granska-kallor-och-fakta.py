import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.originaldokument.1', defSv='Ett dokument i den form som det först skrevs, och inte en kopia.',
    examples=[{'sv': 'På museet kan man se gamla originaldokument.', 'ja': '{博物館|はくぶつかん}では、{古|ふる}い{原本|げんぽん}を{見|み}ることができます。'},
              {'sv': 'Kopian hade ett fel som inte fanns i originaldokumentet.', 'ja': 'コピーには、{原本|げんぽん}にはない{間違|まちが}いがありました。'}])
fix('s.beroende.2', examples=[{'sv': 'Forskaren ville veta om det fanns ett beroende mellan de två berättelserna.', 'ja': 'その{研究者|けんきゅうしゃ}は、{二|ふた}つの{話|はなし}の{間|あいだ}に{依存関係|いぞんかんけい}があるかどうかを{知|し}りたいと{思|おも}いました。'}])
fix('s.beroende.1', examples=[{'sv': 'Vissa mediciner kan ge beroende.', 'ja': '{薬|くすり}の{中|なか}には{依存|いぞん}を{起|お}こすものがあります。'}])
fix('s.beroende.3', defSv='Ett paket eller bibliotek med kod som en app behöver för att fungera.',
    defJa='アプリが{動|うご}くために{必要|ひつよう}な、コードのパッケージやライブラリ。',
    examples=[{'sv': 'Appen har tjugo beroenden.', 'ja': 'そのアプリには{依存|いぞん}パッケージが{二十|にじゅう}あります。'},
              {'sv': 'Ju fler beroenden en app har, desto mer kan gå sönder.', 'ja': 'アプリの{依存関係|いぞんかんけい}が{多|おお}ければ{多|おお}いほど、{壊|こわ}れる{可能性|かのうせい}のある{部分|ぶぶん}が{増|ふ}えます。'}])
fix('s.sakuppgift.1', examples=[
    {'sv': 'Artikeln hade flera fel i sakuppgifterna.', 'ja': 'その{記事|きじ}には、{事実|じじつ}に{関|かん}する{情報|じょうほう}にいくつも{間違|まちが}いがありました。'},
    {'sv': 'Tidningen rättade en sakuppgift om priset som var fel.', 'ja': '{新聞|しんぶん}は{価格|かかく}についての{誤|あやま}った{情報|じょうほう}を{訂正|ていせい}しました。'}],
    explanation={'sv': 'En sakuppgift är en uppgift om fakta, inte en åsikt. Att badhuset kostade 300 miljoner kronor är en sakuppgift, men att det var för dyrt är en åsikt. En sakuppgift kan vara rätt eller fel. När en tidning har skrivit en sakuppgift som är fel, ska den rätta felet.',
                 'ja': '「sakuppgift」は{意見|いけん}ではなく、{事実|じじつ}についての{情報|じょうほう}です。「{市民|しみん}プールに3{億|おく}クローナかかった」は「sakuppgift」ですが、「{高|たか}すぎた」は{意見|いけん}です。「sakuppgift」は{正|ただ}しいことも{間違|まちが}っていることもあります。{新聞|しんぶん}が{間違|まちが}った「sakuppgift」を{書|か}いたら、{訂正|ていせい}しなければなりません。'})
reading = ('Att granska källor', [
 'Den som skriver om historia eller samhälle måste kunna lita på sina källor. Bäst är ofta ett originaldokument, till exempel ett brev som en person själv har skrivit. En kopia eller en text som någon har skrivit av kan innehålla fel.',
 'Många texter bygger på andra texter. Om en artikel bara återger det som en annan tidning redan har skrivit, finns det ett beroende mellan dem. Då har man egentligen bara en källa, även om två texter säger samma sak. En oberoende källa har i stället fått sina uppgifter själv. Därför vill journalister ofta ha två oberoende källor innan de skriver om något.',
 'Det är också viktigt att veta hur nära källan var det som hände. Den som har sett något själv är oftast en bättre källa än den som bara har hört det i andra hand. En uppgift kan nämligen ändras lite varje gång den berättas vidare.',
 'När man läser en text bör man skilja mellan sakuppgifter och åsikter. En sakuppgift går att kontrollera: att en bro kostade två miljarder kronor är en sakuppgift. Men om texten säger att bron var ett onödigt och dyrt projekt, är den värderande. Ord som onödig, fantastisk och hemsk kallas värdeord.',
 'Många tidningar gör faktagranskning, särskilt före ett val. De kontrollerar om det som politiker säger stämmer, och berättar sedan om påståendet var sant, delvis sant eller fel.'],
 [ch('q1', 'detail', 'Varför kan en kopia vara sämre än ett originaldokument?', ['Den kan innehålla fel', 'Den är alltid för kort', 'Den är alltid värderande', 'Den bygger på en oberoende källa'],
     'En kopia eller en text som någon har skrivit av kan innehålla fel.', 'コピーや{書|か}き{写|うつ}した{文章|ぶんしょう}には、{間違|まちが}いが{含|ふく}まれていることがあります。'),
  tf('q2', 'detail', 'Journalister vill ofta ha två oberoende källor.', True,
     'Därför vill journalister ofta ha två oberoende källor innan de skriver om något.', '{記者|きしゃ}は{記事|きじ}にする{前|まえ}に、{二|ふた}つの{独立|どくりつ}した{情報源|じょうほうげん}をほしがることが{多|おお}いです。'),
  ch('q3', 'usage', 'Vilket ord passar? Ord som onödig, fantastisk och hemsk kallas …', ['värdeord', 'sakuppgifter', 'originaldokument', 'källor'],
     'Ord som onödig, fantastisk och hemsk kallas värdeord.', '「{不要|ふよう}な」「すばらしい」「ひどい」のような{言葉|ことば}は「värdeord」と{呼|よ}ばれます。'),
  tf('q4', 'inference', 'Två texter som säger samma sak är alltid två oberoende källor.', False,
     'Då har man egentligen bara en källa, även om två texter säger samma sak.', '{一方|いっぽう}がもう{一方|いっぽう}をもとにしているなら、{同|おな}じことを{言|い}っていても{情報源|じょうほうげん}は{実際|じっさい}には{一|ひと}つだけです。'),
  ch('q5', 'inference', 'Varför är en uppgift i andra hand ofta mindre säker?', ['Den kan ändras när den berättas vidare', 'Den är alltid en åsikt', 'Den finns bara i kopior', 'Den är alltid för gammal'],
     'En uppgift kan nämligen ändras lite varje gång den berättas vidare.', '{情報|じょうほう}は{人|ひと}から{人|ひと}へ{伝|つた}わるたびに、{少|すこ}しずつ{変|か}わることがあるからです。')])
conv = ('Ni diskuterar hur man kan veta om en uppgift är sann.',
 ['Hur kontrollerar du om en nyhet på nätet är sann?', 'Har du någon gång trott på något som du hört i andra hand och som inte stämde?',
  'Hitta tre värdeord i en text som du har läst nyligen.', 'Tycker du att tidningar i Japan gör faktagranskning före ett val?'])
fo(83, 'granska-kallor-och-fakta', 'Granska källor och fakta', '{情報源|じょうほうげん}と{事実|じじつ}を{検証|けんしょう}する',
   'Lär dig bedöma om en källa går att lita på och skilja mellan fakta och åsikter i en text.',
   '{情報源|じょうほうげん}が{信頼|しんらい}できるかどうかを{判断|はんだん}し、{文章|ぶんしょう}の{中|なか}の{事実|じじつ}と{意見|いけん}を{区別|くべつ}できるようになります。',
   'B2', reading, conv, tags=['medier', 'källkritik', 'historia'])

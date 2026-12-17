import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Tjugo flikar', [
 'Naoko har just börjat på ett nytt jobb i Göteborg. Den första dagen får hon en dator, och hennes kollega Johan visar henne hur hon ska göra.',
 '– Skriv företagets webbadress i adressfältet, säger Johan. Då kommer du till startsidan på vår webbplats. Där hittar du allt om jobbet. Naoko gör ett bokmärke, så att hon snabbt kan hitta tillbaka till sidan.',
 'Efter en timme har Naoko tjugo flikar öppna. – Stäng några flikar, skrattar Johan. Annars blir datorn långsam. Naoko stänger de flikar som hon inte behöver.',
 'En sida visar bara en vit skärm. Naoko laddar om sidan, och då fungerar den. På en annan sida hittar hon ett schema för veckan. Hon skriver ut det och sätter upp det på väggen.',
 'Senare vill Naoko läsa sina privata mejl på jobbdatorn. Johan visar henne inkognitoläget. – Då sparas inte historiken när du stänger fönstret, säger han. Men surfa inte för mycket på jobbet!'],
 [ch('q1', 'detail', 'Vad gör Naoko för att snabbt hitta tillbaka till sidan?', ['Hon gör ett bokmärke.', 'Hon skriver ut sidan.', 'Hon stänger fliken.', 'Hon ringer till Johan.'],
     'Naoko gör ett bokmärke, så att hon snabbt kan hitta tillbaka till sidan.', 'すぐにページに{戻|もど}れるように、ナオコはブックマークをします。'),
  tf('q2', 'detail', 'Johan säger att datorn blir långsam med många öppna flikar.', True,
     'Annars blir datorn långsam.', 'ヨハンは、タブを{閉|と}じないとパソコンが{遅|おそ}くなると{言|い}っています。'),
  ch('q3', 'usage', 'Vad gör man när en sida bara visar en vit skärm?', ['Man laddar om sidan.', 'Man gör ett bokmärke.', 'Man skriver ut sidan.', 'Man öppnar inkognitoläget.'],
     'Naoko laddar om sidan, och då fungerar den.', 'ナオコがページを{再読|さいよ}み{込|こ}みすると、ちゃんと{表示|ひょうじ}されます。'),
  tf('q4', 'detail', 'I inkognitoläge sparar webbläsaren historiken.', False,
     'Då sparas inte historiken när du stänger fönstret, säger han.', 'シークレットモードでは、ウィンドウを{閉|と}じても{閲覧履歴|えつらんりれき}が{保存|ほぞん}されません。'),
  ch('q5', 'inference', 'Varför skriver Naoko ut schemat?', ['Hon vill kunna se det utan datorn.', 'Datorn är trasig.', 'Johan vill ha det.', 'Sidan fungerar inte.'],
     'Hon skriver ut det och sätter upp det på väggen.', '{印刷|いんさつ}して{壁|かべ}に{貼|は}るので、パソコンを{使|つか}わなくても{見|み}られるようにしたいのだとわかります。')])
conv = ('Du pratar med en kollega om hur ni använder webbläsaren.',
 ['Hur många flikar brukar du ha öppna samtidigt?', 'Vilka webbplatser har du bokmärken för?',
  'När använder du inkognitoläge, och varför?', 'Skriver du fortfarande ut saker på papper? Vad i så fall?'])
v4(1, 'webblasare-och-flikar', 'Webbläsare och flikar', 'ブラウザとタブ',
   'Lär dig berätta hur du gör på internet, till exempel när en sida inte fungerar eller när du vill hitta tillbaka till något.',
   'ページがうまく{表示|ひょうじ}されないときや、{見|み}たページにまた{戻|もど}りたいときなど、インターネットで{何|なに}をするかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['vardag', 'internet', 'webbläsare'])

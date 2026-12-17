import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.släppa-in.1', examples=[{'sv': 'Kan du släppa in katten? Den står vid dörren.', 'ja': '{猫|ねこ}を{中|なか}に{入|い}れてくれる？ドアのところにいるよ。'}])
fix('s.cache.1', defSv='En plats i datorn eller mobilen där webbläsaren sparar delar av sidor på nätet, så att de går snabbare att öppna nästa gång.',
    explanation={'sv': 'Andra gången du öppnar en sida på nätet tar webbläsaren bilderna från cachen i stället för att hämta dem igen, och sidan öppnas snabbare. Ibland visar cachen en gammal kopia av sidan, till exempel gamla priser. Då kan man tömma cachen och öppna sidan igen. Cachen är inte samma sak som kakor: en kaka sparar uppgifter om dig, men cachen sparar delar av själva sidan.',
    'ja': 'ウェブページを{二度目|にどめ}に{開|ひら}くとき、ブラウザは{画像|がぞう}をもう{一度|いちど}{取|と}りに{行|い}かずにキャッシュから{出|だ}すので、ページが{速|はや}く{開|ひら}きます。ときどき、キャッシュのせいで{古|ふる}い{値段|ねだん}など、ページの{古|ふる}いコピーが{表示|ひょうじ}されることがあります。そのときは、キャッシュを{消去|しょうきょ}してページをもう{一度|いちど}{開|ひら}きます。キャッシュは「kakor（クッキー）」とは{違|ちが}います。クッキーはあなたについての{情報|じょうほう}を{保存|ほぞん}しますが、キャッシュはページそのものの{一部|いちぶ}を{保存|ほぞん}します。'})
reading = ('Kören har möte på nätet', [
 'Ingrid sjunger i en kör. I år har kören sitt stora möte för året på nätet, eftersom många medlemmar bor långt bort. På morgonen får Ingrid ett mejl med en möteslänk. Mötet börjar klockan sju på kvällen.',
 'Strax före sju klickar Ingrid på länken, men sidan visar bara ett gammalt möte från förra året. Hon ringer sitt barnbarn Albin. – Det är cachen, säger han. Den visar en gammal kopia av sidan. Han hjälper henne att tömma cachen, och nu fungerar länken.',
 'Ingrid klickar för att gå med. Först hamnar hon i ett väntrum. Efter en minut börjar Lars, som leder mötet, att släppa in alla. Ingrid ser sig själv på skärmen, men bilden är suddig. Hon torkar av kameran med en näsduk, och då blir bilden skarp.',
 'Lars visar lite statistik från året som har gått. Kören har haft tolv konserter, och fler än tvåtusen personer har lyssnat. Många reagerar med ett hjärta när de ser siffrorna. Sedan pratar de om nästa års konserter.',
 'Ingrids katt vill hela tiden gå framför kameran. Till slut bestämmer sig Ingrid för att stänga av kameran, men hon lyssnar fortfarande. Efter en timme tackar Lars alla för kvällen. Ingrid säger hej då och klickar på den röda knappen för att lämna mötet.'],
 [ch('q1', 'detail', 'Hur får Ingrid möteslänken?', ['I ett mejl', 'I ett sms från Lars', 'Av Albin', 'På körens webbplats'],
     'På morgonen får Ingrid ett mejl med en möteslänk.', '{朝|あさ}、{会議|かいぎ}のリンクが{書|か}かれたメールが{届|とど}きます。'),
  ch('q2', 'detail', 'Varför fungerar inte länken först?', ['Cachen visar en gammal kopia av sidan', 'Mötet har inte börjat', 'Ingrid har fel lösenord', 'Lars har skickat fel länk'],
     '– Det är cachen, säger han. Den visar en gammal kopia av sidan.', 'キャッシュがページの{古|ふる}いコピーを{表示|ひょうじ}していたからです。'),
  tf('q3', 'usage', 'Ingrid kommer in i mötet direkt utan att vänta.', False,
     'Först hamnar hon i ett väntrum.', 'イングリッドはまず{待機室|たいきしつ}に{入|はい}り、ラーシュが{入|い}れてくれるまで{待|ま}ちます。'),
  ch('q4', 'inference', 'Varför blir bilden skarp?', ['Ingrid torkar av kameran', 'Albin byter kamera', 'Lars släpper in henne', 'Hon stänger av kameran'],
     'Hon torkar av kameran med en näsduk, och då blir bilden skarp.', 'カメラが{汚|よご}れていたので、ふいたら{画像|がぞう}がはっきりしました。'),
  ch('q5', 'usage', 'Varför stänger Ingrid av kameran?', ['Katten går framför kameran hela tiden', 'Hon vill inte lyssna längre', 'Mötet är slut', 'Bilden är suddig'],
     'Ingrids katt vill hela tiden gå framför kameran.', '{猫|ねこ}がずっとカメラの{前|まえ}を{通|とお}ろうとするからです。')])
conv = ('Du ska gå med i ett möte på nätet, till exempel i en förening eller med vänner.',
 ['Har du varit med på ett möte på nätet? Hur gick det?', 'Vad gör du när bilden är suddig eller länken inte fungerar?',
  'När brukar du stänga av kameran?', 'Hur reagerar du i chatten när någon säger något roligt?'])
vd(194, 'ga-med-i-ett-mote-pa-natet', 'Gå med i ett möte på nätet', 'オンライン{会議|かいぎ}に{参加|さんか}する',
   'Lär dig gå med i ett möte på nätet, berätta vad som händer i programmet och lösa enkla problem med länken och bilden.',
   'オンライン{会議|かいぎ}に{参加|さんか}し、{画面|がめん}で{何|なに}が{起|お}きているかを{説明|せつめい}し、リンクや{画像|がぞう}の{簡単|かんたん}なトラブルを{解決|かいけつ}できるようになります。',
   'B1', reading, conv, tags=['samhälle', 'digitalt', 'förening'])

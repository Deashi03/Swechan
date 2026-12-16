import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.datakvalitet.1', explanation={
 'sv': 'Datakvalitet är ett ord som man ofta hör på jobbet, i kommuner och i företag. Data har hög kvalitet när uppgifterna är korrekta, när inget saknas, när de är uppdaterade och när alla har skrivit på samma sätt. Om datakvaliteten är dålig blir statistiken och besluten också dåliga, hur bra datorn än räknar. Kvalitet används om hur bra allt möjligt är; datakvalitet gäller bara data.',
 'ja': '「datakvalitet」は、{職場|しょくば}や{自治体|じちたい}、{会社|かいしゃ}でよく{聞|き}く{言葉|ことば}です。{情報|じょうほう}が{正確|せいかく}で、{欠|か}けているものがなく、{最新|さいしん}で、みんなが{同|おな}じ{書|か}き{方|かた}をしていれば、データの{品質|ひんしつ}は{高|たか}いと{言|い}えます。データの{品質|ひんしつ}が{悪|わる}ければ、コンピューターがどんなにうまく{計算|けいさん}しても、{統計|とうけい}も{判断|はんだん}も{悪|わる}くなります。「kvalitet（{品質|ひんしつ}）」はあらゆるもののよさに{使|つか}いますが、「datakvalitet」はデータだけに{使|つか}います。'})
fix('s.ofullständig.1', explanation={
 'sv': 'Något är ofullständigt när det inte är helt klart, eftersom en del fattas. I en tabell kan det till exempel saknas telefonnummer eller adresser för några personer. Ordet är vanligt i brev från myndigheter: ”Din ansökan är ofullständig.” Felaktig betyder att det som står där är fel, men ofullständig betyder att något inte står där alls.',
 'ja': '「ofullständig」は、{一部|いちぶ}が{欠|か}けていて、まだ{完全|かんぜん}にそろっていない{状態|じょうたい}です。たとえば{表|ひょう}の{中|なか}で、{何人|なんにん}かの{電話番号|でんわばんごう}や{住所|じゅうしょ}が{抜|ぬ}けていることがあります。{役所|やくしょ}からの{手紙|てがみ}によく{出|で}てくる{言葉|ことば}です：「Din ansökan är ofullständig.（あなたの{申請|しんせい}には{不備|ふび}があります）」。「felaktig」は{書|か}いてあることが{間違|まちが}っていることですが、「ofullständig」は{何|なに}かがまったく{書|か}かれていないことです。'})
fix('s.inaktuell.1', explanation={
 'sv': 'Uppgifter blir inaktuella när verkligheten ändras men listan inte gör det. En person har flyttat, men den gamla adressen står kvar; ett pris har höjts, men webbsidan visar det gamla priset. Motsatsen är aktuell. Gammal kan man säga om nästan allt, men inaktuell används om uppgifter som inte gäller längre.',
 'ja': '{現実|げんじつ}が{変|か}わってもリストが{変|か}わらないと、{情報|じょうほう}は「inaktuell（{古|ふる}くなった）」になります。{引|ひ}っ{越|こ}したのに{古|ふる}い{住所|じゅうしょ}が{残|のこ}っていたり、{値上|ねあ}げされたのにウェブページに{前|まえ}の{値段|ねだん}が{出|で}ていたりする{場合|ばあい}です。{反対|はんたい}は「aktuell」です。「gammal（{古|ふる}い）」はほとんど{何|なん}にでも{使|つか}えますが、「inaktuell」はもう{当|あ}てはまらない{情報|じょうほう}に{使|つか}います。'})
fix('s.mätfel.1', explanation={
 'sv': 'Ett mätfel kan bero på att man läser av snett eller att mätaren inte visar rätt. Därför mäter man ofta flera gånger och räknar ut ett medelvärde.',
 'ja': '{測定誤差|そくていごさ}は、{斜|なな}めから{目盛|めも}りを{読|よ}んだり、{測定器|そくていき}が{正|ただ}しく{表示|ひょうじ}しなかったりすることで{起|お}こります。そのため、{何度|なんど}か{測|はか}って{平均値|へいきんち}を{出|だ}すことがよくあります。'})
fix('s.felkälla.1', explanation={
 'sv': 'I diskussionen i en rapport från en laboration skriver man vilka felkällor som kan ha påverkat resultatet. Det kan vara att man läste av fel, att vågen inte visade noll från början, att det blåste in i rummet eller att glaset inte var rent. Man försöker också säga hur man kan undvika felkällorna nästa gång.',
 'ja': '{実験|じっけん}レポートの{考察|こうさつ}では、{結果|けっか}に{影響|えいきょう}したかもしれない{誤差|ごさ}の{原因|げんいん}を{書|か}きます。{目盛|めも}りの{読|よ}み{間違|まちが}い、はかりが{最初|さいしょ}にゼロを{示|しめ}していなかったこと、{部屋|へや}に{風|かぜ}が{入|はい}ったこと、ガラスの{容器|ようき}がきれいでなかったことなどです。{次|つぎ}にどうすればその{原因|げんいん}を{避|さ}けられるかも{書|か}くようにします。'})
fix('s.rådata.1', defSv='Data som man har samlat in men ännu inte har sorterat, räknat med eller kontrollerat.',
 defJa='{集|あつ}めたけれども、まだ{整理|せいり}や{計算|けいさん}、{確認|かくにん}をしていないデータ。')
reading = ('Bra data och dålig data', [
 'Många tror att en snabb dator alltid ger bra resultat. Men en dators prestanda hjälper inte om uppgifterna som den räknar med är fel. Därför talar man om datakvalitet: hur bra data är.',
 'Data har hög kvalitet när uppgifterna är rätt, hela, nya och skrivna på samma sätt. Ofta brister det i något av detta. Ett register är ofullständigt om det saknas telefonnummer för en del personer. Det är inaktuellt om många har flyttat men den gamla adressen står kvar.',
 'Fel kan också komma in när man samlar in data. När en person ska mata in hundratals uppgifter för hand blir det lätt några fel. I ett försök kan ett mätfel bero på att någon läste av snett. Det kallas en felkälla: något som kan ha gjort att resultatet blev fel.',
 'Den data som man har samlat in, men ännu inte har kontrollerat, kallas rådata. Innan man räknar med rådata brukar man gå igenom den. Man letar till exempel efter extremvärden, alltså värden som är mycket större eller mindre än de andra. Ett sådant värde kan vara riktigt, men det kan också vara ett fel.',
 'Till sist får man rensa i datan och ta bort det som är fel eller inte behövs. Det tar tid, men utan det arbetet blir resultaten inte att lita på.'],
 [ch('q1', 'detail', 'När är ett register ofullständigt?', ['När det saknas uppgifter i det', 'När adresserna är gamla', 'När datorn är långsam', 'När det har för många namn'],
     'Ett register är ofullständigt om det saknas telefonnummer för en del personer.', '{情報|じょうほう}が{欠|か}けているとき、{登録簿|とうろくぼ}は{不完全|ふかんぜん}です。'),
  tf('q2', 'detail', 'En snabb dator ger alltid bra resultat.', False,
     'Men en dators prestanda hjälper inte om uppgifterna som den räknar med är fel.', 'データが{間違|まちが}っていれば、コンピューターの{性能|せいのう}が{高|たか}くても{役|やく}に{立|た}ちません。'),
  ch('q3', 'usage', 'Vad kallas något som kan ha gjort att ett resultat blev fel?', ['En felkälla', 'Rådata', 'Datakvalitet', 'Prestanda'],
     'Det kallas en felkälla: något som kan ha gjort att resultatet blev fel.', '{結果|けっか}が{間違|まちが}った{原因|げんいん}になりうるものを「felkälla（{誤差|ごさ}の{原因|げんいん}）」と{言|い}います。'),
  tf('q4', 'inference', 'Ett extremvärde behöver inte vara ett fel.', True,
     'Ett sådant värde kan vara riktigt, men det kan också vara ett fel.', '{外|はず}れ{値|ち}は{正|ただ}しい{値|あたい}のこともあれば、{間違|まちが}いのこともあります。'),
  ch('q5', 'inference', 'Varför blir det lätt fel när man matar in uppgifter för hand?', ['Det är många uppgifter och lätt att skriva fel', 'Datorn har för lite minne', 'Uppgifterna är alltid gamla', 'Man får inte rensa'],
     'När en person ska mata in hundratals uppgifter för hand blir det lätt några fel.', '{何百|なんびゃく}もの{情報|じょうほう}を{手|て}で{入力|にゅうりょく}すると、{間違|まちが}いが{出|で}やすくなります。')])
conv = ('Ni pratar om fel i uppgifter och listor som ni har varit med om.',
 ['Har du fått ett brev med fel namn eller fel adress? Vad hände?', 'Hur kontrollerar du att du har skrivit rätt när du matar in något viktigt?',
  'Varför är det viktigt att forskare sparar sin rådata?', 'Rensar du ofta i mobilen eller datorn? Vad tar du bort?'])
fo(177, 'datakvalitet', 'Datakvalitet', 'データ{品質|ひんしつ}',
   'Lär dig förklara vad som gör data bra eller dålig, hur fel kommer in i uppgifter och hur man kontrollerar data innan man räknar med den.',
   'データのよし{悪|あ}しを{決|き}めるもの、{情報|じょうほう}に{間違|まちが}いが{入|はい}る{理由|りゆう}、そして{計算|けいさん}する{前|まえ}にデータをどう{確認|かくにん}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'data'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.kalkylark.1', defSv='Ett datorprogram eller en fil där man räknar med tal som står i rader och kolumner.', explanation={
 'sv': 'Ett kalkylark är ett datorprogram eller en fil med rutor i rader och kolumner. Man skriver tal i rutorna och låter datorn räkna. Många använder kalkylark för budget, scheman och listor. Ett kalkylark påminner om en stor matris.',
 'ja': '「kalkylark」は、{行|ぎょう}と{列|れつ}にマスが{並|なら}んだコンピューターのプログラムやファイルです。マスに{数|かず}を{書|か}き、コンピューターに{計算|けいさん}させます。{予算|よさん}、{予定表|よていひょう}、リストなどによく{使|つか}われます。{大|おお}きな{行列|ぎょうれつ}に{似|に}ています。'})
fix('s.gruppera.1', explanation={
 'sv': 'Att gruppera betyder att man samlar saker som liknar varandra i samma grupp. I statistik grupperar man ofta värden i intervall, till exempel personer efter ålder: 0–9 år, 10–19 år och så vidare. Då blir det lättare att se vad en stor datamängd visar.',
 'ja': '「gruppera」は、{似|に}ているものを{同|おな}じグループにまとめることです。{統計|とうけい}では、{年齢|ねんれい}を0〜9{歳|さい}、10〜19{歳|さい}のように、{値|あたい}を{区間|くかん}に{分|わ}けることがよくあります。そうすると、{大|おお}きなデータが{何|なに}を{示|しめ}しているかがわかりやすくなります。'})
fix('s.summera.1', examples=[{'sv': 'Appen summerar alla utgifter för månaden.', 'ja': 'アプリはその{月|つき}の{支出|ししゅつ}をすべて{合計|ごうけい}します。'}])
reading = ('Från rådata till svar', [
 'Data som man har samlat in går sällan att använda direkt. Först måste man bearbeta den, alltså räkna med den och ändra den så att den kan svara på en fråga. Det arbetet följer ofta samma steg.',
 'Det första steget är att importera datan, till exempel svaren från en enkät, till ett kalkylark eller ett annat verktyg. Ibland kommer datan i fel format. Då måste man konvertera den, till exempel från bilder till text eller från datum skrivna på olika sätt till ett enda format.',
 'Om datan handlar om människor, är det personuppgifter. Den som ska behandla personuppgifter måste följa dataskyddsförordningen. Ofta är det klokt att anonymisera datan tidigt. Man tar bort namn, adresser och personnummer, så att ingen kan se vem som har svarat vad.',
 'Sedan kan man gruppera svaren, till exempel efter ålder eller efter var personerna bor. För varje grupp kan man summera eller räkna ut ett medelvärde. Då blir tusentals rader till en liten tabell som är lätt att läsa.',
 'Till sist kan man exportera resultatet, till exempel som ett diagram till en rapport. En del data bearbetas inte i efterhand utan i realtid. Appen som visar var bussen är just nu är ett sådant exempel.'],
 [ch('q1', 'detail', 'Vad gör man om datan kommer i fel format?', ['Man konverterar den', 'Man exporterar den', 'Man summerar den', 'Man tar bort den'],
     'Då måste man konvertera den, till exempel från bilder till text eller från datum skrivna på olika sätt till ett enda format.', '{形式|けいしき}が{違|ちが}うときは、データを{変換|へんかん}します。'),
  tf('q2', 'detail', 'När man anonymiserar data tar man bort namn och adresser.', True,
     'Man tar bort namn, adresser och personnummer, så att ingen kan se vem som har svarat vad.', '{匿名化|とくめいか}では、{名前|なまえ}や{住所|じゅうしょ}、{個人番号|こじんばんごう}を{取|と}り{除|のぞ}きます。'),
  ch('q3', 'usage', 'Vad kallas det när man delar in svaren efter ålder?', ['Att gruppera', 'Att importera', 'Att exportera', 'Att konvertera'],
     'Sedan kan man gruppera svaren, till exempel efter ålder eller efter var personerna bor.', '{年齢|ねんれい}などによって{回答|かいとう}をまとめることを「gruppera（グループに{分|わ}ける）」と{言|い}います。'),
  tf('q4', 'inference', 'Dataskyddsförordningen gäller inte för svar från en enkät.', False,
     'Om datan handlar om människor, är det personuppgifter. Den som ska behandla personuppgifter måste följa dataskyddsförordningen.', 'アンケートの{回答|かいとう}も{人|ひと}についての{情報|じょうほう}なら、{一般|いっぱん}データ{保護規則|ほごきそく}が{適用|てきよう}されます。'),
  ch('q5', 'inference', 'Varför visar bussappen data i realtid?', ['Man vill veta var bussen är just nu', 'Någon har anonymiserat datan', 'Datan kommer från ett kalkylark', 'Den summerar alla resor'],
     'Appen som visar var bussen är just nu är ett sådant exempel.', 'バスが{今|いま}どこにいるかを{知|し}りたいので、リアルタイムで{表示|ひょうじ}します。')])
conv = ('Ni pratar om hur ni själva arbetar med listor och siffror.',
 ['Använder du kalkylark? Till vad?', 'Vilka appar använder du som visar något i realtid?',
  'Vad tycker du att företag ska få göra med uppgifter om dig?', 'Har du svarat på en enkät nyligen? Tror du att svaren anonymiserades?'])
fo(182, 'databearbetning', 'Databearbetning', 'データ{処理|しょり}',
   'Lär dig beskriva stegen när man bearbetar data, från att ta in den till att visa resultatet, och vad man måste tänka på när datan handlar om människor.',
   'データを{取|と}り{込|こ}んでから{結果|けっか}を{示|しめ}すまでの{処理|しょり}の{手順|てじゅん}と、{人|ひと}についてのデータを{扱|あつか}うときに{気|き}をつけることを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'data'])

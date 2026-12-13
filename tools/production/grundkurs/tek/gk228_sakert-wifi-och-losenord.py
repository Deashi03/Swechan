import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.snylta.1', explanation={
    'sv': 'Om grannen använder ditt wifi utan att fråga och aldrig betalar något, då snyltar grannen. Man kan också snylta på en väns filmtjänst eller på sina föräldrar. Ordet är vardagligt och lite negativt, och man säger snylta på något eller på någon. Låna är något annat: då har man fått lov.',
    'ja': '{隣|となり}の{人|ひと}が{断|ことわ}りもなくあなたのWi-Fiを{使|つか}い、{一度|いちど}もお{金|かね}を{払|はら}わないなら、それは「snylta（ただ{乗|の}りする）」です。{友|とも}だちの{動画|どうが}サービスや{親|おや}に「ただ{乗|の}り」することもできます。くだけた、{少|すこ}し{否定的|ひていてき}な{言葉|ことば}で、「snylta på något／någon」の{形|かたち}で{使|つか}います。「låna（{借|か}りる）」は{別|べつ}のことで、{許可|きょか}をもらっています。'})
fix('s.föräldrakontroll.1', explanation={
    'sv': 'När ett barn får sin första surfplatta kan föräldrarna slå på föräldrakontroll: då kan de stoppa vissa appar och webbplatser, bestämma hur länge barnet får använda skärmen och se vad det hämtar från nätet. Funktionen finns i många routrar, mobiler och surfplattor. Skärmtid är bara den tid man använder skärmen; föräldrakontroll är verktyget som sätter en gräns för den.',
    'ja': '{子|こ}どもが{初|はじ}めてタブレットを{持|も}つとき、{親|おや}はペアレンタルコントロールをオンにできます。そうすると、{特定|とくてい}のアプリやサイトをブロックしたり、{画面|がめん}を{使|つか}ってよい{時間|じかん}を{決|き}めたり、{子|こ}どもがネットから{何|なに}を{取|と}り{込|こ}んでいるかを{見|み}たりできます。この{機能|きのう}は、{多|おお}くのルーター、スマホ、タブレットにあります。「skärmtid」は{画面|がめん}を{使|つか}う{時間|じかん}そのもので、ペアレンタルコントロールはそれに{制限|せいげん}をかける{道具|どうぐ}です。'})
fix('s.avlyssna.1', examples=[
    {'sv': 'Polisen fick lov att avlyssna hans telefon.', 'ja': '{警察|けいさつ}は{彼|かれ}の{電話|でんわ}を{盗聴|とうちょう}する{許可|きょか}を{得|え}ました。'},
    {'sv': 'Samtalet avlyssnades av en annan stat.', 'ja': 'その{通話|つうわ}は{外国|がいこく}に{盗聴|とうちょう}されていました。'}],
    explanation={
    'sv': 'Att avlyssna betyder att i hemlighet lyssna på andras samtal. Polisen kan avlyssna telefoner, men måste oftast först få lov av en domstol. Att avlyssna någon utan lov är ett brott.',
    'ja': '「avlyssna」は、{他人|たにん}の{会話|かいわ}をこっそり{聞|き}くことです。{警察|けいさつ}は{電話|でんわ}を{盗聴|とうちょう}できますが、たいてい{先|さき}に{裁判所|さいばんしょ}の{許可|きょか}が{必要|ひつよう}です。{許可|きょか}なく{盗聴|とうちょう}することは{犯罪|はんざい}です。'})
fix('s.VPN.1', examples=[
    {'sv': 'Jag använder ett VPN när jag sitter på kaféer.', 'ja': 'カフェにいるときはVPNを{使|つか}っています。'},
    {'sv': 'Alla som jobbar på företaget måste koppla upp sig via VPN när de jobbar hemifrån.', 'ja': '{社員|しゃいん}は{全員|ぜんいん}、{在宅勤務|ざいたくきんむ}のときはVPN{経由|けいゆ}で{接続|せつぞく}しなければなりません。'}],
    usageNote={'sv': 'Förkortning av ett engelskt uttryck som betyder ungefär privat nätverk. Man säger både ett VPN och en VPN.',
               'ja': '「{仮想|かそう}プライベートネットワーク」という{意味|いみ}の{英語|えいご}の{略語|りゃくご}です。「ett VPN」とも「en VPN」とも{言|い}います。'})
fix('s.inloggningsuppgift.1', defSv='De uppgifter som man skriver för att komma in i ett konto, till exempel ett namn och ett lösenord.',
    defJa='アカウントに{入|はい}るために{入力|にゅうりょく}する{情報|じょうほう}。たとえば{名前|なまえ}とパスワード。')
fix('s.förutsägbar.1', usageNote={
    'sv': 'Förutsägbar säger att man vet vad som kommer att hända. En person som alltid gör samma saker är ofta förutsägbar, men inte alltid tråkig.',
    'ja': '「förutsägbar」は、これから{起|お}こることがわかるという{意味|いみ}です。いつも{同|おな}じことをする{人|ひと}は、{予想|よそう}どおりに{行動|こうどう}することが{多|おお}いですが、つまらない{人|ひと}だとは{限|かぎ}りません。'})

reading = ('Lösenord och nätverk utanför hemmet', [
 'Många använder offentligt wifi på kaféer, tåg och flygplatser. Det är bekvämt, men man vet inte vem som mer finns i samma nätverk. Någon kan ibland avlyssna trafiken och se vad andra skickar. De flesta webbplatser krypterar i dag det man skickar, så att andra inte kan läsa det. Men för att vara säker kan man använda ett VPN, som krypterar allt man gör på nätet.',
 'Den största risken är ändå ofta ett dåligt lösenord. Ett lösenord som är förutsägbart, till exempel ett namn och ett år, kan en dator knäcka på mycket kort tid. Den provar helt enkelt väldigt många vanliga lösenord efter varandra. Ett långt lösenord med ord som inte hör ihop är mycket svårare att gissa.',
 'Man ska aldrig skicka sina inloggningsuppgifter i ett mejl eller skriva dem på ett offentligt wifi som inte känns tryggt. Om man tror att någon känner till ens lösenord ska man byta lösenord direkt.',
 'Hemma finns andra frågor. Om lösenordet till wifi är för enkelt kan grannen snylta på nätet utan att fråga. Och den som har barn kan slå på föräldrakontroll i routern. Då kan föräldrarna bestämma vilka sidor barnen får besöka och hur länge de får vara på nätet.'],
 [ch('q1', 'detail', 'Vad gör ett VPN?', ['Krypterar allt man gör på nätet', 'Gör lösenordet längre', 'Stänger av nätet klockan nio', 'Byter lösenord åt en'],
     'Men för att vara säker kan man använda ett VPN, som krypterar allt man gör på nätet.', 'VPNは、ネットでするすべての{通信|つうしん}を{暗号化|あんごうか}します。'),
  tf('q2', 'detail', 'Ett lösenord med ett namn och ett år är svårt för en dator att knäcka.', False,
     'Ett lösenord som är förutsägbart, till exempel ett namn och ett år, kan en dator knäcka på mycket kort tid.', '{名前|なまえ}と{年|とし}のような{予測|よそく}しやすいパスワードは、コンピューターがすぐに{破|やぶ}ってしまいます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Grannen använder vårt wifi utan att fråga. Han … på oss.”', ['snyltar', 'krypterar', 'avlyssnar', 'knäcker'],
     'Om lösenordet till wifi är för enkelt kan grannen snylta på nätet utan att fråga.', '{断|ことわ}りもなく{他人|たにん}のWi-Fiを{使|つか}うのは「snylta（ただ{乗|の}りする）」です。'),
  tf('q4', 'inference', 'Ett långt lösenord med ord som inte hör ihop skyddar bättre än ett kort och förutsägbart.', True,
     'Ett långt lösenord med ord som inte hör ihop är mycket svårare att gissa.', '{関係|かんけい}のない{言葉|ことば}を{並|なら}べた{長|なが}いパスワードは、ずっと{推測|すいそく}しにくいです。'),
  ch('q5', 'inference', 'Varför kan det vara riskabelt att använda offentligt wifi?', ['Någon i samma nätverk kan avlyssna trafiken', 'Det är alltid för långsamt', 'Det kräver föräldrakontroll', 'Det kostar mycket pengar'],
     'Någon kan ibland avlyssna trafiken och se vad andra skickar.', '{同|おな}じネットワークにいる{誰|だれ}かが{通信|つうしん}を{盗聴|とうちょう}することがあるからです。')])
conv = ('Ni pratar om lösenord och om att använda internet på olika platser.',
 ['Använder du offentligt wifi? Var och till vad?', 'Hur hittar du på ett nytt lösenord?',
  'Är det okej att låta grannen använda ditt wifi, tycker du?', 'Ska föräldrar använda föräldrakontroll? Vid vilken ålder ska den tas bort?'])
gk(228, 'sakert-wifi-och-losenord', 'Säkert wifi och lösenord', '{安全|あんぜん}なWi-Fiとパスワード',
   'Lär dig förklara riskerna med nätverk utanför hemmet, hur kryptering skyddar och vad som gör ett lösenord svårt att knäcka.',
   '{家|いえ}の{外|そと}のネットワークの{危険|きけん}、{暗号化|あんごうか}がどう{守|まも}ってくれるか、そして{破|やぶ}られにくいパスワードとはどんなものかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['nätverk', 'säkerhet', 'teknik'])

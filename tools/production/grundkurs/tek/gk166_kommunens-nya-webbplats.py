import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.textning.1', usageNote={
    'sv': 'I Sverige har filmer och serier på tv för vuxna på andra språk oftast textning i stället för svenskt tal.',
    'ja': 'スウェーデンでは、{大人|おとな}{向|む}けの{外国語|がいこくご}の{映画|えいが}やドラマはたいてい、{吹|ふ}き{替|か}えではなく{字幕|じまく}がつきます。'})
fix('s.riktlinje.1', explanation={
    'sv': 'Riktlinjer säger vad man bör göra, men de är inte alltid en lag. En myndighet kan till exempel ge riktlinjer för hur man ska skriva eller arbeta. För webben finns riktlinjer för tillgänglighet som används i hela världen och som heter WCAG.',
    'ja': 'ガイドラインは、どうするべきかを{示|しめ}すものですが、{必|かなら}ずしも{法律|ほうりつ}ではありません。たとえば{役所|やくしょ}が、{文書|ぶんしょ}の{書|か}き{方|かた}や{仕事|しごと}の{進|すす}め{方|かた}についてガイドラインを{出|だ}すことがあります。ウェブには、{世界中|せかいじゅう}で{使|つか}われているWCAGというアクセシビリティのガイドラインがあります。'})
fix('s.tillgänglighetsredogörelse.1', explanation={
    'sv': 'I en tillgänglighetsredogörelse står vilka delar av webbplatsen som inte är tillgängliga och vem man kan skriva till om man har problem. Webbplatser från till exempel myndigheter och kommuner måste ha en sådan text enligt lag. Länken finns ofta i sidfoten.',
    'ja': 'アクセシビリティ{報告書|ほうこくしょ}には、サイトのどの{部分|ぶぶん}がアクセシブルでないか、{困|こま}ったときに{誰|だれ}に{連絡|れんらく}すればよいかが{書|か}かれています。{役所|やくしょ}や{市町村|しちょうそん}などのサイトには、{法律|ほうりつ}でこの{文書|ぶんしょ}が{義務|ぎむ}づけられています。リンクはたいていフッターにあります。'})
fix('s.prototyp.1', defSv='En första enkel form av en sak eller en app som man gör för att testa idén.',
    defJa='アイデアを{試|ため}すために{作|つく}る、{物|もの}やアプリの{最初|さいしょ}の{簡単|かんたん}な{形|かたち}。')
fix('s.server.1', defSv='En dator som står på ett annat ställe och skickar sidor, mejl och annat till många andra datorer och mobiler.')

reading = ('Kommunen bygger en ny webbplats', [
 'En kommun ska få en ny webbplats. Ali och Karin arbetar med den. Först gör de en prototyp: några enkla bilder av sidorna som man kan klicka mellan. De visar prototypen för invånare och frågar vad som är svårt. Det är billigare att ändra en prototyp än en färdig webbplats.',
 'Karin arbetar med frontend, den del av webbplatsen som man ser och klickar i. Ali arbetar med backend. Den körs på en server och tar emot uppgifter, sparar dem och skickar tillbaka svar. När en invånare söker en plats i skolan skickar webbläsaren en förfrågan till servern, och servern svarar att ansökan har kommit fram.',
 'En gång om året söker många familjer skolplats samma vecka. Då blir belastningen på servern hög, och sidan blir långsam. Ali testar därför hur många förfrågningar servern klarar samtidigt.',
 'En webbplats från en kommun måste vara tillgänglig för alla. Karin följer riktlinjerna för tillgänglighet. Viktiga texter finns också på lättläst svenska, med vanliga ord och korta meningar. Alla filmer på sidan får textning, så att den som inte hör kan läsa vad som sägs.',
 'Till sist skriver de en tillgänglighetsredogörelse. Där står vilka delar som ännu inte fungerar för alla, och vem man kan skriva till om man har problem. Länken ligger längst ner på varje sida.'],
 [ch('q1', 'detail', 'Vad gör Ali och Karin först?', ['En prototyp', 'En tillgänglighetsredogörelse', 'En server', 'En film med textning'],
     'Först gör de en prototyp: några enkla bilder av sidorna som man kan klicka mellan.', '{最初|さいしょ}に、クリックで{切|き}り{替|か}わる{簡単|かんたん}な{画像|がぞう}でプロトタイプを{作|つく}ります。'),
  tf('q2', 'detail', 'Karin arbetar med den del som körs på servern.', False,
     'Karin arbetar med frontend, den del av webbplatsen som man ser och klickar i.', 'カリンが{担当|たんとう}するのは、{目|め}に{見|み}えてクリックするフロントエンドです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”När alla söker samtidigt blir … på servern för hög.”', ['belastningen', 'textningen', 'prototypen', 'riktlinjen'],
     'Då blir belastningen på servern hög, och sidan blir långsam.', '{多|おお}くの{人|ひと}が{同時|どうじ}に{使|つか}うと、サーバーの{負荷|ふか}が{高|たか}くなります。'),
  tf('q4', 'inference', 'Textningen hjälper personer som inte hör.', True,
     'Alla filmer på sidan får textning, så att den som inte hör kan läsa vad som sägs.', '{字幕|じまく}があれば、{耳|みみ}が{聞|き}こえない{人|ひと}も{話|はな}の{内容|ないよう}を{読|よ}めます。'),
  ch('q5', 'inference', 'Varför testar Ali hur många förfrågningar servern klarar?', ['Många familjer söker skolplats samma vecka', 'Prototypen är för dyr', 'Texterna är inte lättlästa', 'Karin har gjort fel i frontend'],
     'En gång om året söker många familjer skolplats samma vecka.', '{年|ねん}に{一度|いちど}、たくさんの{家族|かぞく}が{同|おな}じ{週|しゅう}に{学校|がっこう}の{申|もう}し{込|こ}みをするので、サーバーがどれだけ{耐|た}えられるかを{確|たし}かめます。')])
conv = ('Ni pratar om webbplatser från kommuner och myndigheter.',
 ['Vilken myndighet eller kommun har du besökt på nätet? Var det lätt att hitta det du sökte?', 'Använder du textning när du tittar på filmer? På vilket språk?',
  'Skulle du hellre jobba med frontend eller backend? Varför?', 'Har du varit med om att en webbplats blev långsam för att många använde den samtidigt?'])
gk(166, 'kommunens-nya-webbplats', 'Kommunens nya webbplats', '{市|し}の{新|あたら}しいウェブサイト',
   'Lär dig förklara hur en webbplats byggs i två delar som arbetar tillsammans, och vad som krävs för att en offentlig webbplats ska fungera för alla.',
   'ウェブサイトが{協力|きょうりょく}して{動|うご}く{二|ふた}つの{部分|ぶぶん}でどのように{作|つく}られるか、そして{公共|こうきょう}のウェブサイトが{誰|だれ}にでも{使|つか}えるために{何|なに}が{必要|ひつよう}かを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['webb', 'programmering', 'tillgänglighet'],
   factSources=[('Webbplatser från myndigheter och kommuner i Sverige måste ha en tillgänglighetsredogörelse, och inspelade filmer ska ha textning.', 'Lag (2018:1937) om tillgänglighet till digital offentlig service; Myndigheten för digital förvaltning (digg.se)', 'årligen')])

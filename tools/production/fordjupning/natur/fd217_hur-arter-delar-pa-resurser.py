import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.resurs.1', explanation={'sv': 'En resurs är något som man kan använda, och ofta finns det inte hur mycket som helst av det. I naturen är mat, vatten, ljus och plats viktiga resurser. Man talar också om naturresurser, till exempel skog och olja.',
 'ja': '「resurs」は{使|つか}うことができるもので、たいていはかぎりなくあるわけではありません。{自然|しぜん}の{中|なか}では、{食|た}べ{物|もの}、{水|みず}、{光|ひかり}、{場所|ばしょ}が{大切|たいせつ}な{資源|しげん}です。{森|もり}や{石油|せきゆ}のような「naturresurser（{天然資源|てんねんしげん}）」という{言|い}い{方|かた}もします。'})
fix('s.generalist.1', examples=[{'sv': 'Räven är en generalist som klarar sig både i skogen och i staden.', 'ja': 'キツネは、{森|もり}でも{町|まち}でも{生|い}きていけるジェネラリストです。'},
 {'sv': 'Råttor är generalister som trivs nära människor.', 'ja': 'ネズミは、{人|ひと}の{近|ちか}くでよく{暮|く}らすジェネラリストです。'}],
    explanation={'sv': 'En generalist är motsatsen till en specialist. Den är inte bäst på något, men den kan använda många olika resurser. Därför klarar generalister sig ofta bra när miljön förändras. Rävar, korpar och råttor är typiska generalister. Ordet används också om människor som kan lite om många saker.',
 'ja': '「generalist（ジェネラリスト）」は「specialist」の{反対|はんたい}です。{何|なに}か{一|ひと}つがいちばん{得意|とくい}なわけではありませんが、いろいろな{資源|しげん}を{使|つか}えます。そのため、{環境|かんきょう}が{変|か}わってもうまく{生|い}きられることが{多|おお}いです。キツネ、ワタリガラス、ネズミが{代表的|だいひょうてき}な{例|れい}です。いろいろなことを{少|すこ}しずつ{知|し}っている{人|ひと}についても{使|つか}います。'})
fix('s.symbios.1', examples=[{'sv': 'Koraller och alger lever i symbios.', 'ja': 'サンゴと{藻|も}は{共生|きょうせい}しています。'},
 {'sv': 'Många svampar lever i symbios med träd.', 'ja': '{多|おお}くのきのこは{木|き}と{共生|きょうせい}しています。'}],
    explanation={'sv': 'Symbios betyder att två olika sorters liv lever nära varandra och båda får hjälp. Ett känt exempel finns i skogen: svampen får socker från trädets rötter, och trädet får vatten och näring från svampen. Ordet används mest i biologi, men man kan också säga att två personer eller företag lever i symbios.',
 'ja': '「symbios」は、{種類|しゅるい}のちがう{生|い}き{物|もの}がそばでくらし、おたがいに{得|とく}をすることです。よく{知|し}られた{例|れい}は{森|もり}の{中|なか}にあります。きのこは{木|き}の{根|ね}から{糖|とう}をもらい、{木|き}はきのこから{水|みず}や{栄養|えいよう}をもらいます。おもに{生物学|せいぶつがく}で{使|つか}いますが、{二人|ふたり}の{人|ひと}や{二|ふた}つの{会社|かいしゃ}が「{共生|きょうせい}している」と{言|い}うこともできます。'})
reading = ('Plats för många', [
 'I en svensk skog lever hundratals arter på samma plats. Alla behöver resurser som mat, vatten, ljus och plats att bo. Om två arter använder exakt samma resurser på samma sätt, konkurrerar de, och till slut brukar den ena ta över. Hur kan då så många arter samexistera?',
 'Ett svar är att arterna delar på tiden. Ormvråken och kattugglan äter båda möss. Men ormvråken är dagaktiv, och kattugglan är nattaktiv. De födosöker alltså vid olika tider på dygnet och kan dela på samma skog utan att störa varandra särskilt mycket.',
 'Ett annat svar är att arterna äter olika saker. Igelkotten är en insektsätare. Den letar efter insekter, maskar och sniglar i gräset. Räven är däremot en generalist. Den äter möss, fåglar, bär och till och med matrester från människor. Därför finns räven både i skogen och mitt i staden.',
 'Motsatsen till en generalist är en specialist. Vissa fjärilar lägger bara ägg på en enda sorts växt. Så länge växten finns klarar sig fjärilen bra, men om växten försvinner får den stora problem. Generalister klarar sig därför ofta bättre när miljön förändras.',
 'Arter kan också hjälpa varandra. I en symbios lever två arter tillsammans, och båda får fördelar. Många svampar lever i symbios med träd, och i varma hav lever koraller och små alger tillsammans. Även tång i Östersjön är viktig för andra arter, eftersom små fiskar och djur hittar både mat och skydd i den.'],
 [ch('q1', 'detail', 'Hur kan ormvråken och kattugglan dela på samma skog?', ['De letar efter mat vid olika tider', 'De äter olika saker', 'De bor i olika träd', 'De hjälper varandra'],
     'De födosöker alltså vid olika tider på dygnet och kan dela på samma skog utan att störa varandra särskilt mycket.', 'ノスリとモリフクロウは、{一日|いちにち}の{違|ちが}う{時間|じかん}に{餌|えさ}を{探|さが}すので、{同|おな}じ{森|もり}を{分|わ}け{合|あ}えます。'),
  tf('q2', 'detail', 'Kattugglan letar efter mat på dagen.', False,
     'Men ormvråken är dagaktiv, och kattugglan är nattaktiv.', 'モリフクロウは{夜行性|やこうせい}なので、{夜|よる}に{餌|えさ}を{探|さが}します。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Räven äter nästan allt. Den är en …”', ['generalist', 'specialist', 'insektsätare', 'symbios'],
     'Räven är däremot en generalist.', 'いろいろなものを{食|た}べる{動物|どうぶつ}は「generalist（ジェネラリスト）」です。'),
  ch('q4', 'inference', 'Vad händer troligen med en specialist om miljön förändras?', ['Den får svårt att klara sig', 'Den blir en generalist', 'Den börjar leva i symbios', 'Den blir nattaktiv'],
     'Så länge växten finns klarar sig fjärilen bra, men om växten försvinner får den stora problem.', 'スペシャリストは、{必要|ひつよう}なものがなくなると{困|こま}ります。'),
  tf('q5', 'inference', 'Om tången försvinner kan det bli svårare för små fiskar i Östersjön.', True,
     'Även tång i Östersjön är viktig för andra arter, eftersom små fiskar och djur hittar både mat och skydd i den.', '{小|ちい}さな{魚|さかな}は{海藻|かいそう}の{中|なか}で{餌|えさ}と{隠|かく}れ{場所|ばしょ}を{見|み}つけるので、{海藻|かいそう}がなくなると{困|こま}ります。')])
conv = ('Ni pratar om hur djur och växter delar på naturen.',
 ['Vilka dagaktiva och nattaktiva djur har du sett i Sverige eller Japan?', 'Är du själv mer av en generalist eller en specialist? Varför?',
  'Vilka djur har du sett i en stad?', 'Känner du till andra exempel på symbios i naturen?'])
fd(217, 'hur-arter-delar-pa-resurser', 'Hur arter delar på resurser', '{種|しゅ}はどのように{資源|しげん}を{分|わ}け{合|あ}うか',
   'Lär dig förklara hur många arter kan leva på samma plats, jämföra djur som äter olika saker eller är aktiva vid olika tider och beskriva hur arter kan hjälpa varandra.',
   '{多|おお}くの{種|しゅ}が{同|おな}じ{場所|ばしょ}で{生|い}きられる{理由|りゆう}を{説明|せつめい}し、{違|ちが}うものを{食|た}べたり{違|ちが}う{時間|じかん}に{活動|かつどう}したりする{動物|どうぶつ}を{比|くら}べ、{種|しゅ}どうしが{助|たす}け{合|あ}う{様子|ようす}を{描写|びょうしゃ}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'ekologi'])

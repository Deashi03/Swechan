import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.samlare.1', examples=[{'sv': 'Samlarna kom tillbaka med mycket bär.', 'ja': '{採集|さいしゅう}をする{人|ひと}たちは、たくさんのベリーを{持|も}って{戻|もど}ってきました。'}],
    usageNote={'sv': 'I dag betyder samlare oftast en person som samlar på saker, till exempel gamla böcker.',
               'ja': '{今日|こんにち}では、「samlare」はふつう{古|ふる}い{本|ほん}などを{集|あつ}める「コレクター」の{意味|いみ}で{使|つか}われます。'})
fix('s.samlare.2', defSv='En person som samlar på en viss sorts saker, till exempel gamla böcker eller leksaker.',
    defJa='{古|ふる}い{本|ほん}やおもちゃなど、ある{種類|しゅるい}の{物|もの}を{集|あつ}めている{人|ひと}。',
    examples=[{'sv': 'Min farfar är samlare och har över tusen gamla böcker.', 'ja': '{私|わたし}の{祖父|そふ}はコレクターで、{古|ふる}い{本|ほん}を{千冊|せんさつ}{以上|いじょう}{持|も}っています。'}])
fix('s.ätlig.1', examples=[
    {'sv': 'Alla bär i skogen är inte ätliga.', 'ja': '{森|もり}のベリーがすべて{食|た}べられるわけではありません。'},
    {'sv': 'Är den här svampen ätlig, eller blir man sjuk av den?', 'ja': 'このきのこは{食|た}べられますか、それとも{食|た}べると{病気|びょうき}になりますか。'}],
    explanation={'sv': 'Något som är ätligt kan man äta utan fara. Man använder ordet mest om växter, bär och svamp som man hittar i naturen. Svamp som inte är ätlig kan göra en människa mycket sjuk. Därför är det viktigt att veta vilka svampar som är ätliga innan man tar dem med hem.',
                 'ja': '「ätlig」は、{危険|きけん}なく{食|た}べられるという{意味|いみ}です。{主|おも}に{自然|しぜん}の{中|なか}で{見|み}つける{植物|しょくぶつ}、ベリー、きのこについて{使|つか}います。{食|た}べられないきのこは、{人|ひと}を{重|おも}い{病気|びょうき}にすることがあります。だから、きのこを{家|いえ}に{持|も}って{帰|かえ}る{前|まえ}に、どれが{食|た}べられるかを{知|し}っておくことが{大切|たいせつ}です。'})
fix('s.mammut.1', defSv='Ett mycket stort djur med långt hår och två långa, böjda tänder. Det levde under istiden.')
fix('s.överleva.1', defSv='Fortsätta att leva trots fara eller en svår situation.',
    explanation={'sv': 'Den som överlever lever kvar trots att något farligt har hänt, till exempel en sjukdom, ett krig eller en kall vinter. Man kan också säga att ett företag eller en tradition överlever.',
                 'ja': '「överleva」は、{病気|びょうき}や{戦争|せんそう}、{寒|さむ}い{冬|ふゆ}など{危険|きけん}なことがあっても{生|い}き{続|つづ}けることです。{会社|かいしゃ}や{伝統|でんとう}が{生|い}き{残|のこ}る、と{言|い}うときにも{使|つか}います。'})
fix('s.inlandsis.1', examples=[
    {'sv': 'För länge sedan låg en inlandsis över hela Norden.', 'ja': '{昔|むかし}、{北欧|ほくおう}{全体|ぜんたい}を{厚|あつ}い{氷床|ひょうしょう}がおおっていました。'},
    {'sv': 'När inlandsisen försvann steg landet långsamt.', 'ja': '{氷床|ひょうしょう}がなくなると、{陸地|りくち}はゆっくりと{持|も}ち{上|あ}がりました。'}],
    explanation={'sv': 'En inlandsis är en mycket stor massa av is som täcker land, inte hav. Under istiden låg en inlandsis över Norden som på vissa ställen var flera kilometer tjock. I dag finns det en inlandsis på Grönland.',
                 'ja': '「inlandsis」は、{海|うみ}ではなく{陸地|りくち}をおおう、とても{大|おお}きな{氷|こおり}のかたまりです。{氷河期|ひょうがき}には{北欧|ほくおう}を{氷床|ひょうしょう}がおおい、{場所|ばしょ}によっては{厚|あつ}さが{数|すう}キロメートルもありました。{今日|こんにち}では、グリーンランドに{氷床|ひょうしょう}があります。'})
fix('s.klimat.1', examples=[
    {'sv': 'Klimatet på jorden blir varmare.', 'ja': '{地球|ちきゅう}の{気候|きこう}は{暖|あたた}かくなっています。'},
    {'sv': 'Japan har ett varmare klimat än Sverige.', 'ja': '{日本|にほん}はスウェーデンより{暖|あたた}かい{気候|きこう}です。'}])

reading = ('Att överleva under istiden', [
 'En istid är en mycket lång och kall tid. Under den senaste istiden låg en inlandsis över hela Norden. Isen var flera kilometer tjock på vissa ställen, så ingen kunde bo där. Längre söderut i Europa var det kallt och torrt, men där fanns det land utan is.',
 'Människorna där var jägare och samlare. De jagade stora djur, till exempel mammut. En mammut var mycket större än en människa och hade långt hår som skyddade mot kylan. Av djurens skinn gjorde man kläder och tält. Utan varma kläder hade ingen kunnat överleva vintern.',
 'Samlarna letade efter mat som växte i naturen, till exempel bär, nötter och rötter. Men allt som växer är inte ätligt. Därför måste man veta vilka växter som var farliga. Vid sjöar och floder kunde man också fiska.',
 'Klimat är hur vädret brukar vara på en plats under lång tid. Väder kan ändras från dag till dag, men klimatet ändras mycket långsamt. När klimatet blev varmare försvann isen, och istiden tog slut. Då kunde människor flytta norrut, och de första grupperna kom till Norden.',
 'Många stora djur dog ut efter istiden, till exempel mammuten. Människorna överlevde, eftersom de kunde äta många olika sorters mat: kött, fisk, bär och nötter.'],
 [ch('q1', 'detail', 'Varför kunde ingen bo i Norden under istiden?', ['Där låg en tjock inlandsis', 'Där fanns inga floder', 'Där var det för varmt', 'Där fanns det för många djur'],
     'Isen var flera kilometer tjock på vissa ställen, så ingen kunde bo där.', '{場所|ばしょ}によっては{氷|こおり}の{厚|あつ}さが{数|すう}キロメートルもあったので、だれも{住|す}めませんでした。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Ät inte svampen om du inte vet att den är …”', ['ätlig', 'tjock', 'kall', 'torr'],
     'Men allt som växer är inte ätligt.', '{食|た}べても{安全|あんぜん}なものは「ätlig（{食|た}べられる）」と{言|い}います。'),
  tf('q3', 'detail', 'Människorna gjorde kläder av djurens skinn.', True,
     'Av djurens skinn gjorde man kläder och tält.', '{動物|どうぶつ}の{皮|かわ}から{服|ふく}やテントを{作|つく}りました。'),
  ch('q4', 'inference', 'Varför överlevde människorna när mammuten dog ut?', ['De kunde äta många olika sorters mat', 'De bodde på inlandsisen', 'De behövde inga kläder', 'De slutade att jaga'],
     'Människorna överlevde, eftersom de kunde äta många olika sorters mat: kött, fisk, bär och nötter.', '{肉|にく}、{魚|さかな}、ベリー、ナッツなど、いろいろな{食|た}べ{物|もの}を{食|た}べることができたからです。'),
  tf('q5', 'inference', 'Människor kom till Norden innan klimatet blev varmare.', False,
     'Då kunde människor flytta norrut, och de första grupperna kom till Norden.', '{気候|きこう}が{暖|あたた}かくなって{氷|こおり}がなくなってから、{人々|ひとびと}は{北|きた}へ{移|うつ}り、{北欧|ほくおう}にやって{来|き}ました。')])
conv = ('Ni pratar om hur människor klarade sig under istiden.',
 ['Vad hade varit det svåraste med att leva under istiden, tror du?', 'Vilka bär och svampar i naturen vet du är ätliga?',
  'Vad är skillnaden mellan väder och klimat? Ge ett exempel.', 'Hur är klimatet där du kommer ifrån?'])
gk(8, 'mat-och-overlevnad-under-istiden', 'Mat och överlevnad under istiden', '{氷河期|ひょうがき}の{食|た}べ{物|もの}と{生存|せいぞん}',
   'Lär dig hur människor fick mat och klarade kylan under istiden, och hur ett varmare klimat gjorde det möjligt att flytta till Norden.',
   '{氷河期|ひょうがき}に{人々|ひとびと}がどのように{食|た}べ{物|もの}を{手|て}に{入|い}れ、{寒|さむ}さを{乗|の}り{越|こ}えたか、そして{気候|きこう}が{暖|あたた}かくなって{北欧|ほくおう}へ{移|うつ}り{住|す}めるようになったことを{学|まな}びます。',
   'B1', reading, conv, tags=['historia', 'förhistoria'],
   factSources=[('Under den senaste istiden låg en inlandsis över Norden, på sina ställen flera kilometer tjock.', 'Sveriges geologiska undersökning (sgu.se), ”Istiden”', 'aldrig'),
                ('Mammuten dog ut i större delen av sitt utbredningsområde när istiden tog slut.', 'Naturhistoriska riksmuseet, ”Mammut”', 'aldrig')])

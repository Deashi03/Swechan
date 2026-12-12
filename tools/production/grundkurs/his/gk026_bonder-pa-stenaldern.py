import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.röja.1', examples=[
    {'sv': 'Han röjde uppgifter om en patient.', 'ja': '{彼|かれ}は{患者|かんじゃ}についての{情報|じょうほう}を{漏|も}らしました。'},
    {'sv': 'Den som röjer hemliga uppgifter kan få ett straff.', 'ja': '{秘密|ひみつ}の{情報|じょうほう}を{漏|も}らした{人|ひと}は、{罰|ばつ}を{受|う}けることがあります。'}])
fix('s.svedjebruk.1', defSv='Ett gammalt sätt att odla: man bränner träden i en skog och odlar sedan på marken.',
    defJa='{古|ふる}い{農業|のうぎょう}のやり{方|かた}。{森|もり}の{木|き}を{焼|や}き、そのあとの{土地|とち}で{作物|さくもつ}を{育|そだ}てる。',
    explanation={'sv': 'Vid svedjebruk röjde man först ett område och brände sedan träden och grenarna. Det som var kvar efter elden gjorde jorden bördig, så att säden växte bra. Efter några år blev jorden sämre, och då flyttade man till ett nytt område. I Sverige användes svedjebruk ända in på 1900-talet på vissa ställen.',
                 'ja': '「svedjebruk」では、まず{土地|とち}を{切|き}り{開|ひら}き、それから{木|き}や{枝|えだ}を{焼|や}きました。{燃|も}えたあとに{残|のこ}ったものが{土|つち}を{肥|こ}やすので、{穀物|こくもつ}がよく{育|そだ}ちました。{数年|すうねん}たつと{土|つち}がやせてくるので、{新|あたら}しい{場所|ばしょ}に{移|うつ}りました。スウェーデンでは、{地域|ちいき}によっては1900{年代|ねんだい}まで{焼畑|やきはた}が{行|おこな}われていました。'})
fix('s.årder.1', defSv='Ett enkelt verktyg av trä som man drar genom jorden, så att den blir lös innan man sår.',
    explanation={'sv': 'Ett årder är ett enkelt verktyg som man drar genom jorden. Det gör jorden lös men vänder den inte, som moderna verktyg gör. Årdret drogs av människor eller av djur, till exempel kor. Det användes i Norden från stenåldern och långt in i medeltiden.',
                 'ja': '「årder」は、{地面|じめん}の{中|なか}を{引|ひ}いていく{簡単|かんたん}な{道具|どうぐ}です。{土|つち}をやわらかくしますが、{現代|げんだい}の{道具|どうぐ}のように{土|つち}をひっくり{返|かえ}すことはしません。{人|ひと}や、{牛|うし}などの{動物|どうぶつ}が{引|ひ}きました。{北欧|ほくおう}では{石器時代|せっきじだい}から{中世|ちゅうせい}まで{長|なが}く{使|つか}われました。'})
fix('s.get.1', defSv='Ett djur som liknar ett litet får. Det ger mjölk och kött, och det klättrar gärna på berg.',
    defJa='{小|ちい}さな{羊|ひつじ}に{似|に}た{動物|どうぶつ}。{乳|ちち}と{肉|にく}がとれ、{山|やま}に{登|のぼ}るのが{得意|とくい}。')
fix('s.tämja.1', explanation={
    'sv': 'Att tämja ett djur betyder att man gör det vant vid människor. Under lång tid tämjde människor bland annat hundar, får, getter, kor och hästar. Efter mycket lång tid blev djuren annorlunda än de vilda djuren av samma slag. Man kan också säga att man tämjer en vild häst eller en katt.',
    'ja': '「tämja」は、{動物|どうぶつ}を{人|ひと}に{慣|な}れさせることです。{人々|ひとびと}は{長|なが}い{時間|じかん}をかけて、{犬|いぬ}、{羊|ひつじ}、ヤギ、{牛|うし}、{馬|うま}などを{飼|か}いならしました。とても{長|なが}い{時間|じかん}がたつうちに、{動物|どうぶつ}は{同|おな}じ{種類|しゅるい}の{野生|やせい}の{動物|どうぶつ}とは{違|ちが}うものになりました。{野生|やせい}の{馬|うま}や{猫|ねこ}を{飼|か}いならす、と{言|い}うときにも{使|つか}います。'})
fix('s.boskap.1', explanation={
    'sv': 'Boskap är ett ord för alla de djur som bönderna har på gården, framför allt kor men också får och getter. Ordet har ingen plural: man säger mycket boskap eller hela boskapen. Förr var boskapen det viktigaste som familjen ägde.',
    'ja': '「boskap」は、{農民|のうみん}が{農場|のうじょう}で{飼|か}う{動物|どうぶつ}、{特|とく}に{牛|うし}、そして{羊|ひつじ}やヤギをまとめて{表|あらわ}す{言葉|ことば}です。{複数形|ふくすうけい}はなく、「mycket boskap（たくさんの{家畜|かちく}）」「hela boskapen（{家畜|かちく}{全部|ぜんぶ}）」のように{言|い}います。{昔|むかし}は{家畜|かちく}が、{家族|かぞく}の{持|も}ち{物|もの}の{中|なか}でいちばん{大切|たいせつ}なものでした。'})
fix('s.överskott.2', explanation={
    'sv': 'Överskott betyder här att det finns mer av en vara än vad köparna vill ha. Då blir varan svår att sälja, och priset brukar sjunka. Motsatsen är brist. Ordet används också om pengar som blir över.',
    'ja': 'ここでの「överskott」は、{買|か}い{手|て}が{欲|ほ}しい{量|りょう}より{多|おお}くの{商品|しょうひん}があることです。そうなると{売|う}りにくくなり、{値段|ねだん}はふつう{下|さ}がります。{反対|はんたい}は「brist（{不足|ふそく}）」です。{余|あま}ったお{金|かね}についても{使|つか}います。'})
fix('s.överskott.1', defSv='Pengar som blir över när man har betalat allt som man måste betala.',
    defJa='{払|はら}わなければならないものをすべて{払|はら}った{後|あと}に{残|のこ}るお{金|かね}。',
    examples=[{'sv': 'Överskottet sparar vi till semestern.', 'ja': '{余|あま}ったお{金|かね}は{休暇|きゅうか}のために{貯|た}めます。'},
              {'sv': 'Om vi får ett överskott i år kan vi resa i sommar.', 'ja': '{今年|ことし}お{金|かね}が{余|あま}れば、この{夏|なつ}は{旅行|りょこう}できます。'}])
fix('s.överskott.3', defSv='Mer av ett ämne än vad som behövs när ämnen blandas och blir ett nytt ämne. Det som finns i överskott blir kvar efteråt.',
    defJa='{物質|ぶっしつ}が{混|ま}ざって{新|あたら}しい{物質|ぶっしつ}になるときに、{必要|ひつよう}な{量|りょう}より{多|おお}い{物質|ぶっしつ}。{多|おお}すぎた{分|ぶん}はあとに{残|のこ}る。',
    examples=[{'sv': 'Syret fanns i överskott, så en del blev kvar efteråt.', 'ja': '{酸素|さんそ}が{過剰|かじょう}にあったので、あとに{一部|いちぶ}が{残|のこ}りました。'},
              {'sv': 'Om man tillsätter syran i överskott blir vätskan sur.', 'ja': '{酸|さん}を{過剰|かじょう}に{加|くわ}えると、{液体|えきたい}は{酸性|さんせい}になります。'}])
fix('s.stenålder.1', defSv='Den första och längsta tiden i människans historia, när man gjorde verktyg av sten.')

reading = ('Bönder på stenåldern', [
 'Stenåldern är den första och längsta tiden i människans historia. Den kallas så eftersom människorna gjorde många verktyg av sten. Under den senare delen av stenåldern kom jordbruket till Norden, och många människor blev bönder.',
 'Först måste bönderna röja mark, eftersom det växte skog nästan överallt. Ofta använde de svedjebruk: de brände träden och odlade säd där skogen hade stått. Efter några år blev jorden sämre, och då röjde man ett nytt område.',
 'Innan man satte säden i jorden, gjorde man jorden lös med ett årder. Ett årder är ett enkelt verktyg av trä som man drar genom jorden. Det drogs av människor eller av kor.',
 'Bönderna hade också boskap: kor, får, getter och grisar. Människorna i Mellanöstern hade tämjt djuren långt tidigare, och bönderna tog dem med sig när jordbruket spred sig. Boskapen gav mjölk, kött och skinn.',
 'Säden malde man till mjöl på en malsten. Det var ett tungt arbete som tog lång tid varje dag. Om det hade växt mycket säd, fick bönderna ett överskott, alltså mer mat än de behövde just då. Då kunde de spara ett förråd av säd till vintern.'],
 [ch('q1', 'detail', 'Varför kallas stenåldern så?', ['Människorna gjorde många verktyg av sten', 'Människorna bodde i hus av sten', 'Det fanns många stenar i Norden', 'Människorna åt på stora stenar'],
     'Den kallas så eftersom människorna gjorde många verktyg av sten.', '{人々|ひとびと}が{多|おお}くの{道具|どうぐ}を{石|いし}で{作|つく}っていたので、そう{呼|よ}ばれます。'),
  tf('q2', 'detail', 'Vid svedjebruk brände man träden innan man odlade.', True,
     'Ofta använde de svedjebruk: de brände träden och odlade säd där skogen hade stått.', '{焼畑農業|やきはたのうぎょう}では、{木|き}を{焼|や}いて、{森|もり}だった{場所|ばしょ}で{穀物|こくもつ}を{育|そだ}てました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Kor, får och getter på en gård kallas med ett ord …”', ['boskap', 'förråd', 'årder', 'malsten'],
     'Bönderna hade också boskap: kor, får, getter och grisar.', '{牛|うし}、{羊|ひつじ}、ヤギなどの{家畜|かちく}をまとめて「boskap」と{言|い}います。'),
  ch('q4', 'inference', 'Varför röjde bönderna ett nytt område efter några år?', ['Jorden hade blivit sämre', 'De ville bo närmare havet', 'Djuren hade ätit upp all säd', 'De hade inga verktyg kvar'],
     'Efter några år blev jorden sämre, och då röjde man ett nytt område.', '{数年|すうねん}たつと{土|つち}がやせてくるので、{新|あたら}しい{土地|とち}を{切|き}り{開|ひら}きました。'),
  tf('q5', 'inference', 'Bönderna kunde alltid spara mat till vintern, hur lite säd det än hade växt.', False,
     'Om det hade växt mycket säd, fick bönderna ett överskott, alltså mer mat än de behövde just då.', '{穀物|こくもつ}がたくさん{育|そだ}ったときだけ{余|あま}りが{出|で}て、{冬|ふゆ}のために{蓄|たくわ}えることができました。')])
conv = ('Ni pratar om hur livet var för de första bönderna.',
 ['Vilket arbete tror du var tyngst för en bonde på stenåldern?', 'Vilka djur har bönder i ditt land i dag?',
  'Har du ett förråd av mat hemma? Vad finns i det?', 'Vad gör man med ett överskott av mat i dag?'])
gk(26, 'bonder-pa-stenaldern', 'Bönder på stenåldern', '{石器時代|せっきじだい}の{農民|のうみん}',
   'Lär dig hur de första bönderna i Norden skaffade mark, arbetade på åkern, höll djur och sparade mat till vintern.',
   '{北欧|ほくおう}の{最初|さいしょ}の{農民|のうみん}たちが、どのように{土地|とち}を{手|て}に{入|い}れ、{畑|はたけ}で{働|はたら}き、{家畜|かちく}を{飼|か}い、{冬|ふゆ}のために{食|た}べ{物|もの}を{蓄|たくわ}えたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'förhistoria', 'jordbruk'],
   factSources=[('Under bondestenåldern i Norden röjde man skog, ofta genom att bränna den, och odlade med årder; säden maldes på malstenar.', 'Statens historiska museer (historiska.se), ”Stenåldern”', 'aldrig'),
                ('Får och getter tämjdes först i Mellanöstern och kom till Europa med jordbruket.', 'Nationalencyklopedin, ”husdjur”', 'aldrig')])

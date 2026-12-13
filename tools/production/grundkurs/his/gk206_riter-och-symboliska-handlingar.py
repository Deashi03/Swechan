import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "gud", "helig" och "gåva" lärs ut först senare på vägen (gudom är känt sedan tiomodul 119);
# "drabbas", "stiga", "ingång" och "avlopp" är inte heller kända. Bön och meditation kommer i tiomodul 212.
fix('s.altare.1', defSv='Ett slags bord i ett tempel eller en kyrka, där man håller ceremonier eller lägger saker som man ger till en gudom.',
    defJa='{寺院|じいん}や{教会|きょうかい}にある{台|だい}のようなもの。そこで{儀式|ぎしき}を{行|おこな}ったり、{神|かみ}に{捧|ささ}げる{物|もの}を{置|お}いたりする。')
fix('s.offer.1', defSv='Något värdefullt som man ger till en gudom, till exempel mat, djur eller pengar.',
    defJa='{食|た}べ{物|もの}、{動物|どうぶつ}、お{金|かね}など、{神|かみ}に{捧|ささ}げる{価値|かち}のあるもの。',
    examples=[{'sv': 'Förr gav man offer till gudomarna för att få en god skörd.', 'ja': '{昔|むかし}は、よい{収穫|しゅうかく}を{願|ねが}って{神々|かみがみ}に{供物|くもつ}を{捧|ささ}げました。'},
              {'sv': 'Bönderna gav ett offer av säd till gudomarna.', 'ja': '{農民|のうみん}たちは{神々|かみがみ}に{穀物|こくもつ}を{捧|ささ}げました。'}],
    explanation={'sv': 'Offer har flera betydelser. Här betyder det något som man ger till en gudom. Ordet används också om en person som skadas i ett brott eller en olycka: Han blev offer för ett brott. Verbet är offra.',
                 'ja': '「offer」にはいくつかの{意味|いみ}があります。ここでは{神|かみ}に{捧|ささ}げるもののことです。{犯罪|はんざい}や{事故|じこ}で{傷|きず}ついた{人|ひと}も「offer（{被害者|ひがいしゃ}）」と{言|い}います：Han blev offer för ett brott.（{彼|かれ}は{犯罪|はんざい}の{被害者|ひがいしゃ}になった）。{動詞|どうし}は「offra」です。'})
fix('s.rökelse.1', explanation={'sv': 'Rökelse används i många religioner, både i tempel och i kyrkor. Röken som går upp mot himlen kan vara en bild för att man vänder sig till en gudom. I Japan tänder man rökelse vid gravar och vid ett litet altare i hemmet.',
    'ja': 'お{香|こう}は、{寺院|じいん}でも{教会|きょうかい}でも、{多|おお}くの{宗教|しゅうきょう}で{使|つか}われます。{空|そら}へ{立|た}ちのぼる{煙|けむり}は、{神|かみ}に{心|こころ}を{向|む}けることのたとえになることがあります。{日本|にほん}でも、お{墓|はか}や{仏壇|ぶつだん}でお{線香|せんこう}をあげます。'})
fix('s.rening.1', defSv='En ritual där man gör sig ren, till exempel med vatten, innan man går in i ett tempel eller är med i en ceremoni.',
    defJa='{寺院|じいん}に{入|はい}る{前|まえ}や{儀式|ぎしき}に{参加|さんか}する{前|まえ}に、{水|みず}などで{身|み}を{清|きよ}める{儀式|ぎしき}。',
    examples=[{'sv': 'Innan besökarna går in i templet gör de en enkel rening med vatten.', 'ja': '{参拝者|さんぱいしゃ}は{寺社|じしゃ}に{入|はい}る{前|まえ}に、{水|みず}で{簡単|かんたん}なお{清|きよ}めをします。'},
              {'sv': 'Rening med vatten är viktig i många religioner.', 'ja': '{水|みず}による{清|きよ}めは{多|おお}くの{宗教|しゅうきょう}で{大切|たいせつ}です。'}])
fix('s.rening.2', examples=[{'sv': 'Reningen av det smutsiga vattnet tar många timmar.', 'ja': '{汚|よご}れた{水|みず}の{浄化|じょうか}には{何時間|なんじかん}もかかります。'}])
fix('s.välsigna.1', defSv='Be om att en gudom ska skydda och hjälpa någon eller något, ofta med vissa ord eller rörelser.',
    defJa='{神|かみ}が{誰|だれ}かや{何|なに}かを{守|まも}り{助|たす}けてくれるように、{決|き}まった{言葉|ことば}や{動作|どうさ}で{願|ねが}うこと。',
    explanation={'sv': 'När en religiös ledare välsignar någon säger hon eller han vissa ord och gör ofta en rörelse med handen. Man kan välsigna människor, men också till exempel ett nytt hus, en båt eller maten. Enligt tron ska gudomen sedan skydda den personen eller saken.',
                 'ja': '{宗教|しゅうきょう}の{指導者|しどうしゃ}が{誰|だれ}かを{祝福|しゅくふく}するときは、{決|き}まった{言葉|ことば}を{唱|とな}え、{手|て}で{動作|どうさ}をすることがよくあります。{人|ひと}だけでなく、{新|あたら}しい{家|いえ}や{船|ふね}、{食事|しょくじ}なども{祝福|しゅくふく}します。{信仰|しんこう}では、{祝福|しゅくふく}を{受|う}けた{人|ひと}や{物|もの}は{神|かみ}に{守|まも}られるとされます。'})
fix('s.välsignelse.1', defSv='Ord eller en handling där man ber om en gudoms hjälp och skydd för någon.',
    defJa='{誰|だれ}かのために{神|かみ}の{助|たす}けと{守|まも}りを{願|ねが}う{言葉|ことば}や{行為|こうい}。')
fix('s.procession.1', explanation={'sv': 'I en procession bär man ofta religiösa föremål, bilder, ljus eller flaggor. Processioner finns i många religioner. I Japan bär man under många fester ett litet hus för en gudom genom gatorna, och det är också en sorts procession.',
    'ja': '{行列|ぎょうれつ}では、{宗教的|しゅうきょうてき}な{物|もの}や{像|ぞう}、ろうそく、{旗|はた}などを{運|はこ}ぶことがよくあります。{行列|ぎょうれつ}は{多|おお}くの{宗教|しゅうきょう}にあります。{日本|にほん}の{祭|まつ}りで{神輿|みこし}をかついで{町|まち}を{練|ね}り{歩|ある}くのも、{一種|いっしゅ}の{行列|ぎょうれつ}です。'})
fix('s.be.1', defSv='Tala till en gudom, med ord eller bara i tankarna.', defJa='{言葉|ことば}で、または{心|こころ}の{中|なか}で、{神|かみ}に{語|かた}りかけること。')

reading = ('Riter och symboliska handlingar', [
 'I alla religioner finns handlingar som har en symbolisk betydelse. Handlingen står för något mer än det man ser. Att tända ett ljus kan till exempel vara en bild för hopp.',
 'Många människor ber, alltså talar till en gudom, med ord eller bara i tankarna. I ett tempel eller en kyrka finns ofta ett altare, ett slags bord där man håller ceremonier. Förr gav man offer till gudomarna, till exempel mat, djur eller pengar. I många tempel tänder man också rökelse. Röken som går upp mot himlen kan vara en bild för att man vänder sig till gudomen.',
 'Vatten används ofta för rening. Man tvättar händerna, munnen eller hela kroppen innan man går in i ett tempel. Tanken är att man ska vara ren både i kroppen och i själen.',
 'En präst kan välsigna människor, ett nytt hus eller en båt. Hen säger vissa ord och gör ofta en rörelse med handen. Många ceremonier slutar med en välsignelse. Vid stora högtider går de troende ibland i en procession genom gatorna och bär ljus, bilder eller flaggor.',
 'Viktiga tider i livet firas ofta med övergångsriter: när ett barn föds, när en ung människa blir vuxen, när man gifter sig och när någon dör. I Japan firar man till exempel att unga människor blir vuxna med en särskild ceremoni.'],
 [ch('q1', 'usage', 'Vilket ord passar? ”Att tända ett ljus är en … handling.”', ['symbolisk', 'fattig', 'snabb', 'tung'],
     'Att tända ett ljus kan till exempel vara en bild för hopp.', '{何|なに}か{別|べつ}のものを{表|あらわ}す{行為|こうい}は「symbolisk（{象徴的|しょうちょうてき}な）」{行為|こうい}です。'),
  ch('q2', 'detail', 'Vad gav man förr som offer, enligt texten?', ['Mat, djur eller pengar', 'Rökelse och ljus', 'Böcker', 'Kläder'],
     'Förr gav man offer till gudomarna, till exempel mat, djur eller pengar.', '{昔|むかし}は{食|た}べ{物|もの}、{動物|どうぶつ}、お{金|かね}などを{神々|かみがみ}に{捧|ささ}げました。'),
  tf('q3', 'detail', 'Vid en rening använder man ofta vatten.', True,
     'Vatten används ofta för rening.', 'お{清|きよ}めにはよく{水|みず}が{使|つか}われます。'),
  ch('q4', 'inference', 'Vilket av följande är en övergångsrit?', ['Ett bröllop', 'En procession', 'Att tända rökelse', 'Att välsigna en båt'],
     'Viktiga tider i livet firas ofta med övergångsriter: när ett barn föds, när en ung människa blir vuxen, när man gifter sig och när någon dör.', '{結婚|けっこん}は{人生|じんせい}の{大切|たいせつ}な{節目|ふしめ}なので、{結婚式|けっこんしき}は{通過儀礼|つうかぎれい}です。'),
  tf('q5', 'inference', 'Vid en rening är det bara kroppen som ska bli ren.', False,
     'Tanken är att man ska vara ren både i kroppen och i själen.', '{体|からだ}だけでなく、{魂|たましい}も{清|きよ}らかにするという{考|かんが}え{方|かた}です。')])
conv = ('Ni pratar om religiösa handlingar som ni har sett eller varit med om.',
 ['Har du sett en procession, till exempel på en fest i Japan? Hur såg den ut?', 'Vilka övergångsriter är viktiga i ditt land?',
  'Vilka symboliska handlingar gör du själv, till exempel på nyår eller vid en grav?', 'Varför tror du att vatten används för rening i så många religioner?'])
gk(206, 'riter-och-symboliska-handlingar', 'Riter och symboliska handlingar', '{儀礼|ぎれい}と{象徴的|しょうちょうてき}な{行為|こうい}',
   'Lär dig tala om vad människor gör i religioner och vad handlingarna står för: att be och ge offer, att göra sig ren, att välsigna och att fira viktiga tider i livet.',
   '{宗教|しゅうきょう}の{中|なか}で{人々|ひとびと}が{何|なに}をし、その{行為|こうい}が{何|なに}を{表|あらわ}すかについて{話|はな}せるようになります。{祈|いの}ることや{供物|くもつ}を{捧|ささ}げること、{身|み}を{清|きよ}めること、{祝福|しゅくふく}すること、そして{人生|じんせい}の{大切|たいせつ}な{節目|ふしめ}を{祝|いわ}うことです。',
   'B2', reading, conv, tags=['religion', 'ritualer'],
   factSources=[('I Japan firas att unga blir myndiga med en ceremoni (seijinshiki) på vuxendagen i januari.', 'Japans regering (Cabinet Office), ”成人の日”', 'aldrig')])

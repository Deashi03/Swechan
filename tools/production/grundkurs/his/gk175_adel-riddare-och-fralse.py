import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "vittne", "avlägga", "gud", "sanning", "lojalitet" och "undersåte" lärs inte ut före modulen ("svära" är bara känt i "svära trohet").
fix('s.ed.1', examples=[
    {'sv': 'Han höll sin ed och stod på kungens sida hela livet.', 'ja': '{彼|かれ}は{誓|ちか}いを{守|まも}り、{生涯|しょうがい}{王|おう}の{側|がわ}に{立|た}ち{続|つづ}けました。'},
    {'sv': 'Hon fick lova på ed i domstolen att hon skulle säga det som var sant.', 'ja': '{彼女|かのじょ}は{法廷|ほうてい}で、{本当|ほんとう}のことを{話|はな}すと{宣誓|せんせい}しなければなりませんでした。'}],
    explanation={'sv': 'En ed är ett mycket starkt löfte, och den som bryter sin ed har gjort något allvarligt. Under medeltiden var en ed ofta en del av en religiös ceremoni. I dag finns eden kvar på några ställen, till exempel när någon i en domstol lovar att bara säga det som är sant.',
                 'ja': '「ed」はとても{強|つよ}い{約束|やくそく}で、それを{破|やぶ}ることは{重大|じゅうだい}なことです。{中世|ちゅうせい}には、{誓|ちか}いは{宗教的|しゅうきょうてき}な{儀式|ぎしき}の{一部|いちぶ}であることがよくありました。{今|いま}でも、{裁判所|さいばんしょ}で{本当|ほんとう}のことだけを{話|はな}すと{約束|やくそく}するときなど、いくつかの{場面|ばめん}に{宣誓|せんせい}が{残|のこ}っています。'})

reading = ('Adel, riddare och frälse', [
 'När en man blev vasall under medeltiden hölls en särskild ceremoni. Vasallen föll på knä framför sin länsherre, lade sina händer i hans och svor trohet mot honom. Eden var mycket viktig. Den som bröt den kunde förlora allt.',
 'Vasallen fick jord och beskydd i utbyte mot hjälp i krig. Många vasaller hörde till adeln, alltså de familjer som stod högst i samhället. En adelsman kunde i sin tur ge jord till riddare. En riddare red på en häst och hade en tung rustning av metall.',
 'Från början var länen inte ärftliga. Men många vasaller ville att deras barn skulle få behålla jorden, och med tiden blev det så. Adeln blev en grupp med egna privilegier, alltså rättigheter som andra inte hade. Ibland hade en stark vasall mer makt än kungen själv.',
 'I Sverige såg det lite annorlunda ut, och feodalismen blev aldrig lika stark. Omkring år 1280 bestämde kungen att de som kunde hjälpa honom i krig med häst och rustning skulle få skattefrihet. De kallades frälset. Alla andra fortsatte att betala skatt som vanligt. Ur frälset växte sedan den svenska adeln fram.'],
 [ch('q1', 'detail', 'Vad gjorde vasallen när han svor trohet?', ['Föll på knä och lade sina händer i länsherrens', 'Gav länsherren en rustning', 'Betalade skatt', 'Red bort på en häst'],
     'Vasallen föll på knä framför sin länsherre, lade sina händer i hans och svor trohet mot honom.', '{家臣|かしん}は{領主|りょうしゅ}の{前|まえ}にひざまずき、{自分|じぶん}の{両手|りょうて}を{領主|りょうしゅ}の{手|て}の{中|なか}に{置|お}いて、{忠誠|ちゅうせい}を{誓|ちか}いました。'),
  ch('q2', 'usage', 'Vilket uttryck passar? ”Han fick jord … hjälp i krig.”', ['i utbyte mot', 'i stället för', 'tillsammans med', 'på grund av'],
     'Vasallen fick jord och beskydd i utbyte mot hjälp i krig.', '{何|なに}かを{受|う}け{取|と}る{代|か}わりに{何|なに}かを{与|あた}えるときは「i utbyte mot（〜と{引|ひ}き{換|か}えに）」を{使|つか}います。'),
  tf('q3', 'detail', 'Länen var ärftliga redan från början.', False,
     'Från början var länen inte ärftliga.', '{領地|りょうち}は{最初|さいしょ}から{世襲|せしゅう}だったわけではなく、のちにそうなりました。'),
  ch('q4', 'inference', 'Varför fick frälset skattefrihet?', ['De hjälpte kungen i krig med häst och rustning', 'De var bönder', 'De ägde inga län', 'De byggde kyrkor'],
     'Omkring år 1280 bestämde kungen att de som kunde hjälpa honom i krig med häst och rustning skulle få skattefrihet.', '1280{年|ねん}ごろ、{馬|うま}と{鎧|よろい}で{戦争|せんそう}に{参加|さんか}できる{人|ひと}は{税|ぜい}を{免除|めんじょ}されることになりました。'),
  tf('q5', 'inference', 'Eden var inte särskilt viktig under medeltiden.', False,
     'Eden var mycket viktig. Den som bröt den kunde förlora allt.', '{誓|ちか}いはとても{大切|たいせつ}で、それを{破|やぶ}った{者|もの}はすべてを{失|うしな}うこともありました。')])
conv = ('Ni pratar om löften, makt och privilegier förr och nu.',
 ['Vilka löften ger man på ett högtidligt sätt i dag?', 'Japan hade samurajer. Vad liknar och vad skiljer dem från riddare?',
  'Vilka privilegier har vissa grupper i dag?', 'Är det rättvist att makt eller pengar är ärftliga? Varför eller varför inte?'])
gk(175, 'adel-riddare-och-fralse', 'Adel, riddare och frälse', '{貴族|きぞく}・{騎士|きし}・{免税身分|めんぜいみぶん}',
   'Lär dig hur en vasall lovade sin herre trohet, hur adeln fick sina privilegier och hur det svenska frälset uppstod.',
   '{家臣|かしん}がどのように{主君|しゅくん}に{忠誠|ちゅうせい}を{誓|ちか}ったか、{貴族|きぞく}がどのようにして{特権|とっけん}を{得|え}たか、そしてスウェーデンの{免税身分|めんぜいみぶん}（frälse）がどのように{生|う}まれたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'medeltiden', 'feodalism', 'sverige'],
   factSources=[('Genom Alsnö stadga (omkring 1280) fick de som gjorde rusttjänst för kungen skattefrihet; ur detta frälse växte adeln fram.', 'Nationalencyklopedin, ”Alsnö stadga”, ”frälse”', 'aldrig')])

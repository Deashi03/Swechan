import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Den nya världen före och efter Columbus', [
 'När Columbus hade seglat över Atlanten 1492 började man i Europa tala om den nya världen. Men för de människor som bodde där var världen inte ny. I Amerika fanns redan stora riken, städer och många olika folk.',
 'Det största riket i Sydamerika var Inkariket, högt uppe i Anderna. Människorna i Inkariket hade ingen skrift med bokstäver. I stället använde de en knutskrift, snören med knutar som visade tal, till exempel hur mycket säd som fanns i ett förråd. Det fanns inte heller några pengar. Bönderna betalade i stället med arbete: genom arbetsplikten byggde de vägar, broar och tempel åt staten under en del av året. Kungen sågs som son till solguden, och solen var rikets viktigaste gud.',
 'År 1532 kom en liten grupp spanska soldater till Inkariket. De tog kungen till fånga och krävde en stor lösensumma, ett rum fullt med guld och silver. Folket betalade, men kungen dödades ändå. Soldaternas vapen av stål var mycket starkare än de vapen av sten och obsidian, ett vasst svart glas från naturen, som många folk i Amerika använde.',
 'Längre norrut, i det som i dag är USA och Kanada, levde många ursprungsfolk. Fem folk kring de stora sjöarna bildade ett förbund och lovade att hjälpa varandra och lösa konflikter med samtal. När människor från Frankrike och England kom blev pälshandeln viktig. Folken bytte pälsar från bävrar och andra djur mot verktyg av metall, tyg och gevär.',
 'Men när fler nybyggare kom, ville de ha folkens mark. På 1830-talet beslutade USA om en tvångsförflyttning av flera folk från den södra och östra delen av landet. Tusentals dog på vägen västerut. Senare fick många folk bara bo på reservat, områden som staten bestämde åt dem.'],
 [ch('q1', 'detail', 'Vad visade knutskriften i Inkariket?', ['Tal, till exempel hur mycket säd som fanns', 'Bilder av gudar', 'Kartor över vägarna', 'Namn på kungarna'],
     'I stället använde de en knutskrift, snören med knutar som visade tal, till exempel hur mycket säd som fanns i ett förråd.', 'インカの{人々|ひとびと}は、{結|むす}び{目|め}のついたひも（キープ）で、{倉庫|そうこ}にある{穀物|こくもつ}の{量|りょう}などの{数|かず}を{表|あらわ}しました。'),
  ch('q2', 'usage', 'Hur betalade bönderna till staten i Inkariket?', ['Med arbete', 'Med guld', 'Med pälsar', 'Med kakaobönor'],
     'Bönderna betalade i stället med arbete: genom arbetsplikten byggde de vägar, broar och tempel åt staten under en del av året.', '{農民|のうみん}はお{金|かね}の{代|か}わりに{労働|ろうどう}で{支払|しはら}い、{一年|いちねん}の{一部|いちぶ}、{国|くに}のために{道|みち}や{橋|はし}や{神殿|しんでん}を{造|つく}りました。'),
  tf('q3', 'inference', 'Kungen blev fri när folket hade betalat lösensumman.', False,
     'Folket betalade, men kungen dödades ändå.', '{人々|ひとびと}は{身代金|みのしろきん}を{払|はら}いましたが、それでも{王|おう}は{殺|ころ}されました。'),
  ch('q4', 'detail', 'Vad fick ursprungsfolken i pälshandeln?', ['Verktyg av metall, tyg och gevär', 'Guld och silver', 'Mark i Europa', 'Hästar och kor'],
     'Folken bytte pälsar från bävrar och andra djur mot verktyg av metall, tyg och gevär.', '{先住民|せんじゅうみん}はビーバーなどの{毛皮|けがわ}を、{金属|きんぞく}の{道具|どうぐ}や{布|ぬの}、{銃|じゅう}と{交換|こうかん}しました。'),
  tf('q5', 'detail', 'Ett reservat var ett område som folken själva valde.', False,
     'Senare fick många folk bara bo på reservat, områden som staten bestämde åt dem.', '{居留地|きょりゅうち}は、{国|くに}が{先住民|せんじゅうみん}のために{決|き}めた{地域|ちいき}でした。')])
conv = ('Ni pratar om Amerika före och efter att människor från Europa kom.',
 ['Varför tror du att man i Europa kallade Amerika för den nya världen?', 'Hur kunde ett stort rike fungera utan skrift och pengar?',
  'Vad vet du om ursprungsfolk i Japan, till exempel ainu?', 'Hur borde man i dag minnas tvångsförflyttningarna?'])
fd(446, 'inkariket-och-nordamerikas-folk', 'Inkariket och Nordamerikas folk', 'インカ{帝国|ていこく}と{北|きた}アメリカの{先住民|せんじゅうみん}',
   'Lär dig förklara hur Inkariket fungerade utan skrift och pengar och vad som hände när soldaterna från Spanien kom. Du kan också beskriva hur livet förändrades för folken i Nordamerika när nybyggarna kom.',
   'インカ{帝国|ていこく}が{文字|もじ}もお{金|かね}もなしにどのように{成|な}り{立|た}っていたか、スペインの{兵士|へいし}が{来|き}て{何|なに}が{起|お}きたかを{説明|せつめい}できるようになります。また、{入植者|にゅうしょくしゃ}が{来|き}て{北|きた}アメリカの{先住民|せんじゅうみん}の{生活|せいかつ}がどう{変|か}わったかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'amerika', 'urfolk'])

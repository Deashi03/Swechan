import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "gud" och "helig" lärs ut först senare på vägen (gudom är känt sedan tiomodul 119); "budskap", "generation",
# "vegetarian", "fil" och "ladda" är inte heller kända. Texterna säger samma sak med kända ord.
fix('s.övertygelse.1', examples=[
    {'sv': 'Hon slutade äta kött av övertygelse.', 'ja': '{彼女|かのじょ}は{信念|しんねん}から{肉|にく}を{食|た}べるのをやめました。'},
    {'sv': 'Det är min övertygelse att alla barn ska få gå i skolan.', 'ja': 'すべての{子|こ}どもが{学校|がっこう}に{通|かよ}えるべきだというのが{私|わたし}の{信念|しんねん}です。'}])
fix('s.konvertera.1', explanation={'sv': 'Man konverterar till en religion: Han konverterade till islam. Ordet används också om datorer, till exempel när man konverterar ett dokument till en bild. När det gäller religion är det ett neutralt ord som inte säger om bytet är bra eller dåligt.',
    'ja': '「konvertera till（〜に{改宗|かいしゅう}する）」と{言|い}います。{例|れい}：{彼|かれ}はイスラム{教|きょう}に{改宗|かいしゅう}しました。この{言葉|ことば}はコンピューターについても{使|つか}い、たとえば{文書|ぶんしょ}を{画像|がぞう}に{変換|へんかん}するときに{使|つか}います。{宗教|しゅうきょう}について{使|つか}うときは、{改宗|かいしゅう}がよいか{悪|わる}いかを{表|あらわ}さない{中立的|ちゅうりつてき}な{言葉|ことば}です。'})
fix('s.konvertera.2', examples=[
    {'sv': 'Du kan konvertera dokumentet till en bild.', 'ja': 'その{文書|ぶんしょ}を{画像|がぞう}に{変換|へんかん}できます。'},
    {'sv': 'Dokumentet konverterades automatiskt när hon skickade det.', 'ja': '{彼女|かのじょ}が{送|おく}ったとき、{文書|ぶんしょ}は{自動的|じどうてき}に{変換|へんかん}されました。'}])
fix('s.from.1', usageNote={'sv': 'En troende är någon som har en religiös tro. From säger mer: att man tar sin tro på stort allvar och lever efter den.',
    'ja': '「troende」は{宗教的|しゅうきょうてき}な{信仰|しんこう}を{持|も}つ{人|ひと}のことです。「from」はそれ{以上|いじょう}に、{信仰|しんこう}をとても{真剣|しんけん}に{受|う}け{止|と}め、それに{従|したが}って{生|い}きていることを{表|あらわ}します。'})
fix('s.helig-skrift.1', defSv='En text eller en bok som de troende i en religion ser som särskilt viktig och värdefull.',
    defJa='ある{宗教|しゅうきょう}の{信者|しんじゃ}が、{特別|とくべつ}に{大切|たいせつ}で{価値|かち}があると{考|かんが}える{文書|ぶんしょ}や{書物|しょもつ}。',
    explanation={'sv': 'En helig skrift är en text som de troende ser som särskilt viktig, ofta för att de menar att den kommer från en gudom. Judendomens Tora och kristendomens Bibel är två exempel på heliga skrifter. Man använder ofta pluralformen: de heliga skrifterna.',
                 'ja': '{聖典|せいてん}は、{信者|しんじゃ}が{特別|とくべつ}に{大切|たいせつ}だと{考|かんが}える{文書|ぶんしょ}で、{多|おお}くの{場合|ばあい}、{神|かみ}から{来|き}たものだと{信|しん}じられています。ユダヤ{教|きょう}のトーラーやキリスト{教|きょう}の{聖書|せいしょ}がその{例|れい}です。「de heliga skrifterna（{聖典|せいてん}）」のように{複数形|ふくすうけい}でよく{使|つか}います。'})
fix('s.profet.1', defSv='En person som enligt en religion får ett meddelande från en gudom och berättar det för människorna.',
    defJa='ある{宗教|しゅうきょう}によれば、{神|かみ}からの{言葉|ことば}を{受|う}け{取|と}り、それを{人々|ひとびと}に{伝|つた}える{人|ひと}。',
    usageNote={'sv': 'En profet i religiös mening är framför allt någon som för vidare ett meddelande, inte någon som säger vad som ska hända i framtiden.',
               'ja': '{宗教的|しゅうきょうてき}な{意味|いみ}での「profet」は、{何|なに}よりも{神|かみ}の{言葉|ことば}を{伝|つた}える{人|ひと}であり、{未来|みらい}に{起|お}こることを{言|い}い{当|あ}てる{人|ひと}ではありません。'})
fix('s.uppenbarelse.1', defSv='När en gudom enligt en religion visar eller berättar något för människor som de inte kunde veta själva.',
    defJa='ある{宗教|しゅうきょう}によれば、{人間|にんげん}が{自分|じぶん}では{知|し}ることのできないことを{神|かみ}が{示|しめ}したり{伝|つた}えたりすること。',
    explanation={'sv': 'Många troende menar att deras heliga skrifter bygger på uppenbarelser, alltså att texten kommer från en gudom och inte bara från människor. I vardagen kan ordet också betyda att man plötsligt förstår något viktigt: Det var som en uppenbarelse!',
                 'ja': '{多|おお}くの{信者|しんじゃ}は、{自分|じぶん}たちの{聖典|せいてん}が{啓示|けいじ}にもとづいている、つまりその{文章|ぶんしょう}は{人間|にんげん}だけでなく{神|かみ}から{来|き}たものだと{考|かんが}えています。ふだんの{生活|せいかつ}では、{突然|とつぜん}{大切|たいせつ}なことがわかるという{意味|いみ}でも{使|つか}います。{例|れい}：まるで{啓示|けいじ}のようだった！'})
fix('s.muntlig-tradition.1', explanation={'sv': 'I en muntlig tradition lär sig människor berättelser, sånger och regler utantill och berättar dem för sina barn och barnbarn. Många heliga skrifter levde först länge i en muntlig tradition innan någon skrev ner dem. Muntliga traditioner finns också i dag, till exempel sagor som föräldrar berättar för sina barn.',
    'ja': '{口承|こうしょう}では、{人々|ひとびと}が{物語|ものがたり}や{歌|うた}やきまりを{暗記|あんき}し、{子|こ}どもや{孫|まご}に{語|かた}り{伝|つた}えます。{多|おお}くの{聖典|せいてん}は、{誰|だれ}かが{書|か}き{留|と}めるまで、{長|なが}い{間|あいだ}{口|くち}{伝|づた}えで{受|う}け{継|つ}がれていました。{口承|こうしょう}は{今|いま}もあり、たとえば{親|おや}が{子|こ}どもに{語|かた}る{昔話|むかしばなし}がそうです。'})

reading = ('Tro, tvivel och heliga skrifter', [
 'Människor som bekänner sig till en religion har ofta en stark övertygelse. De är säkra på att det religionen lär är sant. En from människa ber ofta och försöker leva som religionen lär. Men många troende har också tvivel ibland. De undrar om det de tror på verkligen är sant.',
 'En viktig fråga i många religioner är vad som händer när vi dör. En del religioner lär att det finns ett liv efter döden, till exempel i en himmel. Andra lär att man föds på nytt som en ny människa eller som ett djur.',
 'Nästan alla stora religioner har heliga skrifter. Judendomen har Tora, och kristendomen har Bibeln. Många troende menar att deras heliga skrifter bygger på uppenbarelser, alltså att en gudom har visat något för människorna. Enligt traditionen fick en profet ett meddelande från gudomen och berättade det för andra.',
 'Många texter fanns länge i en muntlig tradition innan någon skrev ner dem. Människor lärde sig berättelserna utantill och berättade dem för sina barn. Först senare skrevs de ner på papper.',
 'Ibland konverterar en människa, alltså byter religion. Det kan hända när man gifter sig eller när man har läst och tänkt länge. I Sverige har alla rätt att byta religion eller att inte ha någon religion alls.'],
 [ch('q1', 'detail', 'Vad gör en from människa, enligt texten?', ['Ber ofta och försöker leva som religionen lär', 'Byter religion', 'Skriver heliga skrifter', 'Tror inte på något'],
     'En from människa ber ofta och försöker leva som religionen lär.', '{信心深|しんじんぶか}い{人|ひと}はよく{祈|いの}り、{宗教|しゅうきょう}の{教|おし}えのとおりに{生|い}きようとします。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Han … till islam när han var trettio år.”', ['konverterade', 'flyttade', 'tvivlade', 'berättade'],
     'Ibland konverterar en människa, alltså byter religion.', '{宗教|しゅうきょう}を{変|か}えることは「konvertera（{改宗|かいしゅう}する）」です。「konvertera till islam」と{言|い}います。'),
  tf('q3', 'detail', 'Alla religioner lär att man kommer till en himmel efter döden.', False,
     'Andra lär att man föds på nytt som en ny människa eller som ett djur.', '{人間|にんげん}や{動物|どうぶつ}として{生|う}まれ{変|か}わると{教|おし}える{宗教|しゅうきょう}もあります。'),
  tf('q4', 'inference', 'Även troende människor kan ibland vara osäkra på sin tro.', True,
     'Men många troende har också tvivel ibland.', '{信者|しんじゃ}であっても、ときには{疑|うたが}いを{持|も}つことがあります。'),
  ch('q5', 'inference', 'Hur fördes många texter vidare innan någon skrev ner dem?', ['Människor berättade dem för sina barn', 'Profeterna skrev dem på datorn', 'De fanns bara i en bok', 'De glömdes bort'],
     'Människor lärde sig berättelserna utantill och berättade dem för sina barn.', '{人々|ひとびと}は{物語|ものがたり}を{暗記|あんき}し、{子|こ}どもたちに{語|かた}り{伝|つた}えました。')])
conv = ('Ni pratar om tro, tvivel och religiösa texter i Sverige och i Japan.',
 ['Vilka religiösa texter eller berättelser känner du till från Japan?', 'Tror du att det är vanligt att troende har tvivel? Varför?',
  'Vilka berättelser har du hört i en muntlig tradition, till exempel från din familj?', 'Varför tror du att en del människor konverterar?'])
gk(150, 'tro-tvivel-och-heliga-skrifter', 'Tro, tvivel och heliga skrifter', '{信仰|しんこう}・{疑|うたが}い・{聖典|せいてん}',
   'Lär dig tala om hur människor tror och tvivlar, vad religioner lär om döden och hur heliga skrifter enligt de troende har kommit till och förts vidare.',
   '{人々|ひとびと}がどのように{信|しん}じ、また{疑|うたが}うか、{宗教|しゅうきょう}が{死|し}について{何|なに}を{教|おし}えるか、そして{信者|しんじゃ}によれば{聖典|せいてん}がどのように{生|う}まれ、{受|う}け{継|つ}がれてきたかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['religion', 'heliga texter'],
   factSources=[('Tora är judendomens heliga skrift; Bibeln är kristendomens.', 'Nationalencyklopedin, ”Tora”, ”Bibeln”', 'aldrig'),
                ('I Sverige är religionsfriheten skyddad i grundlagen (regeringsformen).', 'Regeringsformen 2 kap. 1 §', 'årligen')])

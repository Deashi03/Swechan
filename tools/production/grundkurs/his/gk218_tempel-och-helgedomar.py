import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "gud", "helig", "gåva" och "staty" lärs ut först senare på vägen (gudom är känt); "rofylld", "avkoppling" och
# "dekorera" är inte heller kända. Reliker, vallfärdsorter och bönerum kommer i tiomodul 225.
fix('s.stillhet.1', usageNote={'sv': 'Stillhet är ett substantiv om tystnad och lugn omkring en. Man säger att man söker stillhet eller njuter av stillheten.',
    'ja': '「stillhet」は{周|まわ}りの{静|しず}けさや{落|お}ち{着|つ}きを{表|あらわ}す{名詞|めいし}です。「söka stillhet（{静|しず}けさを{求|もと}める）」「njuta av stillheten（{静|しず}けさを{楽|たの}しむ）」のように{使|つか}います。'})
fix('s.helgedom.1', defSv='En plats eller byggnad där man tillber en gudom, och som människor visar stor respekt.',
    defJa='{神|かみ}をあがめる{場所|ばしょ}や{建物|たてもの}で、{人々|ひとびと}が{深|ふか}く{敬|うやま}うところ。',
    explanation={'sv': 'Helgedom är ett brett ord för alla slags platser som en religion ser som särskilt viktiga: ett tempel, en kyrka, en grav, ett berg eller en källa. I svenska texter om Japan används helgedom ofta om de platser där man tillber gudomarna i den japanska folkreligionen.',
                 'ja': '「helgedom」は、{寺院|じいん}、{教会|きょうかい}、お{墓|はか}、{山|やま}、{泉|いずみ}など、{宗教|しゅうきょう}が{特別|とくべつ}に{大切|たいせつ}だと{考|かんが}えるあらゆる{場所|ばしょ}を{指|さ}す{広|ひろ}い{言葉|ことば}です。{日本|にほん}についてのスウェーデン{語|ご}の{文章|ぶんしょう}では、{日本|にほん}の{民間信仰|みんかんしんこう}の{神々|かみがみ}をまつる{場所|ばしょ}、つまり{神社|じんじゃ}を「helgedom」と{呼|よ}ぶことが{多|おお}いです。'})
fix('s.gudshus.1', defSv='En byggnad där människor samlas för att be och tillbe en gudom, till exempel en kyrka eller ett tempel.',
    defJa='{教会|きょうかい}や{寺院|じいん}のように、{人々|ひとびと}が{集|あつ}まって{祈|いの}り、{神|かみ}をあがめる{建物|たてもの}。')
fix('s.gudabild.1', defSv='En figur eller en bild som visar en gudom.', defJa='{神|かみ}の{姿|すがた}を{表|あらわ}した{像|ぞう}や{絵|え}。',
    explanation={'sv': 'Många religioner har gudabilder. I andra religioner, till exempel judendom och islam, gör man inga bilder av gudomen alls. Där har gudshusen ofta vackra mönster i stället.',
                 'ja': '{神像|しんぞう}を{持|も}つ{宗教|しゅうきょう}はたくさんあります。いっぽう、ユダヤ{教|きょう}やイスラム{教|きょう}のように、{神|かみ}の{姿|すがた}をまったく{表|あらわ}さない{宗教|しゅうきょう}もあり、そうした{宗教施設|しゅうきょうしせつ}には{代|か}わりに{美|うつく}しい{模様|もよう}があることがよくあります。'})
fix('s.offergåva.1', defSv='Något, till exempel mat, blommor eller pengar, som man ger till en gudom eller lämnar vid en plats som är viktig i en religion.',
    defJa='{食|た}べ{物|もの}、{花|はな}、お{金|かね}など、{神|かみ}に{捧|ささ}げたり、{宗教|しゅうきょう}で{大切|たいせつ}な{場所|ばしょ}に{置|お}いたりするもの。',
    examples=[{'sv': 'Framför gudabilden låg offergåvor av frukt och blommor.', 'ja': '{神像|しんぞう}の{前|まえ}には、{果物|くだもの}や{花|はな}のお{供|そな}え{物|もの}が{置|お}かれていました。'},
              {'sv': 'Hon lade en offergåva vid helgedomen.', 'ja': '{彼女|かのじょ}は{祠|ほこら}にお{供|そな}え{物|もの}を{置|お}きました。'}],
    explanation={'sv': 'Offergåva och offer betyder nästan samma sak, men offergåva låter mildare och används oftare om små saker som frukt, blommor eller ett mynt. I Japan lägger många ett mynt i en låda när de besöker ett tempel.',
                 'ja': '「offergåva」は「offer」とほぼ{同|おな}じ{意味|いみ}ですが、より{穏|おだ}やかな{響|ひび}きで、{果物|くだもの}や{花|はな}、{硬貨|こうか}などの{小|ちい}さなものによく{使|つか}います。{日本|にほん}でお{寺|てら}や{神社|じんじゃ}に{入|い}れるお{賽銭|さいせん}もその{一|ひと}つです。'})

reading = ('Platser för tro', [
 'I alla religioner finns det platser som människor visar stor respekt. Det kan vara ett stort tempel i en stad, en liten helgedom vid en väg eller ett berg, en flod eller en skog. Ett gudshus är en byggnad där människor samlas för att be.',
 'Gudshus ser olika ut. Många har en hög kupol eller ett högt torn som man ser på långt håll. Inne i ett gammalt tempel kan det finnas tunga pelare av sten.',
 'I en del tempel står en gudabild, och framför den lägger de troende offergåvor, till exempel frukt, blommor eller rökelse. I andra religioner, till exempel judendom och islam, gör man inga bilder av gudomen alls.',
 'När man går in i ett gudshus som besökare är det bra att veta vad som gäller. I många gudshus ska besökarna ta av sig skorna, till exempel i japanska tempel. Ofta ska man klä sig lugnt och tala tyst.',
 'Många söker sig till gudshus och helgedomar även om de inte är troende. Där finns en stillhet som är svår att hitta i en stad. Det är lättare att koncentrera sig och tänka, och många känner en inre frid.'],
 [ch('q1', 'detail', 'Vad lägger de troende framför en gudabild, enligt texten?', ['Offergåvor, till exempel frukt och blommor', 'Skor', 'Böcker', 'Pengar till besökarna'],
     'I en del tempel står en gudabild, och framför den lägger de troende offergåvor, till exempel frukt, blommor eller rökelse.', '{神像|しんぞう}の{前|まえ}には、{果物|くだもの}や{花|はな}やお{香|こう}などのお{供|そな}え{物|もの}を{置|お}きます。'),
  ch('q2', 'detail', 'Vad kan man ofta se på långt håll?', ['En hög kupol eller ett högt torn', 'En gudabild', 'En offergåva', 'Besökarnas skor'],
     'Många har en hög kupol eller ett högt torn som man ser på långt håll.', '{多|おお}くの{礼拝所|れいはいじょ}には、{遠|とお}くからも{見|み}える{高|たか}いドームや{塔|とう}があります。'),
  tf('q3', 'inference', 'Alla religioner har bilder av sina gudomar.', False,
     'I andra religioner, till exempel judendom och islam, gör man inga bilder av gudomen alls.', 'ユダヤ{教|きょう}やイスラム{教|きょう}のように、{神|かみ}の{姿|すがた}をまったく{表|あらわ}さない{宗教|しゅうきょう}もあります。'),
  ch('q4', 'usage', 'Vilket uttryck passar? ”Det är lättare att … i ett tyst rum.”', ['koncentrera sig', 'knäböja', 'tillbe', 'sova'],
     'Det är lättare att koncentrera sig och tänka, och många känner en inre frid.', '{静|しず}かな{場所|ばしょ}では「koncentrera sig（{集中|しゅうちゅう}する）」ことが{簡単|かんたん}になります。'),
  tf('q5', 'inference', 'Bara troende människor går till gudshus och helgedomar.', False,
     'Många söker sig till gudshus och helgedomar även om de inte är troende.', '{信者|しんじゃ}でなくても、{礼拝所|れいはいじょ}や{神社|じんじゃ}に{行|い}く{人|ひと}はたくさんいます。')])
conv = ('Ni pratar om platser för tro som ni har besökt.',
 ['Vilket tempel, vilken helgedom eller vilken kyrka har gjort starkast intryck på dig?', 'Vad gör du när du besöker en helgedom i Japan?',
  'Var hittar du stillhet och inre frid?', 'Vad bör en besökare tänka på i ett gudshus?'])
gk(218, 'tempel-och-helgedomar', 'Tempel och helgedomar', '{寺院|じいん}と{神社|じんじゃ}',
   'Lär dig tala om platser där människor tillber, hur de kan se ut, hur man uppför sig som besökare och varför också icke-troende söker sig dit.',
   '{人々|ひとびと}が{神|かみ}をあがめる{場所|ばしょ}について{話|はな}せるようになります。どのような{姿|すがた}をしているか、{訪|おとず}れるときどうふるまうか、そしてなぜ{信者|しんじゃ}でない{人|ひと}もそこへ{行|い}くのかを{学|まな}びます。',
   'B1', reading, conv, tags=['religion', 'byggnader'])

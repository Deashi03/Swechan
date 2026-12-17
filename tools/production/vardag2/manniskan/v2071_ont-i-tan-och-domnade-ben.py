import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.obehag.1', examples=[{'sv': 'Jag känner ett obehag i magen.', 'ja': 'おなかに{不快感|ふかいかん}があります。'},
                            {'sv': 'Efter maten kände han ett obehag i halsen.', 'ja': '{食後|しょくご}、{彼|かれ}はのどに{不快感|ふかいかん}を{覚|おぼ}えました。'}],
    explanation={'sv': 'Obehag är en känsla av att något inte är bra, utan att det gör riktigt ont. I kroppen kan det vara ett tryck eller en konstig känsla, till exempel i magen eller halsen. Ordet kan också användas om känslor, när man känner sig orolig eller inte tycker om en situation.',
                 'ja': '「obehag」は、{本当|ほんとう}に{痛|いた}いわけではないけれど、{何|なに}かがよくないという{感|かん}じです。{体|からだ}では、おなかやのどの{圧迫感|あっぱくかん}や{変|へん}な{感|かん}じのことがあります。{不安|ふあん}を{感|かん}じたり、ある{状況|じょうきょう}が{嫌|いや}だったりするときの{気持|きも}ちにも{使|つか}えます。'})
fix('s.tå.1', usageNote={'sv': 'Man har fem tår på varje fot. Den största tån heter stortå.',
    'ja': '{片足|かたあし}に{足|あし}の{指|ゆび}が5{本|ほん}あります。いちばん{大|おお}きい{指|ゆび}は「stortå（{足|あし}の{親指|おやゆび}）」といいます。'})
fix('s.stortå.1', examples=[{'sv': 'Jag har ont i stortån efter promenaden.', 'ja': '{散歩|さんぽ}のあと、{足|あし}の{親指|おやゆび}が{痛|いた}いです。'}])

reading = ('Flaggan vid stugan', [
 'Det är midsommar, och Johan och hans familj är i sin stuga på landet. På morgonen vill Johan hissa flaggan. Han är sen och rusar ut i trädgården utan skor.',
 'Vid flaggstången slår han stortån i en sten. – Aj! skriker han. Det är mycket smärtsamt. Han sätter sig i gräset och tittar på foten. Tån är röd, och det bultar i den.',
 'Hans fru Lena kommer ut med en kall handduk. – Det är nog inget farligt, säger hon. Men gå inte mer på den i dag. Lena hissar flaggan själv.',
 'På eftermiddagen går familjen till en äng för att dansa runt midsommarstången. Johan har en ryggsäck med mat och kaffe som han bär på ryggen. Det gör inte så ont längre, men han känner ett obehag i foten när han går.',
 'Vid ängen sitter Johan länge på marken med benen under sig. När han ska resa sig har benet domnat. Först känner han ingenting, och sedan får han myrkrypningar i hela benet. – Det här är inte min dag, skrattar han.',
 ], [
  ch('q1', 'detail', 'Vad vill Johan göra på morgonen?', ['Hissa flaggan', 'Laga frukost', 'Bada i sjön', 'Klippa gräset'],
     'På morgonen vill Johan hissa flaggan.', '{朝|あさ}、ヨハンは{旗|はた}を{揚|あ}げたいと{思|おも}っています。'),
  ch('q2', 'detail', 'Varför gör det ont i Johans fot?', ['Han slog stortån i en sten.', 'Han ramlade från en stol.', 'Han trampade på glas.', 'Han hade för små skor.'],
     'Vid flaggstången slår han stortån i en sten.', 'ヨハンは{旗|はた}ざおのそばで、{足|あし}の{親指|おやゆび}を{石|いし}にぶつけました。'),
  tf('q3', 'inference', 'Lena tror att Johan måste åka till sjukhuset.', False,
     '– Det är nog inget farligt, säger hon.', 'レーナは「たぶん{大|たい}したことはない」と{言|い}っています。'),
  ch('q4', 'usage', 'Vad betyder det att Johans ben har ”domnat”?', ['Han känner ingenting i det en stund.', 'Det gör mycket ont i det.', 'Det har blivit kallt.', 'Det har blivit rött.'],
     'Först känner han ingenting, och sedan får han myrkrypningar i hela benet.', '{最初|さいしょ}は{何|なに}も{感|かん}じず、そのあと{脚|あし}{全体|ぜんたい}がぴりぴりします。'),
  tf('q5', 'detail', 'Johan bär en ryggsäck till ängen.', True,
     'Johan har en ryggsäck med mat och kaffe som han bär på ryggen.', 'ヨハンは{食|た}べ{物|もの}とコーヒーの{入|はい}ったリュックを{背負|せお}っています。'),
 ])
conv = ('Ni pratar om små skador och konstiga känslor i kroppen.',
 ['Har du slagit tån någon gång? Vad hände?', 'Vad gör du när ett ben har domnat?', 'Hur beskriver du smärta för en läkare på svenska och på japanska?', 'Hissar man flaggor vid hus i Japan, som man ofta gör i Sverige?'])
v2(71, 'ont-i-tan-och-domnade-ben', 'Ont i tån och domnade ben', '{足|あし}の{指|ゆび}の{痛|いた}みとしびれた{脚|あし}',
   'Lär dig beskriva olika sorters smärta och konstiga känslor i kroppen, som när det bultar eller när ett ben domnar.',
   'ずきずきする{痛|いた}みや{脚|あし}のしびれなど、いろいろな{痛|いた}みや{体|からだ}の{変|へん}な{感|かん}じを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'kropp', 'hälsa'])

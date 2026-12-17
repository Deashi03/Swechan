import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En religion med många vägar', [
 'Hinduismen är den största religionen i Indien, och i dag finns det över en miljard hinduer i världen. Hinduismen har ingen grundare. Den har vuxit fram under flera tusen år, och de äldsta heliga texterna kallas Veda.',
 'Hinduer tror på många gudar och gudinnor. Tre av de viktigaste är Brahma, som skapar världen, Vishnu, som bevarar den, och Shiva, som förstör den så att något nytt kan börja. Många hinduer ser gudarna som olika sidor av en enda gudomlig kraft. Enligt hinduismen lever alla i ett kretslopp av återfödelse, och karman bestämmer nästa liv. Målet är att till slut bli fri från kretsloppet.',
 'Förr var samhället i Indien uppdelat i olika kaster. Kastsystemet bestämde vem man fick gifta sig med och vilket arbete man fick ha. De kastlösa räknades som lägst av alla. I dag är diskriminering förbjuden i lag, men kastsystemet påverkar fortfarande många människor.',
 'Det finns många olika sätt att vara hindu. Många hinduer är vegetarianer, och kon är ett heligt djur. Den största högtiden är Diwali, en ljusfest på hösten. Då tänder man små lampor och ljus i hemmen och i templen. Många gör också en vallfärd till staden Varanasi vid den heliga floden Ganges.',
 'Från Indien spreds också buddhismen. De första stuporna byggdes där, runda byggnader med en spets upptill, där man förvarade reliker efter Buddha. Längre österut, i Kina, Korea och Japan, utvecklades stupan till pagoden, ett högt torn med flera tak. I Tibet snurrar pilgrimer bönekvarnar och hänger färgglada böneflaggor i bergen. Tibets viktigaste andliga ledare, dalai lama, har bott i Indien sedan 1959.',
 ], [
  ch('q1', 'detail', 'Vad gör Vishnu enligt texten?', ['Han bevarar världen', 'Han skapar världen', 'Han förstör världen', 'Han dömer de döda'],
     'Tre av de viktigaste är Brahma, som skapar världen, Vishnu, som bevarar den, och Shiva, som förstör den så att något nytt kan börja.', '{世界|せかい}を{維持|いじ}します。', correct=0),
  ch('q2', 'usage', 'Vad bestämde kastsystemet förr?', ['Vem man fick gifta sig med och vilket arbete man fick ha', 'Vilken gud man skulle tro på', 'Var templen skulle byggas', 'Hur många barn man fick ha'],
     'Kastsystemet bestämde vem man fick gifta sig med och vilket arbete man fick ha.', '{結婚相手|けっこんあいて}と{仕事|しごと}を{決|き}めていました。', correct=1),
  ch('q3', 'detail', 'Var har dalai lama bott sedan 1959?', ['I Indien', 'I Tibet', 'I Japan', 'I Nepal'],
     'Tibets viktigaste andliga ledare, dalai lama, har bott i Indien sedan 1959.', 'チベットのもっとも{重要|じゅうよう}な{精神的|せいしんてき}{指導者|しどうしゃ}ダライ・ラマは、1959{年|ねん}からインドに{住|す}んでいます。', correct=2),
  tf('q4', 'detail', 'Hinduismen har en känd grundare, precis som buddhismen.', False,
     'Hinduismen har ingen grundare.', 'ヒンドゥー{教|きょう}には{開祖|かいそ}がいません。'),
  tf('q5', 'inference', 'Många hinduer äter inte kött.', True,
     'Många hinduer är vegetarianer, och kon är ett heligt djur.', '{多|おお}くのヒンドゥー{教徒|きょうと}は{菜食主義者|さいしょくしゅぎしゃ}で、{牛|うし}は{神聖|しんせい}な{動物|どうぶつ}です。'),
 ])
conv = ('Ni pratar om hinduismens traditioner och om hur de syns i världen i dag.',
 ['Vad vet du om Indien och hinduismen sedan tidigare?', 'Har du sett en pagod eller en stupa? Var?', 'Finns det en ”helig ko” i ditt land, något som ingen får kritisera?', 'Vilken ljusfest skulle du helst vilja fira?'])
fd(128, 'religioner-som-borjade-i-indien', 'Religioner som började i Indien', 'インドで{生|う}まれた{宗教|しゅうきょう}',
   'Lär dig berätta om hinduismens gudar och grundtankar, om kastsystemet förr och i dag och om hur buddhismen från Indien satte sina spår i Tibet och Östasien.',
   'ヒンドゥー{教|きょう}の{神々|かみがみ}と{基本的|きほんてき}な{考|かんが}え{方|かた}、{昔|むかし}と{今|いま}のカースト{制度|せいど}、そしてインドから{広|ひろ}まった{仏教|ぶっきょう}がチベットや{東|ひがし}アジアにどのような{跡|あと}を{残|のこ}したかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['historia', 'religion', 'hinduism', 'buddhism'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.slemhinna.1',
    examples=[{'sv': 'När man är förkyld blir slemhinnan i näsan röd och tjock.', 'ja': 'かぜをひくと、{鼻|はな}の{粘膜|ねんまく}が{赤|あか}く{厚|あつ}くなります。'},
              {'sv': 'På vintern blir slemhinnorna i näsan lätt torra.', 'ja': '{冬|ふゆ}は{鼻|はな}の{粘膜|ねんまく}が{乾|かわ}きやすくなります。'}],
    explanation={'sv': 'Slemhinnor finns på kroppens insida, där det är fuktigt: i munnen, näsan, ögonen och magen. De gör ett tunt slem som skyddar mot bakterier och smuts. Celler från slemhinnan i munnen är lätta att ta och titta på i mikroskop.',
                 'ja': '{粘膜|ねんまく}は、{口|くち}、{鼻|はな}、{目|め}、{胃|い}など、{体|からだ}の{内側|うちがわ}の{湿|しめ}ったところにあります。{薄|うす}い{粘液|ねんえき}を{出|だ}して、{細菌|さいきん}や{汚|よご}れから{体|からだ}を{守|まも}ります。{口|くち}の{粘膜|ねんまく}の{細胞|さいぼう}は{簡単|かんたん}に{取|と}れるので、{顕微鏡|けんびきょう}で{観察|かんさつ}するのによく{使|つか}われます。'})
fix('s.tops.1', examples=[{'sv': 'Topsarna ligger i en låda i badrummet.', 'ja': '{綿棒|めんぼう}は{浴室|よくしつ}の{箱|はこ}に{入|はい}っています。'}])
fix('s.jodlösning.1',
    defSv='En brun vätska. Den blir mörkblå på mat som potatis, ris och bröd.',
    defJa='{茶色|ちゃいろ}の{液体|えきたい}。ジャガイモ、{米|こめ}、パンのような{食|た}べ{物|もの}にふれると{濃|こ}い{青色|あおいろ}になる。',
    explanation={'sv': 'Med jodlösning kan man visa om det finns ett visst ämne i maten, ett ämne som det finns mycket av i potatis, ris och bröd. Man droppar lite jodlösning på till exempel en skiva potatis eller en bit bröd. Om det blir mörkblått eller nästan svart, finns ämnet där. På socker eller salt blir färgen inte blå.',
                 'ja': 'ヨウ{素|そ}{液|えき}を{使|つか}うと、ジャガイモ、{米|こめ}、パンに{多|おお}く{含|ふく}まれるある{物質|ぶっしつ}（でんぷん）が{食|た}べ{物|もの}にあるかを{調|しら}べられます。ジャガイモの{薄切|うすぎ}りやパンに{少|すこ}したらします。{濃|こ}い{青色|あおいろ}やほとんど{黒|くろ}になれば、その{物質|ぶっしつ}があります。{砂糖|さとう}や{塩|しお}では{青|あお}くなりません。'})
fix('s.mitokondrie.1',
    examples=[{'sv': 'Muskler som arbetar mycket har många mitokondrier.', 'ja': 'よく{働|はたら}く{筋肉|きんにく}には、ミトコンドリアがたくさんあります。'},
              {'sv': 'I mitokondrierna får cellen energi av socker och syre.', 'ja': 'ミトコンドリアで、{細胞|さいぼう}は{糖|とう}と{酸素|さんそ}からエネルギーを{得|え}ます。'}],
    explanation={'sv': 'Mitokondrier är små organeller med två hinnor, och den inre hinnan har många veck. Där använder cellen syre för att få energi ur socker och fett. Därför har celler som arbetar mycket, till exempel i musklerna, många mitokondrier. Mitokondrierna har också egna gener, och dem får man nästan alltid från sin mamma.',
                 'ja': 'ミトコンドリアは、{外側|そとがわ}の{膜|まく}と、ひだになった{内側|うちがわ}の{膜|まく}をもつ、{小|ちい}さな{細胞小器官|さいぼうしょうきかん}です。ここで{細胞|さいぼう}は{酸素|さんそ}を{使|つか}って、{糖|とう}や{脂肪|しぼう}からエネルギーを{取|と}り{出|だ}します。そのため、{筋肉|きんにく}のようによく{働|はたら}く{細胞|さいぼう}にはミトコンドリアがたくさんあります。ミトコンドリアは{自分|じぶん}の{遺伝子|いでんし}ももっていて、それはほとんどいつも{母親|ははおや}から{受|う}け{継|つ}ぎます。'})
reading = ('Våra egna celler', [
 'Sara läser biologi. I dag ska klassen titta på sina egna celler. Läraren ger alla en tops. Sara stryker topsen mot slemhinnan på insidan av kinden och lägger cellerna på ett objektglas.',
 'Cellerna är svåra att se. Därför droppar Sara lite färgämne på objektglaset. Nu syns cellkärnorna som mörka prickar. Sedan tittar klassen på en tunn bit potatis med jodlösning. Potatisen blir mörkblå. Färgen visar att potatisens celler är fulla av ett näringsämne som växten har sparat.',
 'Läraren förklarar att våra celler har en cellkärna och många mitokondrier. Mitokondrierna gör energi åt cellen av socker och syre. Socker och andra näringsämnen får vi från maten.',
 'Bakterier är annorlunda. De är prokaryoter, alltså organismer vars celler inte har någon cellkärna. De har inte heller några mitokondrier.',
 'Till sist berättar läraren om två särskilda celler. Äggcellen är kroppens största cell, och spermien är en av de minsta. Vid befruktningen blir de två cellerna en enda ny cell. Den cellen delar sig sedan många gånger. Så började vi alla som en enda cell.'],
 [ch('q1', 'detail', 'Var tar Sara cellerna med topsen?', ['På slemhinnan i kinden', 'På potatisen', 'På objektglaset', 'På handen'],
     'Sara stryker topsen mot slemhinnan på insidan av kinden och lägger cellerna på ett objektglas.', 'サラは{綿棒|めんぼう}でほおの{内側|うちがわ}の{粘膜|ねんまく}をこすって、{細胞|さいぼう}をとります。'),
  ch('q2', 'inference', 'Varför droppar Sara färgämne på objektglaset?', ['För att se cellerna bättre', 'För att döda bakterierna', 'För att ge cellerna energi', 'För att göra cellerna större'],
     'Nu syns cellkärnorna som mörka prickar.', '{色素|しきそ}をたらすと、{細胞核|さいぼうかく}が{黒|くろ}っぽい{点|てん}として{見|み}えるようになります。{細胞|さいぼう}をよく{見|み}るためです。'),
  tf('q3', 'detail', 'Bakterier har många mitokondrier.', False,
     'De har inte heller några mitokondrier.', '{細菌|さいきん}にはミトコンドリアがありません。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Protein och fett är två viktiga … i maten.”', ['näringsämnen', 'färgämnen', 'prokaryoter', 'slemhinnor'],
     'Socker och andra näringsämnen får vi från maten.', '{糖|とう}やほかの{栄養素|えいようそ}は{食|た}べ{物|もの}からとります。たんぱく{質|しつ}や{脂肪|しぼう}も{栄養素|えいようそ}です。'),
  tf('q5', 'inference', 'Varje människa var först en enda cell.', True,
     'Så började vi alla som en enda cell.', '{受精|じゅせい}でできた{一|ひと}つの{細胞|さいぼう}が{何度|なんど}も{分裂|ぶんれつ}するので、{人|ひと}はみな{一|ひと}つの{細胞|さいぼう}から{始|はじ}まりました。')])
conv = ('Ni pratar om biologi i skolan och om vad celler gör i kroppen.',
 ['Har du gjort en undersökning med mikroskop i skolan? Vad tittade ni på?', 'Vilken mat ger dig mycket energi, tycker du?',
  'Varför tror du att muskelceller har många mitokondrier?', 'Vad tycker du är mest förvånande med celler?'])
gk(83, 'att-undersoka-celler', 'Att undersöka celler', '{細胞|さいぼう}を{調|しら}べる',
   'Lär dig beskriva hur man undersöker celler i skolan, vad mitokondrierna gör och hur ett nytt liv börjar med en enda cell.',
   '{学校|がっこう}で{細胞|さいぼう}をどのように{調|しら}べるか、ミトコンドリアが{何|なに}をするか、そして{新|あたら}しい{命|いのち}が{一|ひと}つの{細胞|さいぼう}からどう{始|はじ}まるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'cellbiologi'])

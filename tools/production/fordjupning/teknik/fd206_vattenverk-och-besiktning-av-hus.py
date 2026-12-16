import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.vattentäkt.1', examples=[
 {'sv': 'Kommunen skyddar sin vattentäkt.', 'ja': '{市|し}は{水源|すいげん}を{守|まも}っています。'},
 {'sv': 'Staden har sin vattentäkt i en stor sjö norr om staden.', 'ja': 'その{町|まち}の{水源|すいげん}は、{町|まち}の{北|きた}にある{大|おお}きな{湖|みずうみ}です。'}],
 explanation={'sv': 'En vattentäkt är ett ställe där en stad eller en by hämtar sitt vatten, till exempel grundvatten ur marken eller vatten ur en sjö. Vattnet renas sedan och blir dricksvatten. Därför är det förbjudet att göra saker som kan smutsa ner vattnet nära en vattentäkt.',
 'ja': '「vattentäkt（{水源|すいげん}）」は、{町|まち}や{村|むら}が{水|みず}をとる{場所|ばしょ}です。たとえば{地下水|ちかすい}や{湖|みずうみ}の{水|みず}を{使|つか}います。その{水|みず}をきれいにして{飲|の}み{水|みず}にします。そのため、{水源|すいげん}の{近|ちか}くで{水|みず}を{汚|よご}すようなことをするのは{禁止|きんし}されています。'})
fix('s.ytvatten.1', defSv='Vatten i sjöar och älvar, alltså vatten som finns ovanpå marken.')
fix('s.råvatten.1', defSv='Vatten från en sjö eller från marken som ännu inte har blivit rent i vattenverket.',
 explanation={'sv': 'Råvatten är vattnet innan det har blivit rent, alltså när det kommer in i vattenverket. Man undersöker råvattnet för att veta hur mycket det behöver renas. Ordet används mest av dem som arbetar med vatten, till exempel i kommunen.',
 'ja': '「råvatten」は、{浄化|じょうか}される{前|まえ}の{水|みず}、つまり{浄水場|じょうすいじょう}に{入|はい}ってくるときの{水|みず}です。どのくらい{浄化|じょうか}が{必要|ひつよう}かを{知|し}るために、{原水|げんすい}を{調|しら}べます。おもに{市|し}の{職員|しょくいん}など、{水|みず}の{仕事|しごと}をする{人|ひと}が{使|つか}う{言葉|ことば}です。'})
reading = ('Kontroller som skyddar oss', [
 'Mycket av det vi tar för givet hemma bygger på kontroller som vi sällan ser. Två exempel är dricksvattnet i kranen och själva huset vi bor i.',
 'Dricksvattnet kommer från en vattentäkt. I Sverige kommer ungefär hälften av vattnet från grundvatten och hälften från ytvatten, alltså vatten i sjöar och älvar. Vattnet som kommer in i vattenverket kallas råvatten. Ytvatten blir lättare smutsigt och behöver därför renas mer än grundvatten.',
 'I vattenverket rinner vattnet först långsamt genom ett sandfilter, där smutsen fastnar mellan sandkornen. Sedan lyser starka lampor med UV-ljus på vattnet. Ljuset dödar bakterier och virus, men vattnet får ingen smak av det. Varje vecka tar man vattenprov på flera ställen, både i vattenverket och ute i ledningarna, för att vara säker på att vattnet går att dricka.',
 'Även ett nytt hus kontrolleras. För många byggen som kräver bygglov måste den som bygger ha en kontrollansvarig, en person med särskild utbildning som ser till att bygget följer reglerna. När huset är klart får ägaren skötselanvisningar som förklarar till exempel hur ofta man ska byta filter i ventilationen.',
 'Vissa fel märks först efter en tid. Därför görs en garantibesiktning innan garantitiden tar slut, oftast efter två år. Fel som hittas då måste byggföretaget rätta. Den som köper ett äldre hus kan i stället ha problem med dolda fel, alltså fel som köparen inte kunde se. Då kan säljaren behöva betala, men det är ofta svårt att visa att felet verkligen var dolt.'],
 [ch('q1', 'detail', 'Vad dödar UV-ljuset i vattenverket?', ['Bakterier och virus', 'Sand och smuts', 'Smaken i vattnet', 'Allt grundvatten'],
     'Ljuset dödar bakterier och virus, men vattnet får ingen smak av det.', '{紫外線|しがいせん}は{細菌|さいきん}やウイルスを{殺|ころ}しますが、{水|みず}に{味|あじ}はつきません。'),
  tf('q2', 'detail', 'Ytvatten behöver oftast renas mer än grundvatten.', True,
     'Ytvatten blir lättare smutsigt och behöver därför renas mer än grundvatten.', '{地表水|ちひょうすい}は{汚|よご}れやすいので、{地下水|ちかすい}よりも{多|おお}く{浄化|じょうか}する{必要|ひつよう}があります。'),
  ch('q3', 'usage', 'Vad kallas vattnet när det kommer in i vattenverket?', ['Råvatten', 'Ytvatten', 'Dricksvatten', 'Vattenprov'],
     'Vattnet som kommer in i vattenverket kallas råvatten.', '{浄水場|じょうすいじょう}に{入|はい}ってくる{水|みず}は「råvatten（{原水|げんすい}）」と{呼|よ}ばれます。'),
  ch('q4', 'inference', 'Varför görs en garantibesiktning?', ['Vissa fel syns först när man har bott en tid i huset', 'Kommunen vill ta vattenprov', 'Huset ska säljas', 'Den kontrollansvarige har ingen utbildning'],
     'Vissa fel märks först efter en tid.', 'ある{種|しゅ}の{欠陥|けっかん}は、しばらく{経|た}ってから{初|はじ}めてわかります。'),
  tf('q5', 'inference', 'Det är alltid enkelt för en köpare att få betalt för ett dolt fel.', False,
     'Då kan säljaren behöva betala, men det är ofta svårt att visa att felet verkligen var dolt.', 'その{場合|ばあい}、{売|う}り{手|て}が{支払|しはら}うこともありますが、{欠陥|けっかん}が{本当|ほんとう}に{隠|かく}れていたと{示|しめ}すのは{難|むずか}しいことが{多|おお}いです。')])
conv = ('Ni pratar om kontroller av dricksvatten och hus.',
 ['Dricker du vatten direkt ur kranen? Varför eller varför inte?', 'Var kommer dricksvattnet ifrån där du bor?',
  'Vad skulle du kontrollera om du köpte ett hus?', 'Har du hört talas om någon som hittade ett dolt fel? Vad hände?'])
fd(206, 'vattenverk-och-besiktning-av-hus', 'Vattenverk och besiktning av hus', '{浄水場|じょうすいじょう}と{家|いえ}の{検査|けんさ}',
   'Lär dig förklara hur dricksvatten renas och kontrolleras, och vilka kontroller som skyddar den som bygger eller köper ett hus.',
   '{飲|の}み{水|みず}がどのように{浄化|じょうか}・{検査|けんさ}されるか、そして{家|いえ}を{建|た}てる{人|ひと}や{買|か}う{人|ひと}を{守|まも}る{検査|けんさ}について{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'vatten', 'bygg'])

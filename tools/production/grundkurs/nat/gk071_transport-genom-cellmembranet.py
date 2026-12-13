import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.osmos.1',
    examples=[{'sv': 'Genom osmos går vattnet ut ur gurkan när man saltar den.', 'ja': 'キュウリに{塩|しお}をふると、{浸透|しんとう}によって{水|みず}が{外|そと}に{出|で}てきます。'},
              {'sv': 'När man lägger russin i vatten blir de större genom osmos.', 'ja': 'レーズンを{水|みず}につけると、{浸透|しんとう}によって{大|おお}きくなります。'}],
    explanation={'sv': 'Osmos är när vatten rör sig genom en halvgenomsläpplig hinna, till exempel ett cellmembran. Vattnet går till den sida där det finns mest salt eller socker, så att skillnaden blir mindre. Därför kommer det vatten ur grönsaker som man saltar, och därför blir russin större i vatten.',
                 'ja': '「osmos」は、{水|みず}が{半透性|はんとうせい}の{膜|まく}を{通|とお}って{移動|いどう}することです。{水|みず}は{塩|しお}や{糖|とう}が{多|おお}いほうへ{移|うつ}り、{濃|こ}さの{差|さ}を{小|ちい}さくしようとします。{塩|しお}をふった{野菜|やさい}から{水|みず}が{出|で}たり、レーズンを{水|みず}につけると{大|おお}きくなったりするのはそのためです。'})
fix('s.halvgenomsläpplig.1',
    examples=[{'sv': 'Cellmembranet är halvgenomsläppligt.', 'ja': '{細胞膜|さいぼうまく}は{半透性|はんとうせい}です。'},
              {'sv': 'Hinnan är halvgenomsläpplig, så bara små partiklar kommer igenom.', 'ja': 'その{膜|まく}は{半透性|はんとうせい}なので、{小|ちい}さな{粒子|りゅうし}しか{通|とお}れません。'}],
    explanation={'sv': 'Något som är halvgenomsläppligt släpper bara igenom vissa saker. Små partiklar, som vatten och syre, kommer igenom, men stora partiklar och salter stannar kvar. Cellmembranet är ett bra exempel.',
                 'ja': '「halvgenomsläpplig」なものは、ある{物|もの}だけを{通|とお}します。{水|みず}や{酸素|さんそ}のような{小|ちい}さな{粒子|りゅうし}は{通|とお}りますが、{大|おお}きな{粒子|りゅうし}や{塩|えん}は{通|とお}れません。{細胞膜|さいぼうまく}がそのよい{例|れい}です。'})
fix('s.diffusion.1',
    examples=[{'sv': 'Lukten av kaffe sprids i hela lägenheten genom diffusion.', 'ja': 'コーヒーのにおいは{拡散|かくさん}によって{部屋中|へやじゅう}に{広|ひろ}がります。'},
              {'sv': 'I varmt vatten går diffusionen snabbare än i kallt.', 'ja': '{温|あたた}かい{水|みず}では、{冷|つめ}たい{水|みず}より{速|はや}く{拡散|かくさん}します。'}],
    explanation={'sv': 'Diffusion beror på att små partiklar hela tiden rör sig. En droppe färg i ett glas vatten sprids långsamt ut tills hela glaset har samma färg, även om ingen rör om. Diffusionen går snabbare i varmt vatten än i kallt, eftersom partiklarna rör sig snabbare.',
                 'ja': '{拡散|かくさん}は、{小|ちい}さな{粒子|りゅうし}がいつも{動|うご}いていることによって{起|お}こります。コップの{水|みず}に{色|いろ}のついた{液体|えきたい}を{一滴|いってき}{落|お}とすと、{誰|だれ}もかき{混|ま}ぜなくても、ゆっくり{広|ひろ}がってコップ{全体|ぜんたい}が{同|おな}じ{色|いろ}になります。{粒子|りゅうし}が{速|はや}く{動|うご}くので、{冷|つめ}たい{水|みず}より{温|あたた}かい{水|みず}のほうが{速|はや}く{拡散|かくさん}します。'})
fix('s.passiv-transport.1', explanation={
    'sv': 'Vid passiv transport behöver cellen inte använda någon energi. Ämnena rör sig av sig själva från ett ställe där det finns mycket av dem till ett ställe där det finns lite, ungefär som en boll som rullar nedåt av sig själv. Diffusion och osmos är passiv transport.',
    'ja': '{受動輸送|じゅどうゆそう}では、{細胞|さいぼう}はエネルギーを{使|つか}いません。{物質|ぶっしつ}は、ボールがひとりでに{転|ころ}がり{落|お}ちるように、たくさんあるところから{少|すく}ないところへひとりでに{移動|いどう}します。{拡散|かくさん}と{浸透|しんとう}は{受動輸送|じゅどうゆそう}です。'})
fix('s.aktiv-transport.1', explanation={
    'sv': 'Vid aktiv transport flyttar cellen ämnen åt ”fel” håll, från lite till mycket. Det är som att bära en boll uppåt, och därför kostar det energi. Transportproteiner i cellmembranet arbetar då som små maskiner som flyttar ämnena. Nervceller använder till exempel mycket aktiv transport.',
    'ja': '{能動輸送|のうどうゆそう}では、{細胞|さいぼう}は{物質|ぶっしつ}を「{逆|ぎゃく}」の{方向|ほうこう}、つまり{少|すく}ないところから{多|おお}いところへ{運|はこ}びます。ボールを{持|も}って{上|うえ}へ{運|はこ}ぶようなものなので、エネルギーが{必要|ひつよう}です。このとき{膜|まく}の{輸送|ゆそう}たんぱく{質|しつ}は、{物質|ぶっしつ}を{運|はこ}ぶ{小|ちい}さな{機械|きかい}（ポンプ）のように{働|はたら}きます。たとえば{神経細胞|しんけいさいぼう}は{能動輸送|のうどうゆそう}をたくさん{使|つか}います。'})
fix('s.ta-upp-kropp.1', frame={'subject': 'Kroppen', 'complement': 'vatten'})
fix('s.skrumpna.1', defSv='Bli mindre och skrynklig, ofta för att vatten försvinner.')
reading = ('Salt, vatten och celler', [
 'Kenji gör japanska saltgurkor. Han skär gurkan i bitar och saltar dem. Efter en halvtimme ligger det vatten i skålen, och gurkbitarna har skrumpnat lite. – Var kommer vattnet ifrån? frågar hans dotter Elsa.',
 '– Från gurkans celler, säger Kenji. Runt varje cell finns ett cellmembran. Det är halvgenomsläppligt: vatten kommer igenom, men inte saltet. Vattnet går då ut till den sida där det finns mest salt. Det kallas osmos.',
 'Elsa skalar en apelsin, och snart luktar det apelsin i hela köket. – Det är diffusion, säger Kenji. Små partiklar sprider sig av sig själva från där det finns mycket till där det finns lite. Kroppen tar upp syre från luften på samma sätt. Det är passiv transport, och den kostar ingen energi.',
 'Men ibland måste cellen ta in ett ämne som det redan finns mycket av inne i cellen. Då använder den transportproteiner i cellmembranet och energi. Det kallas aktiv transport.',
 'Kenji berättar att sjukhus ofta ger patienter en saltlösning med lika mycket salt som i blodet. – Om man lägger röda blodkroppar i rent vatten, sväller de och kan gå sönder, säger han. I för salt vatten skrumpnar de i stället, precis som gurkan.'],
 [ch('q1', 'inference', 'Varför kom det vatten i skålen?', ['Vatten gick ut ur gurkans celler', 'Kenji hällde i vatten', 'Gurkan var gammal', 'Saltet blev till vatten'],
     '– Från gurkans celler, säger Kenji.', 'キュウリの{細胞|さいぼう}から{水|みず}が{出|で}てきたからです。'),
  ch('q2', 'usage', 'Vad betyder det att cellmembranet är halvgenomsläppligt?', ['Det släpper igenom vissa ämnen men inte andra', 'Det släpper igenom allt', 'Det släpper inte igenom något alls', 'Det är bara halvt så tjockt'],
     'Det är halvgenomsläppligt: vatten kommer igenom, men inte saltet.', 'ある{物質|ぶっしつ}は{通|とお}し、ほかの{物質|ぶっしつ}は{通|とお}さないという{意味|いみ}です。{水|みず}は{通|とお}りますが、{塩|しお}は{通|とお}りません。'),
  ch('q3', 'detail', 'Vad behöver cellen för aktiv transport?', ['Energi och transportproteiner', 'Bara salt', 'Ljus från solen', 'Mer socker i blodet'],
     'Då använder den transportproteiner i cellmembranet och energi.', 'エネルギーと{輸送|ゆそう}たんぱく{質|しつ}が{必要|ひつよう}です。'),
  tf('q4', 'detail', 'Röda blodkroppar kan gå sönder i rent vatten.', True,
     'Om man lägger röda blodkroppar i rent vatten, sväller de och kan gå sönder, säger han.', '{純粋|じゅんすい}な{水|みず}の{中|なか}では、{赤血球|せっけっきゅう}はふくらんで{壊|こわ}れることがあります。'),
  tf('q5', 'inference', 'Diffusion kostar cellen mycket energi.', False,
     'Det är passiv transport, och den kostar ingen energi.', '{拡散|かくさん}は{受動輸送|じゅどうゆそう}で、エネルギーはいりません。')])
conv = ('Ni pratar om salt, vatten och celler i köket.',
 ['Saltar du grönsaker innan du lagar mat? Vad händer med dem?', 'Varför tror du att man inte ska dricka vatten från havet?',
  'Kan du förklara skillnaden mellan passiv och aktiv transport med egna ord?', 'Har du fått saltlösning på sjukhus eller hos tandläkaren?'])
gk(71, 'transport-genom-cellmembranet', 'Transport genom cellmembranet', '{細胞膜|さいぼうまく}を{通|とお}る{輸送|ゆそう}',
   'Lär dig förklara hur vatten och andra ämnen går in i och ut ur celler, och vad som skiljer transport som kostar energi från transport som inte gör det.',
   '{水|みず}やほかの{物質|ぶっしつ}がどのように{細胞|さいぼう}に{出入|でい}りするか、そしてエネルギーを{使|つか}う{輸送|ゆそう}と{使|つか}わない{輸送|ゆそう}の{違|ちが}いを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'cellbiologi'])

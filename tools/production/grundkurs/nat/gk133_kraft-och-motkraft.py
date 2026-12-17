import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.förbli.1', explanation={
    'sv': 'Förbli betyder att något inte ändras, utan fortsätter att vara som det är. Ordet är lite formellt; i vardagen säger man oftare fortsätta att vara eller stanna. Man säger till exempel att en fråga förblir obesvarad eller att någon förblir lugn.',
    'ja': '「förbli」は、{何|なに}かが{変|か}わらずに{同|おな}じ{状態|じょうたい}であり{続|つづ}けることです。{少|すこ}しかたい{言葉|ことば}で、ふだんは「fortsätta att vara」や「stanna」と{言|い}うことが{多|おお}いです。「en fråga förblir obesvarad（{問|と}いが{答|こた}えのないままである）」「någon förblir lugn（{誰|だれ}かが{落|お}ち{着|つ}いたままでいる）」のように{使|つか}います。'})
fix('s.säkerhetsbälte.1', defSv='Ett band i bilen som håller fast en om det blir en olycka.',
    examples=[{'sv': 'Alla måste ha säkerhetsbälte, även de som sitter bak.', 'ja': '{後|うし}ろに{座|すわ}っている{人|ひと}も{全員|ぜんいん}、シートベルトをしなければなりません。'}])
fix('s.tvärbromsa.1', frame={'subject': 'Hon'},
    examples=[{'sv': 'Hon tvärbromsade när ett barn sprang ut framför bilen.', 'ja': '{車|くるま}の{前|まえ}に{子|こ}どもが{飛|と}び{出|だ}してきたので、{彼女|かのじょ}は{急|きゅう}ブレーキをかけました。'}])
fix('s.motkraft.1',
    examples=[{'sv': 'När du trycker på väggen trycker väggen tillbaka med en motkraft.', 'ja': '{壁|かべ}を{押|お}すと、{壁|かべ}も{同|おな}じ{大|おお}きさの{力|ちから}で{押|お}し{返|かえ}します。'},
              {'sv': 'När du hoppar från en liten båt, trycker du båten bakåt, och motkraften från båten skickar dig framåt.', 'ja': '{小|ちい}さなボートから{飛|と}び{降|お}りると、あなたはボートを{後|うし}ろに{押|お}し、ボートからの{反作用|はんさよう}があなたを{前|まえ}へ{押|お}し{出|だ}します。'}],
    explanation={'sv': 'Enligt Newtons tredje lag finns krafter alltid i par: kraft och motkraft. De är lika stora men pekar åt motsatt håll, och de verkar på två olika föremål. Därför tar de inte ut varandra. I vardagen kan motkraft också betyda en grupp eller en idé som arbetar emot något.',
                 'ja': 'ニュートンの{第三法則|だいさんほうそく}によると、{力|ちから}はいつも「kraft och motkraft（{作用|さよう}と{反作用|はんさよう}）」の{対|つい}になっています。{大|おお}きさは{同|おな}じで{向|む}きは{反対|はんたい}ですが、ふたつの{違|ちが}う{物|もの}にはたらくので、{打|う}ち{消|け}し{合|あ}いません。ふだんの{言葉|ことば}では、{何|なに}かに{対抗|たいこう}するグループや{考|かんが}え{方|かた}を「motkraft」と{言|い}うこともあります。'})
fix('s.raket.1', explanation={
    'sv': 'En raket drivs framåt av gas som sprutar ut bakåt med stor kraft. Raketer används för att skicka upp saker som ska kretsa runt jorden, men också som vapen. På nyår skjuter många i stället upp små, ofarliga raketer som lyser vackert.',
    'ja': '「raket」は、{後方|こうほう}へ{強|つよ}く{噴射|ふんしゃ}されるガスで{前|まえ}へ{進|すす}みます。{地球|ちきゅう}のまわりを{回|まわ}るもの（{人工衛星|じんこうえいせい}など）を{打|う}ち{上|あ}げるのに{使|つか}われますが、{武器|ぶき}にもなります。{新年|しんねん}には、きれいに{光|ひか}る{小|ちい}さくて{危|あぶ}なくないロケット（{花火|はなび}）を{上|あ}げる{人|ひと}も{多|おお}いです。'})
reading = ('Kraft och motkraft', [
 'Newtons första lag kallas tröghetslagen. Den säger att ett föremål i vila förblir i vila, om ingen kraft påverkar det. Ett föremål som rör sig fortsätter rakt fram med samma fart. Det låter konstigt, eftersom en boll på marken alltid stannar till slut. Men det beror på att friktionen och luften bromsar den.',
 'På is är friktionen liten. En sten som glider över isen kan därför fortsätta mycket långt innan den stannar. Utan friktion och luft skulle den aldrig stanna.',
 'Tröghetslagen märks också i trafiken. Om bilen tvärbromsar, stannar bilen, men kroppen fortsätter framåt. Därför ska alla i bilen ha säkerhetsbälte. Det är säkerhetsbältet som stoppar kroppen.',
 'Newtons tredje lag säger att krafter alltid kommer i par. Om du knuffar en vän på isen, åker ni båda iväg, men åt olika håll. Din vän känner din kraft, och du känner en lika stor motkraft. Samma sak händer när en simmare trycker ifrån mot kanten av bassängen.',
 'En raket fungerar på samma sätt. Den trycker ut het gas bakåt, och gasen trycker raketen framåt med en lika stor motkraft. Därför kan en raket röra sig även där det inte finns någon luft att trycka mot.'],
 [ch('q1', 'detail', 'Vad säger Newtons första lag om ett föremål i vila?', ['Det förblir i vila om ingen kraft påverkar det', 'Det börjar alltid glida', 'Det rör sig rakt fram', 'Det trycker tillbaka med en motkraft'],
     'Den säger att ett föremål i vila förblir i vila, om ingen kraft påverkar det.', '{力|ちから}がはたらかなければ、{止|と}まっている{物|もの}は{止|と}まったままです。'),
  tf('q2', 'inference', 'En sten som glider på is stannar till slut på grund av friktionen och luften.', True,
     'Utan friktion och luft skulle den aldrig stanna.', '{摩擦|まさつ}と{空気|くうき}がなければ{止|と}まらないので、{止|と}まるのはそれらのためです。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Simmaren … mot kanten och glider ut i vattnet.”', ['trycker ifrån', 'tvärbromsar', 'förblir', 'stannar'],
     'Samma sak händer när en simmare trycker ifrån mot kanten av bassängen.', '「trycka ifrån」は、{何|なに}かを{押|お}して{反対|はんたい}{側|がわ}へ{進|すす}み{出|だ}すことです。'),
  ch('q4', 'detail', 'Varför ska alla i bilen ha säkerhetsbälte?', ['Kroppen fortsätter framåt när bilen tvärbromsar', 'Bilen glider på isen', 'Säkerhetsbältet gör bilen snabbare', 'Luften bromsar bilen'],
     'Om bilen tvärbromsar, stannar bilen, men kroppen fortsätter framåt.', '{急|きゅう}ブレーキで{車|くるま}が{止|と}まっても、{体|からだ}は{前|まえ}へ{進|すす}み{続|つづ}けるからです。'),
  tf('q5', 'inference', 'En raket behöver luft för att kunna röra sig framåt.', False,
     'Därför kan en raket röra sig även där det inte finns någon luft att trycka mot.', 'ロケットはガスを{後|うし}ろに{押|お}し{出|だ}す{反作用|はんさよう}で{進|すす}むので、{空気|くうき}がなくても{動|うご}けます。')])
conv = ('Ni pratar om tröghet och motkraft i vardagen och i sport.',
 ['När har du märkt att kroppen fortsätter framåt när ett fordon bromsar?', 'Använder du alltid säkerhetsbälte, även på korta resor?',
  'Vilka sporter använder kraft och motkraft, till exempel när man trycker ifrån?', 'Har du sett en raket skjutas upp, på riktigt eller på film?'])
facts = [
 ('Newtons första lag (tröghetslagen): en kropp förblir i vila eller i likformig rätlinjig rörelse om ingen resulterande kraft verkar på den. Tredje lagen: varje kraft har en lika stor och motriktad motkraft som verkar på den andra kroppen.', 'Nationalencyklopedin, uppslaget ”Newtons rörelselagar”', 'aldrig'),
 ('En raket drivs av reaktionskraften från utströmmande gas och behöver ingen omgivande luft; därför fungerar raketmotorer i rymden.', 'Nationalencyklopedin, uppslaget ”raket”', 'aldrig'),
]
gk(133, 'kraft-och-motkraft', 'Kraft och motkraft', '{作用|さよう}と{反作用|はんさよう}',
   'Lär dig vad tröghet betyder i vardagen och i trafiken, och hur kraft och motkraft förklarar hur man kommer iväg på is, i vatten och i luften.',
   '{慣性|かんせい}が{日常|にちじょう}や{交通|こうつう}の{中|なか}で{何|なに}を{意味|いみ}するか、そして{作用|さよう}と{反作用|はんさよう}によって、{氷|こおり}の{上|うえ}や{水|みず}の{中|なか}、{空|そら}でどのように{進|すす}むかを{学|まな}びます。',
   'B1', reading, conv, tags=['fysik', 'mekanik'], factSources=facts)

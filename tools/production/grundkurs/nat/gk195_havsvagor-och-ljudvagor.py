import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.svallvåg.1',
    examples=[{'sv': 'Svallvågorna från den stora båten slog mot stranden.', 'ja': '{大|おお}きな{船|ふね}の{引|ひ}き{波|なみ}が{岸|きし}に{打|う}ち{寄|よ}せました。'},
              {'sv': 'Vid stranden finns en skylt om att man ska köra långsamt för att inte ge svallvågor.', 'ja': '{岸|きし}のそばに、{引|ひ}き{波|なみ}を{立|た}てないようにゆっくり{走|はし}るよう{求|もと}める{標識|ひょうしき}があります。'}],
    explanation={'sv': 'Svallvågor uppstår bakom och bredvid en båt som kör. Från en snabb båt kan de bli så stora att de skadar andra båtar och stränder. Därför finns det på många ställen i skärgården skyltar om att man ska köra långsamt för att inte ge svallvågor.',
                 'ja': '「svallvåg」は、{走|はし}っている{船|ふね}の{後|うし}ろや{横|よこ}にできる{波|なみ}です。{速|はや}い{船|ふね}からの{引|ひ}き{波|なみ}は、ほかの{船|ふね}や{岸|きし}を{傷|いた}めるほど{大|おお}きくなることがあります。そのため、{群島|ぐんとう}の{多|おお}くの{場所|ばしょ}に、{引|ひ}き{波|なみ}を{立|た}てないようにゆっくり{走|はし}るよう{求|もと}める{標識|ひょうしき}があります。'})
fix('s.vågbrytare.1', defSv='En lång vägg av sten i havet som skyddar en hamn mot stora vågor.')
fix('s.dyning.1', examples=[
    {'sv': 'Hon kände dyningen under båten.', 'ja': '{彼女|かのじょ}は{舟|ふね}の{下|した}にうねりを{感|かん}じました。'},
    {'sv': 'Det blåste inte, men en stark dyning fick båten att gunga.', 'ja': '{風|かぜ}はありませんでしたが、{強|つよ}いうねりで{舟|ふね}が{揺|ゆ}れました。'}])
fix('s.tsunami.1', defSv='En eller flera mycket stora vågor som kommer när botten av havet plötsligt rör sig, till exempel när jorden skakar.',
    defJa='{地震|じしん}などで{海|うみ}の{底|そこ}が{急|きゅう}に{動|うご}いたときに{起|お}こる、とても{大|おお}きな{波|なみ}。')
fix('s.förtätning.1', examples=[
    {'sv': 'Förtätningen gör att parken blir mindre.', 'ja': '{建物|たてもの}が{増|ふ}えるので、{公園|こうえん}が{小|ちい}さくなります。'},
    {'sv': 'Grannarna protesterar mot förtätningen av området.', 'ja': '{近所|きんじょ}の{人|ひと}たちは、その{地域|ちいき}の{高密度化|こうみつどか}に{反対|はんたい}しています。'}])
reading = ('Vågor i vatten och i luft', [
 'Vågor på havet kan ha många orsaker. När det blåser hårt långt ute på havet, bildas långa och jämna vågor som kallas dyning. Dyningen kan komma fram till kusten flera dagar senare, även när det inte blåser där.',
 'När vågorna når land, bryts de mot stranden och klipporna. Då blir det vita bränningar. Där det finns stora, jämna vågor kan man surfa. En båt som kör fort gör svallvågor, och därför ska man köra långsamt nära stranden. Vid många hamnar finns en vågbrytare som skyddar båtarna mot de stora vågorna.',
 'Den farligaste vågen är en tsunami. Den kan komma när botten av havet plötsligt rör sig, till exempel när jorden skakar. Ute på havet är en tsunami låg, men den har en mycket lång våglängd. När den når land, kan den bli många meter hög. Ordet kommer från japanska.',
 'Ljud är också vågor. En ljudkälla, till exempel en högtalare, svänger fram och tillbaka. När högtalaren rör sig framåt, trycker den ihop luften framför sig. Då bildas en förtätning, där trycket är lite högre än annars.',
 'Förtätningen rör sig bort från högtalaren, och nya förtätningar kommer efter. Så sprider sig ljudvågen åt alla håll. Det är inte luften som flyttar sig från ljudkällan till örat, utan bara rörelsen, precis som i en våg på vattnet.'],
 [ch('q1', 'detail', 'Vad kallas de långa, jämna vågor som kommer från en hård vind långt ute på havet?', ['Dyning', 'Bränningar', 'Svallvågor', 'Förtätningar'],
     'När det blåser hårt långt ute på havet, bildas långa och jämna vågor som kallas dyning.', '{遠|とお}くの{海|うみ}の{強|つよ}い{風|かぜ}でできる、{長|なが}くゆるやかな{波|なみ}を「dyning（うねり）」と{言|い}います。'),
  tf('q2', 'inference', 'Man kan se en dyning vid kusten även en dag när det inte blåser.', True,
     'Dyningen kan komma fram till kusten flera dagar senare, även när det inte blåser där.', 'うねりは{何日|なんにち}もあとに{届|とど}くので、{風|かぜ}がない{日|ひ}にも{見|み}られます。'),
  ch('q3', 'detail', 'Varför ska man köra långsamt med båt nära stranden?', ['För att inte göra stora svallvågor', 'För att det finns en vågbrytare där', 'För att andra ska kunna surfa', 'För att höra ljudet från land'],
     'En båt som kör fort gör svallvågor, och därför ska man köra långsamt nära stranden.', '{速|はや}く{走|はし}る{船|ふね}は{引|ひ}き{波|なみ}を{立|た}てるので、{岸|きし}の{近|ちか}くではゆっくり{走|はし}ります。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Musiken kommer ur en …”', ['högtalare', 'vågbrytare', 'förtätning', 'dyning'],
     'En ljudkälla, till exempel en högtalare, svänger fram och tillbaka.', '{音楽|おんがく}を{出|だ}すものは「högtalare（スピーカー）」です。'),
  tf('q5', 'inference', 'Luften från högtalaren flyttar sig ända fram till örat.', False,
     'Det är inte luften som flyttar sig från ljudkällan till örat, utan bara rörelsen, precis som i en våg på vattnet.', '{空気|くうき}そのものが{耳|みみ}まで{移動|いどう}するのではなく、{動|うご}きだけが{伝|つた}わります。')])
conv = ('Ni pratar om vågor vid havet och om ljud.',
 ['Har du sett stora bränningar eller någon som surfar?', 'Vet du vad man ska göra om det kommer en varning för tsunami?',
  'Var i ditt hem finns det högtalare, och vad lyssnar du på?', 'Varför tror du att ljud kan gå genom en vägg?'])
facts = [
 ('Dyning är vågor som har bildats av vind långt borta och som kan nå kusten när det är lugnt där. En tsunami uppstår oftast när havsbottnen rör sig vid en jordbävning; den har mycket lång våglängd och blir hög när den når grunt vatten. Ordet tsunami kommer från japanskan.', 'SMHI, ”Vågor” och ”Tsunami”; Nationalencyklopedin, uppslaget ”tsunami”', 'aldrig'),
 ('Ljud är en longitudinell våg av förtätningar och förtunningar i luften; luften svänger fram och tillbaka men förflyttas inte från ljudkällan till örat.', 'Nationalencyklopedin, uppslaget ”ljud”', 'aldrig'),
]
gk(195, 'havsvagor-och-ljudvagor', 'Havsvågor och ljudvågor', '{海|うみ}の{波|なみ}と{音波|おんぱ}',
   'Lär dig beskriva olika sorters vågor på havet och vid kusten, och hur ljud sprider sig som en våg genom luften.',
   '{海|うみ}や{海岸|かいがん}で{見|み}られるいろいろな{波|なみ}を{説明|せつめい}し、{音|おと}が{波|なみ}として{空気|くうき}の{中|なか}をどう{伝|つた}わるかを{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'vågor', 'ljud'], factSources=facts)

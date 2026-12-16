import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.termik.1', examples=[
 {'sv': 'Fåglarna cirklar i termiken över åkern.', 'ja': '{鳥|とり}たちは{畑|はたけ}の{上|うえ}のサーマルの{中|なか}を{輪|わ}を{描|えが}いて{飛|と}んでいます。'},
 {'sv': 'En solig dag i maj är det ofta bra termik över åkrarna.', 'ja': '5{月|がつ}の{晴|は}れた{日|ひ}には、{畑|はたけ}の{上|うえ}によいサーマルができることが{多|おお}いです。'}])
fix('s.segelflygplan.1', explanation={
 'sv': 'Ett segelflygplan är ett flygplan utan motor. Det dras upp i luften av ett annat flygplan eller med ett långt rep från marken, och sedan glider det långsamt nedåt. För att flyga länge letar piloten efter uppvindar och termik, som lyfter planet högre upp. Man kan lära sig att flyga segelflygplan på många platser i Sverige.',
 'ja': 'グライダーはエンジンのない{飛行機|ひこうき}です。ほかの{飛行機|ひこうき}や、{地上|ちじょう}からの{長|なが}いロープで{空|そら}に{引|ひ}き{上|あ}げられ、そのあとゆっくり{下|した}へ{滑|すべ}るように{飛|と}びます。{長|なが}く{飛|と}ぶために、パイロットは{上昇気流|じょうしょうきりゅう}やサーマルを{探|さが}し、それで{機体|きたい}をより{高|たか}く{持|も}ち{上|あ}げます。スウェーデンでは、{多|おお}くの{場所|ばしょ}でグライダーの{操縦|そうじゅう}を{習|なら}うことができます。'})
fix('s.ozonskikt.1', explanation={
 'sv': 'Ozonskiktet ligger ungefär 15–35 kilometer upp i stratosfären. Det tar upp det mesta av solens farliga strålning. På 1980-talet upptäckte forskarna att ozonskiktet hade blivit mycket tunt över Antarktis, eftersom vissa gaser från bland annat kylskåp förstörde ozonet. Länderna i världen förbjöd gaserna, och nu blir ozonskiktet långsamt tjockare igen.',
 'ja': 'オゾン{層|そう}は、{成層圏|せいそうけん}の{高|たか}さ{約|やく}15〜35キロメートルにあります。{太陽|たいよう}からの{有害|ゆうがい}な{放射|ほうしゃ}のほとんどを{吸収|きゅうしゅう}します。1980{年代|ねんだい}に、{冷蔵庫|れいぞうこ}などから{出|で}る{一部|いちぶ}のガスがオゾンを{壊|こわ}し、{南極|なんきょく}の{上空|じょうくう}でオゾン{層|そう}がとても{薄|うす}くなっていることがわかりました。{世界|せかい}の{国々|くにぐに}がそのガスを{禁止|きんし}したので、{今|いま}はオゾン{層|そう}が{少|すこ}しずつ{厚|あつ}くなっています。'})
reading = ('Luften i skikt', [
 'Atmosfären är luften runt jordklotet. Den består av flera skikt, som ligger över varandra ungefär som i en tårta. Varje skikt har sin egen temperatur och sitt eget namn.',
 'Det lägsta skiktet heter troposfären. Den går från marken upp till ungefär 8 kilometer längst i norr och söder och 16–18 kilometer vid ekvatorn. Här finns nästan all vattenånga, och därför bildas nästan alla moln här. Ju högre upp man kommer i troposfären, desto kallare blir det.',
 'När solen värmer marken stiger varm luft uppåt. En sådan uppvind kallas termik. Luften svalnar när den stiger, och på en viss höjd blir vattenångan till droppar. Där ligger molnbasen, molnets platta undersida. Ett segelflygplan har ingen motor, så piloten letar efter termik under molnen för att komma högre upp.',
 'Högst upp i troposfären blåser jetströmmen, ett smalt band av mycket stark vind från väster mot öster. Flygplan som flyger mot öster med jetströmmen kommer fram snabbare. För att mäta vind och temperatur på olika höjder skickar man upp väderballonger. De stiger tills luften är så tunn att de går sönder.',
 'Ovanför troposfären ligger stratosfären, ungefär 12–50 kilometer upp. Där finns nästan inga moln. I stratosfären finns också ozonskiktet, som tar upp det mesta av solens farliga UV-strålning. På 1980-talet blev det mycket tunt över Antarktis, men efter att länderna förbjöd vissa gaser blir det långsamt tjockare igen.'],
 [ch('q1', 'detail', 'Var bildas nästan alla moln?', ['I troposfären', 'I stratosfären', 'I ozonskiktet', 'Ovanför jetströmmen'],
     'Här finns nästan all vattenånga, och därför bildas nästan alla moln här.', '{対流圏|たいりゅうけん}には{水蒸気|すいじょうき}のほとんどがあるので、{雲|くも}のほとんどはそこでできます。'),
  ch('q2', 'usage', 'Vad kallas molnets platta undersida?', ['Molnbas', 'Termik', 'Skikt', 'Uppvind'],
     'Där ligger molnbasen, molnets platta undersida.', '{雲|くも}の{平|たい}らな{底|そこ}の{部分|ぶぶん}を「molnbas（{雲底|うんてい}）」と{言|い}います。'),
  tf('q3', 'inference', 'Ett segelflygplan kan komma högre upp utan motor.', True,
     'Ett segelflygplan har ingen motor, så piloten letar efter termik under molnen för att komma högre upp.', 'グライダーにはエンジンがありませんが、サーマルに{乗|の}ればより{高|たか}く{上|あ}がれます。'),
  tf('q4', 'detail', 'Jetströmmen blåser från öster mot väster.', False,
     'Högst upp i troposfären blåser jetströmmen, ett smalt band av mycket stark vind från väster mot öster.', 'ジェット{気流|きりゅう}は{西|にし}から{東|ひがし}へ{吹|ふ}きます。'),
  ch('q5', 'detail', 'Vad händer till sist med en väderballong?', ['Den går sönder', 'Den landar i havet', 'Den stannar i ozonskiktet', 'Den kommer tillbaka till marken hel'],
     'De stiger tills luften är så tunn att de går sönder.', '{空気|くうき}がとても{薄|うす}くなると、{気球|ききゅう}は{割|わ}れてしまいます。')])
conv = ('Ni pratar om atmosfären och om att flyga.',
 ['Har du flugit genom moln? Hur kändes det?', 'Skulle du vilja prova att flyga segelflygplan? Varför eller varför inte?',
  'Varför tror du att det är viktigt att skydda ozonskiktet?', 'Vad skulle du vilja mäta med en väderballong?'])
fd(48, 'atmosfarens-lager', 'Atmosfärens lager', '{大気|たいき}の{層|そう}',
   'Lär dig beskriva atmosfärens lägsta skikt och förklara hur uppvindar, moln och starka vindar högt uppe hänger ihop med väder och flyg.',
   '{大気|たいき}の{下|した}のほうの{層|そう}について{説明|せつめい}し、{上昇気流|じょうしょうきりゅう}や{雲|くも}、{上空|じょうくう}の{強|つよ}い{風|かぜ}が{天気|てんき}や{飛行|ひこう}とどう{関係|かんけい}するかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['meteorologi', 'atmosfär'])

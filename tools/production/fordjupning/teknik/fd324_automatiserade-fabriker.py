import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.obemannad.1', explanation={
 'sv': 'Obemannad betyder att ingen människa är med, varken som förare eller passagerare. Man talar om obemannade fartyg och obemannade flygplan. Om en butik eller en station inte har någon personal, säger man också att den är obemannad.',
 'ja': '「obemannad」は、{運転|うんてん}する{人|ひと}も{乗客|じょうきゃく}も{誰|だれ}も{乗|の}っていないという{意味|いみ}です。{無人|むじん}の{船|ふね}や{無人|むじん}の{飛行機|ひこうき}などに{使|つか}います。{店|みせ}や{駅|えき}に{働|はたら}く{人|ひと}がいない{場合|ばあい}も、「obemannad」と{言|い}います。'})
reading = ('Fabriken som styr sig själv', [
 'Industrin har länge försökt göra arbetet billigare och bättre. En viktig tanke är att undvika överproduktion, alltså att tillverka mer än kunderna vill köpa. Varor som ingen har beställt tar plats i lagret och kostar pengar. Därför försöker man bara tillverka det som kunderna faktiskt har beställt.',
 'Ett annat sätt är att standardisera arbetet. Man bestämmer det bästa sättet att göra varje moment och skriver ner det, så att alla gör likadant. Sedan arbetar man med ständiga förbättringar: alla som arbetar på golvet letar hela tiden efter små sätt att göra arbetet bättre. Tanken kommer från japansk bilindustri. Många små förändringar kan tillsammans ge stora besparingar.',
 'I dag gör robotar en stor del av arbetet. En robotarm kan lyfta, svetsa och måla, och den blir aldrig trött. Mellan maskinerna kör självkörande vagnar, som hittar vägen med hjälp av sensorer eller en linje på golvet.',
 'I en smart fabrik är alla maskiner uppkopplade och skickar data till varandra. Datorer använder dessa data för att planera arbetet, och maskinerna kan själva säga till när de behöver service. Många smarta fabriker har också en digital tvilling, en kopia av hela fabriken i datorn. Där kan man testa en ny produktionslinje utan risk, innan man bygger den på riktigt.',
 'Vissa fabriker kan till och med gå obemannade på natten, utan att någon människa är där. Det väcker en svår fråga: vad händer med arbetstillfällena? Vissa jobb försvinner när robotar tar över. Samtidigt skapas nya jobb, till exempel för dem som bygger, programmerar och servar robotarna. De nya jobben kräver ofta en annan utbildning än de gamla.'],
 [ch('q1', 'detail', 'Varför vill man undvika överproduktion?', ['Varorna tar plats och kostar pengar', 'Robotarna blir trötta', 'Kunderna vill ha fler varor', 'Fabriken blir obemannad'],
     'Varor som ingen har beställt tar plats i lagret och kostar pengar.', '{注文|ちゅうもん}されていない{商品|しょうひん}は{倉庫|そうこ}の{場所|ばしょ}を{取|と}り、お{金|かね}がかかるからです。'),
  ch('q2', 'usage', 'Vad gör man när man standardiserar ett arbete?', ['Bestämmer ett gemensamt sätt att göra det', 'Låter var och en göra som den vill', 'Flyttar arbetet till en robot', 'Slutar göra arbetet'],
     'Man bestämmer det bästa sättet att göra varje moment och skriver ner det, så att alla gör likadant.', '{標準化|ひょうじゅんか}とは、いちばんよいやり{方|かた}を{決|き}めて{書|か}き{留|と}め、{全員|ぜんいん}が{同|おな}じようにすることです。'),
  tf('q3', 'detail', 'Tanken med ständiga förbättringar kommer från japansk bilindustri.', True,
     'Tanken kommer från japansk bilindustri.', '{継続的改善|けいぞくてきかいぜん}の{考|かんが}え{方|かた}は、{日本|にほん}の{自動車産業|じどうしゃさんぎょう}から{来|き}ています。'),
  ch('q4', 'inference', 'Vad är fördelen med en digital tvilling?', ['Man kan testa förändringar utan risk', 'Den gör fabriken obemannad', 'Den ersätter alla robotar', 'Den tillverkar varor på natten'],
     'Där kan man testa en ny produktionslinje utan risk, innan man bygger den på riktigt.', 'デジタルツインの{中|なか}なら、{実際|じっさい}に{作|つく}る{前|まえ}に、{危険|きけん}なく{新|あたら}しいラインを{試|ため}せます。'),
  tf('q5', 'inference', 'Enligt texten försvinner alla jobb när fabrikerna blir smarta.', False,
     'Samtidigt skapas nya jobb, till exempel för dem som bygger, programmerar och servar robotarna.', 'なくなる{仕事|しごと}もありますが、ロボットを{作|つく}ったり{整備|せいび}したりする{新|あたら}しい{仕事|しごと}も{生|う}まれます。')])
conv = ('Ni pratar om robotar och automatisering i arbetslivet.',
 ['Vilka jobb tror du att robotar kommer att ta över de närmaste åren?', 'Vilka jobb tror du att en robot aldrig kan göra?',
  'Skulle du vilja arbeta i en smart fabrik? Varför eller varför inte?', 'Hur kan ett samhälle hjälpa dem som förlorar sitt jobb till en robot?'])
fd(324, 'automatiserade-fabriker', 'Automatiserade fabriker', '{自動化|じどうか}された{工場|こうじょう}',
   'Lär dig förklara hur fabriker arbetar för att minska slöseri, hur robotar och uppkopplade maskiner används och vad det betyder för jobben.',
   '{工場|こうじょう}が{無駄|むだ}を{減|へ}らすためにどう{取|と}り{組|く}んでいるか、ロボットやネットにつながった{機械|きかい}がどう{使|つか}われているか、そしてそれが{仕事|しごと}にとって{何|なに}を{意味|いみ}するかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['industri', 'automation'])

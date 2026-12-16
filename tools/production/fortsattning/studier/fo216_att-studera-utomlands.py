import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.studievisum.1', defSv='Ett tillstånd att resa in i ett land för att studera där.',
    defJa='{勉強|べんきょう}するためにその{国|くに}に{入|はい}ることができる{許可|きょか}。')
fix('s.smygreklam.1', explanation={'sv': 'Smygreklam är reklam som gömmer sig, till exempel en text som ser ut som en vanlig artikel eller en person som visar en vara på nätet utan att säga att hon har fått betalt. I Sverige är smygreklam förbjuden. Man ska alltid kunna förstå direkt att något är reklam. Ordet kommer från verbet smyga, som betyder att röra sig tyst så att ingen märker en.',
    'ja': '「smygreklam」は、{隠|かく}れた{広告|こうこく}です。たとえば、ふつうの{記事|きじ}のように{見|み}える{文章|ぶんしょう}や、お{金|かね}をもらったことを{言|い}わずにネットで{商品|しょうひん}を{見|み}せる{人|ひと}などです。スウェーデンではステルスマーケティングは{禁止|きんし}されています。{広告|こうこく}であることがすぐにわかるようにしなければなりません。{言葉|ことば}は、{誰|だれ}にも{気|き}づかれないように{静|しず}かに{動|うご}くという{意味|いみ}の{動詞|どうし}「smyga」から{来|き}ています。'})
fix('s.reklammärkning.1', explanation={'sv': 'Reklammärkning betyder att man visar att något är reklam. Enligt Konsumentverket ska det stå ”reklam” eller ”annons” tydligt och tidigt, så att man ser det innan man börjar läsa eller titta. Det räcker inte med en liten text längst ner eller bara en hashtagg på engelska. Reglerna gäller också den som har fått varor gratis och visar dem på nätet.',
    'ja': '「reklammärkning」は、{広告|こうこく}であることを{示|しめ}すことです。スウェーデン{消費者庁|しょうひしゃちょう}によると、{読|よ}んだり{見|み}たりし{始|はじ}める{前|まえ}にわかるように、「reklam（{広告|こうこく}）」や「annons（{広告|こうこく}）」とはっきり、{早|はや}めに{書|か}かなければなりません。{一番下|いちばんした}の{小|ちい}さな{文字|もじ}や、{英語|えいご}のハッシュタグだけでは{足|た}りません。{商品|しょうひん}を{無料|むりょう}でもらってネットで{紹介|しょうかい}する{人|ひと}にも、この{規則|きそく}が{当|あ}てはまります。'})

reading = ('Hemma igen', [
 'Jonas är 24 år och har just kommit hem efter två år som utlandsstudent i USA. Han har tagit en masterexamen i havsbiologi. – Det var den bästa tiden i mitt liv, säger han.',
 'Det var dyrt att studera utomlands. Studieavgiften var hög, men Jonas fick studiemedel från CSN. Han behövde också ett studievisum. Universitetet hade språkkrav, så han gjorde ett språktest i engelska innan han sökte.',
 'Det första halvåret var svårt. Han bodde i en studentkorridor med studenter från tolv länder. Ibland fanns det en språkbarriär i köket, och han fick en liten kulturchock. På kvällarna hade han ofta hemlängtan. Men efter några månader började han anpassa sig.',
 'Nu ska Jonas söka jobb i Sverige. Alla länder erkänner inte alla utländska examina, men hans masterexamen räknas som en svensk. Kurser från en kortare utlandsvistelse kan man ofta tillgodoräkna i en svensk examen.',
 'Hans syster Sofia läser nu i Japan och skriver om sitt liv där på nätet. – Det är ett bra sätt att vidga sina vyer, både för mig och för dem som läser, säger hon. En språkskola har erbjudit henne en gratis kurs om hon skriver om den. Men enligt marknadsföringslagen måste hon då ha en tydlig reklammärkning, till exempel ordet ”reklam” först i texten. Annars blir det smygreklam, och det är förbjudet i Sverige.',
 ], [
 ch('q1', 'detail', 'Hur betalade Jonas för att studera?', ['Med studiemedel från CSN', 'Med ett stipendium från USA', 'Hans föräldrar betalade allt', 'Universitetet var avgiftsfritt'],
    'Studieavgiften var hög, men Jonas fick studiemedel från CSN.',
    'CSNの{学資援助|がくしえんじょ}を{受|う}けました。', correct=2),
 ch('q2', 'detail', 'Varför gjorde Jonas ett språktest?', ['Universitetet hade språkkrav', 'Han ville bli lärare', 'Han behövde ett körkort', 'Han skulle flytta till Japan'],
    'Universitetet hade språkkrav, så han gjorde ett språktest i engelska innan han sökte.',
    '{大学|だいがく}に{語学要件|ごがくようけん}があったからです。', correct=0),
 ch('q3', 'usage', 'Vad betyder det att vidga sina vyer?', ['Att lära sig nya saker och se världen på nya sätt', 'Att köpa större glasögon', 'Att flytta till ett större hus', 'Att stanna hemma'],
    'Det är ett bra sätt att vidga sina vyer, både för mig och för dem som läser, säger hon.',
    '{視野|しや}を{広|ひろ}げるということです。', correct=1),
 tf('q4', 'detail', 'Jonas hade hemlängtan i början.', True,
    'På kvällarna hade han ofta hemlängtan.',
    '{最初|さいしょ}はホームシックになりました。'),
 tf('q5', 'inference', 'Sofia får skriva om kursen utan att säga att det är reklam.', False,
    'Annars blir det smygreklam, och det är förbjudet i Sverige.',
    '{広告|こうこく}だと{示|しめ}さないとステルスマーケティングになり、スウェーデンでは{禁止|きんし}されています。'),
 ])
conv = ('Ni pratar om att studera i ett annat land.', ['Har du studerat utomlands, eller skulle du vilja göra det?', 'Vilket land skulle du välja, och varför?', 'Har du någon gång fått en kulturchock?', 'Hur märker du om något på nätet är reklam?'])
fo(216, 'att-studera-utomlands', 'Studera utomlands', '{留学|りゅうがく}する',
   'Du lär dig vad som krävs för att studera i ett annat land, hur det kan kännas att bo utomlands och komma hem igen, och vilka regler som gäller om man skriver om en vara på nätet.',
   '{外国|がいこく}で{勉強|べんきょう}するために{何|なに}が{必要|ひつよう}か、たとえば{授業料|じゅぎょうりょう}、ビザ、{語学|ごがく}の{条件|じょうけん}などを{学|まな}びます。また、{海外|かいがい}で{暮|く}らし、{帰国|きこく}するときにどんな{気持|きも}ちになるか、そしてネットで{商品|しょうひん}について{書|か}くときにどんな{規則|きそく}があるかも{扱|あつか}います。',
   'B2', reading, conv, tags=['skola', 'utbildning', 'världen'], factSources=[
   ('Studieavgifter för studenter från länder utanför EU/EES och Schweiz infördes i Sverige hösten 2011.', 'Universitets- och högskolerådet (UHR)', 'aldrig'),
   ('Enligt marknadsföringslagen ska all marknadsföring utformas och presenteras så att det tydligt framgår att det är fråga om marknadsföring; Konsumentverket kräver tydlig reklammärkning i sociala medier.', 'Marknadsföringslagen (2008:486) 9 §; Konsumentverket (konsumentverket.se)', 'årligen')])

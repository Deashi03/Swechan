import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.naturmaterial.1', examples=[{'sv': 'Förskolan gör bilder av naturmaterial från skogen.', 'ja': 'その{保育園|ほいくえん}では、{森|もり}でとった{自然素材|しぜんそざい}で{絵|え}を{作|つく}っています。'}],
    explanation={'sv': 'Naturmaterial är gratis och finns överallt i Sverige, eftersom alla får plocka löv, kottar och pinnar i naturen. I Japan använder man också gärna naturmaterial, till exempel grenar och blommor i en vas.',
    'ja': '{自然素材|しぜんそざい}は{無料|むりょう}で、スウェーデンではどこにでもあります。{誰|だれ}でも{自然|しぜん}の{中|なか}で{葉|は}やまつぼっくり、{枝|えだ}を{拾|ひろ}ってよいからです。{日本|にほん}でも、たとえば{花瓶|かびん}に{生|い}ける{枝|えだ}や{花|はな}など、{自然素材|しぜんそざい}がよく{使|つか}われます。'})
fix('s.geometrisk.1', explanation={'sv': 'Geometriska former har raka linjer och exakta kurvor, som en kvadrat eller en cirkel. Motsatsen i bildkonst är mjuka former som ser ut som saker i naturen.',
    'ja': '{幾何学的|きかがくてき}な{形|かたち}は、{正方形|せいほうけい}や{円|えん}のように、まっすぐな{線|せん}と{正確|せいかく}な{曲線|きょくせん}でできています。{美術|びじゅつ}での{反対|はんたい}は、{自然|しぜん}の{中|なか}のものに{似|に}た、やわらかい{形|かたち}です。'})

reading = ('Första kvällen på kursen', [
 'Aiko har alltid tyckt om konst, särskilt bildkonst. Nu när barnen är lite större har hon mer tid, och hon börjar på en kurs i teckning på studieförbundet. Kursen är på tisdagskvällar, och läraren heter Ingrid.',
 '– I dag tecknar vi bara linjer, säger Ingrid. Först drar alla raka streck över papperet: vågräta, lodräta och snett. Sedan ritar de krokiga linjer och till sist en stor cirkel. Det är svårare än det låter att dra ett rakt streck utan linjal.',
 'Efter pausen ställer Ingrid en vas, tre äpplen och ett ovalt fat på bordet. – Börja med en snabb skiss, säger hon. Titta på formen och skissa konturen. Detaljerna kommer sedan. Aiko ser att vasen har en mjuk, organisk form, medan fönstret bakom är geometriskt, med rektanglar och raka linjer.',
 'Medan de tecknar berättar Aiko att hon målade med pensel och svart bläck i skolan i Japan. Där övade man samma linje många gånger, och en enda linje kunde visa ett helt bambustrå. – Det är samma tanke här, säger Ingrid. En bra linje säger mer än tio slarviga streck.',
 'Innan alla går hem berättar Ingrid om nästa vecka. Då ska de måla med färg och göra ett collage av naturmaterial, till exempel löv och kottar. När Aiko kommer hem visar hon sin teckning för Mia. – Är det ett äpple? frågar Mia. – Ja, säger Aiko och skrattar.',
 ],
 [
  ch('q1', 'detail', 'Var går Aiko kursen i teckning?', ['På studieförbundet', 'På universitetet', 'Hemma hos Ingrid', 'På ett museum'],
     'Nu när barnen är lite större har hon mer tid, och hon börjar på en kurs i teckning på studieförbundet.', '{学習協会|がくしゅうきょうかい}の{講座|こうざ}に{通|かよ}います。', correct=2),
  ch('q2', 'detail', 'Vad tecknar deltagarna före pausen?', ['Bara linjer', 'En vas och tre äpplen', 'Ett porträtt av Ingrid', 'Ett landskap'],
     '– I dag tecknar vi bara linjer, säger Ingrid.', '{休憩|きゅうけい}の{前|まえ}は{線|せん}だけをかきます。', correct=1),
  ch('q3', 'usage', 'Varför säger Ingrid att de ska börja med en skiss?', ['För att se formen innan man ritar detaljerna', 'För att skissen ska säljas', 'För att det inte finns papper', 'För att Aiko redan är klar'],
     'Titta på formen och skissa konturen. Detaljerna kommer sedan.', 'まず{形|かたち}と{輪郭|りんかく}を{見|み}て、{細|こま}かい{部分|ぶぶん}は{後|あと}でかくためです。', correct=3),
  tf('q4', 'detail', 'Fönstret bakom vasen har en organisk form.', False,
     'Aiko ser att vasen har en mjuk, organisk form, medan fönstret bakom är geometriskt, med rektanglar och raka linjer.', '{窓|まど}は{長方形|ちょうほうけい}とまっすぐな{線|せん}でできた{幾何学的|きかがくてき}な{形|かたち}です。'),
  tf('q5', 'inference', 'Aiko har tecknat och målat förut.', True,
     'Medan de tecknar berättar Aiko att hon målade med pensel och svart bläck i skolan i Japan.', '{日本|にほん}の{学校|がっこう}で{筆|ふで}と{墨|すみ}で{絵|え}をかいたことがあります。'),
 ])
conv = ('Ni pratar om att teckna och om linjer och former omkring er.',
 ['Brukade du teckna när du var barn? Vad tecknade du?', 'Vilka former ser du i rummet just nu: geometriska eller organiska?', 'Är det lätt för dig att dra ett rakt streck utan linjal?', 'Har du provat att måla med pensel och bläck, till exempel i skolan i Japan?'])
v4(180, 'linje-och-form', 'Linje och form', '{線|せん}と{形|かたち}',
   'Hur man talar om linjer och former när man tecknar: att skissa och teckna på en kurs, att beskriva linjer som raka, krokiga, vågräta eller lodräta och att skilja mellan geometriska och organiska former.',
   '{絵|え}をかくときに、{線|せん}と{形|かたち}について{話|はな}すための{言葉|ことば}：{講座|こうざ}でスケッチやデッサンをすること、{線|せん}がまっすぐか、{曲|ま}がっているか、{水平|すいへい}か{垂直|すいちょく}かを{説明|せつめい}すること、そして{幾何学的|きかがくてき}な{形|かたち}と{自然|しぜん}な{形|かたち}を{区別|くべつ}することを{学|まな}びます。',
   'B1', reading, conv, tags=['konst', 'kultur', 'fritid'])

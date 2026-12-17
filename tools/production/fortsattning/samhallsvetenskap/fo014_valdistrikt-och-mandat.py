import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.prognos.1', usageNote={
    'sv': 'Den tid som står på tavlan visar när tåget beräknas komma. En prognos kan gälla vad som helst i framtiden, till exempel vädret eller när ett tåg går.',
    'ja': '{掲示板|けいじばん}の{時刻|じこく}は、{列車|れっしゃ}が{着|つ}く{見込|みこ}みの{時間|じかん}を{示|しめ}しています。「prognos」は、{天気|てんき}や{列車|れっしゃ}の{発車|はっしゃ}など、{将来|しょうらい}のどんなことについても{使|つか}えます。'})
fix('s.regionval.1', explanation={
    'sv': 'I regionvalet väljer man de politiker som ska styra regionen. Regionen bestämmer framför allt om sjukvården och om bussar och tåg i regionen.',
    'ja': 'レギオンの{選挙|せんきょ}では、レギオンを{運営|うんえい}する{政治家|せいじか}を{選|えら}びます。レギオンは{主|おも}に{医療|いりょう}と、{地域|ちいき}のバスや{電車|でんしゃ}について{決|き}めます。'})
reading = ('Tre val samma dag', [
 'I Sverige är det tre val samma dag, vart fjärde år. I riksdagsvalet väljer man de personer som beslutar om landets lagar. I regionvalet väljer man politiker som bestämmer om bland annat sjukvården. I kommunvalet väljer man dem som bestämmer om till exempel skolor och gator där man bor. Tiden mellan två val kallas mandatperiod.',
 'För att valet ska bli lätt att ordna delar man in landet i små och stora delar. Ett valdistrikt är ett litet område där alla röstar i samma vallokal. Sverige har flera tusen valdistrikt. En valkrets är mycket större och består av många valdistrikt. I riksdagsvalet finns det 29 valkretsar.',
 'Ett mandat är en plats som ett parti har vunnit i valet. Riksdagen har 349 mandat. Varje valkrets får ett visst antal mandat efter hur många som får rösta där. Inom valkretsen får partierna sedan mandat efter hur många röster de har fått. Ju fler röster, desto fler mandat.',
 'Vem kan då få ett mandat? Alla som får rösta i riksdagsvalet är också valbara. Det betyder att de har rätt att kandidera och få en plats. Partierna gör listor med de personer som de vill se i riksdagen, och väljarna röstar på en lista.',
 'Före valet gör tidningar och forskare prognoser om hur valet ska gå. En prognos är det man tror kommer att hända, men den kan vara fel. Ibland går något fel med själva rösterna, till exempel om många röster har kommit bort. Då kan en särskild myndighet bestämma att det ska bli omval. Det händer mycket sällan i Sverige.'],
 [ch('q1', 'detail', 'Vad bestämmer man om i kommunvalet, enligt texten?', ['Skolor och gator där man bor', 'Landets lagar', 'Hur många valkretsar det finns', 'Hur många mandat riksdagen har'],
     'I kommunvalet väljer man dem som bestämmer om till exempel skolor och gator där man bor.', '{市町村|しちょうそん}の{選挙|せんきょ}では、{住|す}んでいる{所|ところ}の{学校|がっこう}や{道路|どうろ}などについて{決|き}める{人|ひと}を{選|えら}びます。'),
  tf('q2', 'detail', 'Ett valdistrikt är större än en valkrets.', False,
     'En valkrets är mycket större och består av många valdistrikt.', '{選挙区|せんきょく}のほうがずっと{大|おお}きく、たくさんの{投票区|とうひょうく}からできています。'),
  ch('q3', 'usage', 'Vilket ord passar? Partiet förlorade tre … i valet.', ['mandat', 'valkretsar', 'prognoser', 'mandatperioder'],
     'Ett mandat är en plats som ett parti har vunnit i valet.', '「mandat」は{政党|せいとう}が{選挙|せんきょ}で{得|え}た{議席|ぎせき}なので、「{議席|ぎせき}を{失|うしな}う」と{言|い}えます。'),
  tf('q4', 'inference', 'Ett parti med många röster i en valkrets får fler mandat där än ett parti med få röster.', True,
     'Ju fler röster, desto fler mandat.', '{票|ひょう}が{多|おお}いほど、{多|おお}くの{議席|ぎせき}を{得|え}ます。'),
  ch('q5', 'inference', 'Varför kan det bli omval?', ['För att något har gått fel med rösterna', 'För att en prognos var fel', 'För att mandatperioden är slut', 'För att ett parti har förlorat mandat'],
     'Ibland går något fel med själva rösterna, till exempel om många röster har kommit bort.', '{票|ひょう}が{大量|たいりょう}になくなるなど、{票|ひょう}そのものに{問題|もんだい}があると、{再選挙|さいせんきょ}になることがあります。')])
conv = ('Ni jämför valen i Sverige och i Japan.',
 ['Hur många olika val finns det i Japan, och är de samma dag?', 'Hur lång är en mandatperiod i Japans parlament?',
  'Är det bra att alla tre valen i Sverige är samma dag? Varför?', 'Vad tycker du om prognoser före ett val – hjälper de väljarna eller inte?'])
fo(14, 'valdistrikt-och-mandat', 'Valdistrikt och mandat', '{投票区|とうひょうく}と{議席|ぎせき}',
   'Lär dig förklara de tre valen i Sverige, hur landet delas in i valdistrikt och valkretsar och hur partierna får sina platser.',
   'スウェーデンの{三|みっ}つの{選挙|せんきょ}、{国|くに}が{投票区|とうひょうく}と{選挙区|せんきょく}に{分|わ}けられる{仕組|しく}み、そして{政党|せいとう}が{議席|ぎせき}を{得|え}る{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'val'])

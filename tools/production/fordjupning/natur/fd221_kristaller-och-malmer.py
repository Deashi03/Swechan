import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.sällsynt.1', explanation={'sv': 'Sällsynt betyder att något händer mycket sällan, kanske bara för några få av tusen. I bipacksedeln står det vilka besvär en medicin kan ge, och vilka som är vanliga och vilka som är sällsynta.',
 'ja': 'sällsynt は、{千人|せんにん}に{数人|すうにん}のように、めったに{起|お}こらないことです。{添付文書|てんぷぶんしょ}には、{薬|くすり}でどんな{不調|ふちょう}が{起|お}こりうるか、そしてどれがよくあり、どれがまれかが{書|か}いてあります。'})
reading = ('Värdefulla stenar', [
 'Berget består av mineral, och många mineral bildar kristaller. Vissa kristaller är så vackra och sällsynta att människor har samlat dem i tusentals år. En ädelsten, till exempel en diamant, är hård, glittrar i ljuset och kostar mycket pengar. Andra stenar är vanligare och billigare. Ametist är en lila sorts kvarts som ofta växer som många små kristaller inne i ett hål i en sten.',
 'Alla stenar som glittrar är inte värdefulla. Pyrit är ett gult och blankt mineral som har lurat många att tro att de har hittat guld. Men pyrit innehåller järn och svavel, inte guld, och det bildar ofta små kristaller med raka sidor.',
 'För industrin är andra stenar viktigare. En malm är sten med så mycket metall i att det lönar sig att ta upp den. Ett ställe där det finns mycket malm kallas en fyndighet. Sverige har gott om malm, och den viktigaste är järnmalm. I Kiruna finns en av världens största fyndigheter av järnmalm. Den består mest av magnetit, ett svart och tungt mineral som en magnet fastnar på.',
 'Järnmalm är en råvara. Den måste göras om innan man kan använda den. Förr gjorde man det i en masugn, en hög ugn där man fyllde i malm, kol och kalk. Längst ner blev det så varmt att järnet smälte och kunde rinna ut. I Bergslagen finns fortfarande många gamla masugnar av sten.',
 'I dag körs malmen från Kiruna med tåg till hamnen i Narvik i Norge och till Luleå. En stor del säljs till andra länder, där den blir stål till bilar, broar och hus.'],
 [ch('q1', 'detail', 'Vad är ametist?', ['En lila sorts kvarts', 'En sorts guld', 'Ett svart mineral', 'En gul sten med järn'],
     'Ametist är en lila sorts kvarts som ofta växer som många små kristaller inne i ett hål i en sten.', 'アメジストは{紫色|むらさきいろ}の{石英|せきえい}です。'),
  tf('q2', 'detail', 'Pyrit innehåller mycket guld.', False,
     'Men pyrit innehåller järn och svavel, inte guld, och det bildar ofta små kristaller med raka sidor.', '{黄鉄鉱|おうてっこう}は{金|きん}ではなく、{鉄|てつ}と{硫黄|いおう}でできています。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Företaget har hittat en ny … av koppar.”', ['fyndighet', 'ädelsten', 'masugn', 'ametist'],
     'Ett ställe där det finns mycket malm kallas en fyndighet.', '{鉱石|こうせき}がたくさんある{場所|ばしょ}は「fyndighet（{鉱床|こうしょう}）」です。'),
  ch('q4', 'detail', 'Vad består järnmalmen i Kiruna mest av?', ['Magnetit', 'Pyrit', 'Kvarts', 'Kalk'],
     'Den består mest av magnetit, ett svart och tungt mineral som en magnet fastnar på.', 'キルナの{鉄鉱石|てっこうせき}は、おもに{磁鉄鉱|じてっこう}でできています。'),
  tf('q5', 'inference', 'Man kan inte använda järnmalm direkt som den kommer ur gruvan.', True,
     'Den måste göras om innan man kan använda den.', '{鉄鉱石|てっこうせき}は{原料|げんりょう}なので、{使|つか}う{前|まえ}に{加工|かこう}しなければなりません。')])
conv = ('Ni pratar om stenar, smycken och gruvor.',
 ['Har du något smycke med en ädelsten? Vad betyder det för dig?', 'Samlade du på stenar när du var barn?',
  'Vilka råvaror har Japan och Sverige, och vilka måste de köpa från andra länder?', 'Vad är bra och dåligt med gruvor?'])
fd(221, 'kristaller-och-malmer', 'Kristaller och malmer', '{結晶|けっしょう}と{鉱石|こうせき}',
   'Lär dig beskriva vackra och värdefulla stenar, förklara vad en malm är och berätta hur järn tas fram ur berget i Sverige.',
   '{美|うつく}しく{価値|かち}のある{石|いし}を{描写|びょうしゃ}し、{鉱石|こうせき}とは{何|なに}かを{説明|せつめい}し、スウェーデンで{岩|いわ}からどのように{鉄|てつ}が{取|と}り{出|だ}されるかを{話|はな}せるようになります。',
   'B2', reading, conv, tags=['geologi', 'mineral'])

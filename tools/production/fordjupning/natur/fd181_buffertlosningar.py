import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.syra-basbalans.1', examples=[{'sv': 'Kroppen styr sin syra-basbalans mycket noga.', 'ja': '{体|からだ}は{酸塩基平衡|さんえんきへいこう}をとても{細|こま}かく{調節|ちょうせつ}しています。'},
 {'sv': 'Om syra-basbalansen rubbas kan man bli sjuk.', 'ja': '{酸塩基平衡|さんえんきへいこう}が{乱|みだ}れると、{病気|びょうき}になることがあります。'}],
    explanation={'sv': 'Syra-basbalansen är ett ord från biologi och sjukvård. Blodets pH-värde måste ligga mellan ungefär 7,35 och 7,45. Om det blir för surt eller för basiskt, mår man dåligt. Andningen och flera organ i kroppen hjälper till att hålla balansen.',
 'ja': '「syra-basbalans（{酸塩基平衡|さんえんきへいこう}）」は、{生物|せいぶつ}や{医療|いりょう}で{使|つか}う{言葉|ことば}です。{血液|けつえき}のpH{値|ち}は、およそ7.35から7.45の{間|あいだ}でなければなりません。{酸性|さんせい}や{塩基性|えんきせい}に{傾|かたむ}きすぎると{具合|ぐあい}が{悪|わる}くなります。{呼吸|こきゅう}と{体|からだ}のいくつかの{臓器|ぞうき}が、バランスを{保|たも}つのを{助|たす}けています。'})
fix('s.njure.1', defSv='Ett av de två organen i ryggen som rensar blodet och gör urinen.')
reading = ('Lösningar som håller pH-värdet', [
 'En buffertlösning är en lösning som håller pH-värdet nästan lika, även om man tillsätter lite syra eller bas. Den innehåller en svag syra och en bas som hör ihop med den. Om det kommer in syra tar basen hand om den, och om det kommer in bas tar syran hand om den. Bufferten motverkar alltså stora ändringar.',
 'Kroppen är beroende av buffertar. Blodets pH-värde måste ligga mellan ungefär 7,35 och 7,45, och denna syra-basbalans styrs mycket noga. Den viktigaste basen i blodet är vätekarbonat, som tar upp vätejoner när blodet håller på att bli för surt.',
 'Två organ hjälper bufferten. Lungorna andas ut koldioxid, som annars gör blodet surare. Njurarna tar bort syror från blodet och skickar ut dem med urinen. Om man hyperventilerar, alltså andas för snabbt och djupt, andas man ut för mycket koldioxid. Då blir blodet lite för basiskt, och man kan bli yr.',
 'Buffertar finns också i naturen. I kalkrika områden, till exempel på Gotland, löser sig kalk i sjöarna. Kalken fungerar som en buffert mot surt regn. Stora delar av Sverige är i stället kalkfattiga, och där blir sjöarna lättare sura. Därför sprider man ibland kalk i sådana sjöar.',
 'Även havet är en stor buffertlösning. Men det tar upp en stor del av den koldioxid som människor släpper ut, och då blir vattnet långsamt surare. Denna havsförsurning gör det svårare för koraller och musslor att bygga sina skal och skelett. Ett korallrev kan då växa långsammare eller till och med börja brytas ner.'],
 [ch('q1', 'detail', 'Vad är den viktigaste basen i blodet?', ['Vätekarbonat', 'Koldioxid', 'Kalk', 'Syre'],
     'Den viktigaste basen i blodet är vätekarbonat, som tar upp vätejoner när blodet håller på att bli för surt.', '{血液|けつえき}の{中|なか}でもっとも{大切|たいせつ}な{塩基|えんき}は{炭酸水素|たんさんすいそ}イオンです。'),
  tf('q2', 'detail', 'När man hyperventilerar blir blodet surare.', False,
     'Då blir blodet lite för basiskt, och man kan bli yr.', '{過呼吸|かこきゅう}になると{血液|けつえき}は{少|すこ}し{塩基性|えんきせい}に{傾|かたむ}きます。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Sjöarna på Gotland klarar surt regn bra, eftersom marken är …”', ['kalkrik', 'kalkfattig', 'stabil', 'sur'],
     'I kalkrika områden, till exempel på Gotland, löser sig kalk i sjöarna.', '{石灰分|せっかいぶん}の{多|おお}い{地域|ちいき}では、{石灰|せっかい}が{酸性雨|さんせいう}を{和|やわ}らげます。'),
  ch('q4', 'inference', 'Varför sprider man kalk i vissa sjöar?', ['För att motverka att de blir sura', 'För att få mer fisk att simma där', 'För att vattnet ska bli varmare', 'För att korallerna ska växa'],
     'Därför sprider man ibland kalk i sådana sjöar.', '{石灰分|せっかいぶん}の{少|すく}ない{湖|みずうみ}は{酸性|さんせい}になりやすいので、{石灰|せっかい}をまいて{防|ふせ}ぎます。'),
  tf('q5', 'inference', 'Människors utsläpp av koldioxid kan skada korallrev.', True,
     'Denna havsförsurning gör det svårare för koraller och musslor att bygga sina skal och skelett.', '{人間|にんげん}が{出|だ}す{二酸化炭素|にさんかたんそ}で{海|うみ}が{酸性|さんせい}に{近|ちか}づき、サンゴが{育|そだ}ちにくくなります。')])
conv = ('Ni pratar om buffertar i kroppen och i naturen.',
 ['Har du någon gång hyperventilerat eller sett någon göra det? Vad hjälpte?', 'Varför tror du att kroppen styr pH-värdet så noga?',
  'Har du sett ett korallrev, till exempel i Okinawa?', 'Vad kan vi göra för att minska havsförsurningen?'])
fd(181, 'buffertlosningar', 'Buffertlösningar', '{緩衝液|かんしょうえき}',
   'Lär dig förklara hur en buffertlösning håller pH-värdet, hur kroppen styr blodets pH och varför sjöar och hav kan bli sura.',
   '{緩衝液|かんしょうえき}がpH{値|ち}を{保|たも}つしくみ、{体|からだ}が{血液|けつえき}のpHを{調節|ちょうせつ}するしくみ、そして{湖|みずうみ}や{海|うみ}が{酸性|さんせい}に{近|ちか}づく{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['kemi', 'biologi'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.sälsafari.1', defSv='En båttur med guide där man åker ut till öar och stenar i havet för att titta på de stora djur som simmar och vilar där.',
    defJa='{海|うみ}の{島|しま}や{岩|いわ}のところへ、そこで{泳|およ}いだり{休|やす}んだりしている{大|おお}きな{動物|どうぶつ}（アザラシ）を{見|み}に{行|い}く、ガイドつきのボートツアー。')
fix('s.promillegräns.1', defSv='Den högsta halt av alkohol i blodet som är tillåten när man kör bil, motorcykel eller båt.',
    defJa='{車|くるま}やバイク、ボートを{運転|うんてん}するときに{許|ゆる}される、{血液|けつえき}の{中|なか}のアルコールの{最大|さいだい}の{量|りょう}。')

reading = ('Två båtturer', [
 'I juni gör Yuki två båtturer i skärgården. Den första är en sälsafari i en snabb motorbåt. Alla får flytvästar innan de går ut. Guiden kör ut i hög fart, men nära några små öar saktar han ner och stänger av motorn. På stenarna ligger tio stora grå djur och vilar i solen.',
 'Några dagar senare bjuder Annas morbror Per dem på en tur med sin segelbåt. Yuki har aldrig seglat förut. Ombord får hon hjälpa till med repen, och sedan sitter hon på däck och känner vinden i ansiktet.',
 'Efter en stund börjar båten luta och gunga, och Yuki blir sjösjuk. – Titta på horisonten och ät lite, säger Per. Det brukar hjälpa. Per är kapten och berättar om reglerna till sjöss. När en motorbåt kommer emot dem, väjer den. – Motorbåtar ska oftast väja för segelbåtar, säger han.',
 'Per dricker bara vatten under dagen. – Den som kör en båt ska vara nykter, säger han. Min båt är elva meter lång, så samma promillegräns som för bil gäller för mig: 0,2 promille.',
 'På kvällen ska de lägga till vid en brygga på en liten ö. Yuki hjälper till att förtöja båten. På bryggan springer en liten sädesärla fram och tillbaka. De grillar och tittar på solnedgången. – Båtturer är det bästa med svensk sommar, säger Yuki.',
 ],
 [
  ch('q1', 'detail', 'Vad gör guiden när de kommer nära öarna?', ['Saktar ner och stänger av motorn', 'Kör fortare', 'Ringer efter hjälp', 'Hoppar i vattnet'],
     '… men nära några små öar saktar han ner och stänger av motorn.', '{小|ちい}さな{島|しま}の{近|ちか}くでスピードを{落|お}とし、エンジンを{止|と}めます。', correct=3),
  ch('q2', 'usage', 'Vad gör Yuki när hon hjälper till att förtöja båten?', ['Hon gör fast båten vid bryggan med rep', 'Hon kör båten till ön', 'Hon tittar efter fåglar', 'Hon lagar mat på däck'],
     'Yuki hjälper till att förtöja båten.', 'ユキはロープでボートを{桟橋|さんばし}につなぐ{手伝|てつだ}いをします。', correct=1),
  ch('q3', 'inference', 'Varför gäller promillegränsen 0,2 för Pers båt?', ['Den är elva meter lång', 'Den är en segelbåt', 'Den har en motor', 'Den är ny'],
     'Min båt är elva meter lång, så samma promillegräns som för bil gäller för mig: 0,2 promille.', 'ペールのボートは{全長|ぜんちょう}が{十一|じゅういち}メートルあるからです。', correct=0),
  tf('q4', 'detail', 'Motorbåten väjer för Pers segelbåt.', True,
     'När en motorbåt kommer emot dem, väjer den.', 'モーターボートは{進路|しんろ}を{譲|ゆず}ります。'),
  tf('q5', 'inference', 'Per dricker vin medan han seglar.', False,
     'Per dricker bara vatten under dagen.', 'ペールは{日中|にっちゅう}、{水|みず}しか{飲|の}みません。'),
 ])
conv = ('Ni pratar om båtturer och om att vara på sjön.',
 ['Har du åkt på en båttur? Vart åkte du?', 'Vad skulle du helst åka: motorbåt eller segelbåt? Varför?', 'Har du blivit sjösjuk någon gång? Vad hjälpte?', 'Vad tycker du om reglerna för alkohol till sjöss?'])
v4(128, 'baturer', 'Båtturer', 'ボートツアー',
   'Hur man pratar om att åka på båttur som gäst: att följa med på en tur med guide eller i en segelbåt, att hantera sjösjuka, vem som väjer för vem och vilka regler om alkohol som gäller för den som kör båten.',
   '{客|きゃく}としてボートツアーに{参加|さんか}するときの{話|はな}し{方|かた}を{学|まな}びます。ガイドつきのツアーやヨットへの{参加|さんか}、{船酔|ふなよ}いへの{対処|たいしょ}、どちらが{進路|しんろ}を{譲|ゆず}るか、ボートを{運転|うんてん}する{人|ひと}のアルコールの{規則|きそく}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['äventyr', 'vatten', 'båt'], factSources=[('Promillegränsen för sjöfylleri är 0,2 promille, samma som för rattfylleri. Den gäller för den som för en båt som kan köra minst 15 knop eller har ett skrov som är minst 10 meter långt.', 'Transportstyrelsen: Var nykter på sjön; Polisen: Rattfylleri och sjöfylleri', 'årligen'), ('Alla ombord ska ha en flytväst i rätt storlek.', 'Transportstyrelsen: Använd flytväst', 'årligen'), ('De internationella sjövägsreglerna gäller i svenska vatten. Enligt dem ska ett maskindrivet fartyg som huvudregel hålla undan för ett segelfartyg, men det finns undantag.', 'Transportstyrelsen: Sjösäkerhet för fritidsbåtsförare; Internationella sjövägsreglerna (COLREG), regel 18', 'årligen')])

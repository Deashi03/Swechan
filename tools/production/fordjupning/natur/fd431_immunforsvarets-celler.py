import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Ett litet sår och en stor armé', [
 'Sara skär sig i fingret när hon gör sallad. Hon tvättar såret och sätter på ett plåster. Hon vet inte att en stor armé redan är på väg. Det är immunförsvaret, kroppens försvar mot smitta.',
 'Immunförsvarets viktigaste celler är de vita blodkropparna. De bildas i benmärgen och finns i blodet, i lymfkörtlarna och i mjälten. Snart får Sara en inflammation runt såret. Fingret får en rodnad och en liten svullnad. Det är ett tecken på att försvaret arbetar: blodkärlen blir större, så att fler vita blodkroppar kommer fram.',
 'Först kommer ätcellerna. De äter upp bakterierna som har kommit in i såret. Döda celler och bakterier blir till var. Allt detta arbete kostar energi. Precis som alla andra celler får de vita blodkropparna energi genom cellandning, när de använder syre för att få energi ur socker.',
 'Andra vita blodkroppar känner igen bakteriernas antigen, ett slags namnskylt på ytan. De gör antikroppar som passar precis till antigenet, som en nyckel i ett lås. Om ett virus gömmer sig inne i kroppens egna celler kommer mördarcellerna och dödar de infekterade cellerna.',
 'När allt är över stannar några minnesceller kvar. Om samma smitta kommer igen känner de igen den direkt, och man blir oftast inte sjuk. Då är man immun. Ett vaccin fungerar på samma sätt: kroppen får träffa ett ofarligt antigen och gör minnesceller utan att bli sjuk. Efter en vecka är Saras finger helt läkt.'],
 [ch('q1', 'detail', 'Var bildas de vita blodkropparna?', ['I benmärgen', 'I lymfkörtlarna', 'I såret', 'I huden'],
     'De bildas i benmärgen och finns i blodet, i lymfkörtlarna och i mjälten.', '{白血球|はっけっきゅう}は{骨髄|こつずい}でつくられます。'),
  ch('q2', 'detail', 'Vad gör ätcellerna?', ['De äter upp bakterier', 'De gör antikroppar', 'De kommer ihåg smittan', 'De dödar infekterade celler'],
     'De äter upp bakterierna som har kommit in i såret.', '{食細胞|しょくさいぼう}は、{傷|きず}に{入|はい}った{細菌|さいきん}を{食|た}べます。'),
  ch('q3', 'usage', 'Varför blir fingret rött och svullet?', ['Det är en inflammation när försvaret arbetar', 'Sara har fått ett vaccin', 'Minnescellerna har dött', 'Plåstret sitter för hårt'],
     'Snart får Sara en inflammation runt såret.', '{免疫|めんえき}が{働|はたら}いて{炎症|えんしょう}が{起|お}きているからです。'),
  tf('q4', 'detail', 'Mördarcellerna dödar celler som är infekterade av virus.', True,
     'Om ett virus gömmer sig inne i kroppens egna celler kommer mördarcellerna och dödar de infekterade cellerna.', 'キラー{細胞|さいぼう}はウイルスに{感染|かんせん}した{細胞|さいぼう}を{殺|ころ}します。'),
  tf('q5', 'inference', 'Ett vaccin gör att man blir sjuk för att få minnesceller.', False,
     'Ett vaccin fungerar på samma sätt: kroppen får träffa ett ofarligt antigen och gör minnesceller utan att bli sjuk.', 'ワクチンでは、{病気|びょうき}にならずに{記憶細胞|きおくさいぼう}ができます。')])
conv = ('Ni pratar om immunförsvaret och om att hålla sig frisk.',
 ['Vad gör du när du har ett litet sår?', 'Hur skulle du förklara skillnaden mellan ätceller och minnesceller?',
  'Varför tror du att man inte blir sjuk av vissa sjukdomar två gånger?', 'Vilka vacciner har du fått?'])
F = [('Vita blodkroppar bildas i benmärgen och finns i blodet, lymfkörtlarna och mjälten.', 'Nationalencyklopedin, uppslaget ”vita blodkroppar”; 1177 Vårdguiden, ”Immunförsvaret”', 'aldrig'),
     ('Vid en inflammation blir stället rött, varmt, svullet och ömt. Ätceller kommer tidigt, och var består av döda vita blodkroppar, bakterier och rester av vävnad.', 'Nationalencyklopedin, uppslagen ”inflammation” och ”var”', 'aldrig'),
     ('Antikroppar binder till ett bestämt antigen. Mördarceller (cytotoxiska T-celler och NK-celler) dödar celler som är infekterade av virus och cancerceller.', 'Nationalencyklopedin, uppslaget ”immunförsvar”', 'aldrig'),
     ('Minnesceller ger ett snabbare försvar när man möter samma antigen igen, och vaccin bygger på detta.', 'Folkhälsomyndigheten; 1177 Vårdguiden, ”Vaccinationer”', 'aldrig')]
fd(431, 'immunforsvarets-celler', 'Immunförsvarets celler', '{免疫|めんえき}の{細胞|さいぼう}',
   'Lär dig hur immunförsvaret skyddar kroppen mot smitta. Du får veta vad de olika vita blodkropparna gör, varför ett sår blir rött och svullet och hur ett vaccin gör en immun.',
   '{免疫|めんえき}がどのように{体|からだ}を{病原体|びょうげんたい}から{守|まも}るかを{学|まな}びます。いろいろな{白血球|はっけっきゅう}が{何|なに}をするか、なぜ{傷|きず}が{赤|あか}く{腫|は}れるのか、そしてワクチンでどのように{免疫|めんえき}ができるのかがわかるようになります。',
   'B2', reading, conv, tags=['biologi', 'fysiologi'], factSources=F)

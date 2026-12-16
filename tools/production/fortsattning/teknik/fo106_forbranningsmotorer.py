import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.bensinmotor.1', defSv='En förbränningsmotor som går på bensin och där en gnista tänder bränslet.',
    defJa='ガソリンで{動|うご}く{内燃機関|ないねんきかん}。{火花|ひばな}で{燃料|ねんりょう}に{火|ひ}をつける。')
fix('s.dieselmotor.1', examples=[{'sv': 'Bussar har ofta en dieselmotor.', 'ja': 'バスにはディーゼルエンジンがついていることがよくあります。'}])
fix('s.tändstift.1', examples=[{'sv': 'Verkstaden bytte alla fyra tändstiften.', 'ja': '{整備工場|せいびこうじょう}は{点火|てんか}プラグを{四本|よんほん}とも{交換|こうかん}しました。'}])
fix('s.vevaxel.1', defSv='Den böjda axeln i motorn som kolvarna sitter fast i, så att deras rörelse upp och ner blir till en rörelse i en cirkel.')
fix('s.kamrem.1', explanation={
    'sv': 'Kamremmen är en tandrem i bilens motor. Den syns inte, men den är mycket viktig: om den går av kan kolvarna slå i ventilerna, och då går motorn sönder. Därför står det i bilens papper när man ska byta kamrem. Tandrem är det allmänna ordet för en rem med kuggar; kamrem används bara om remmen i motorn.',
    'ja': 'タイミングベルトは、{車|くるま}のエンジンの{中|なか}にある{歯付|はつ}きベルトです。{外|そと}からは{見|み}えませんが、とても{大切|たいせつ}です。{切|き}れるとピストンがバルブにぶつかり、エンジンが{壊|こわ}れてしまいます。そのため、いつ{交換|こうかん}するかが{車|くるま}の{書類|しょるい}に{書|か}いてあります。「tandrem」は{歯付|はつ}きベルト{全般|ぜんぱん}を{指|さ}す{言葉|ことば}で、「kamrem」はエンジンのベルトだけに{使|つか}います。'})
fix('s.motorolja.1', defSv='Den olja som smörjer delarna inne i motorn, så att de inte blir slitna för fort.',
    defJa='エンジンの{中|なか}の{部品|ぶひん}をなめらかにして、{早|はや}くすり{減|へ}らないようにするオイル。')
fix('s.kylare.1', examples=[{'sv': 'Kallt vatten rinner hela tiden genom kylaren.', 'ja': '{冷却器|れいきゃくき}にはいつも{冷|つめ}たい{水|みず}が{流|なが}れています。'},
                            {'sv': 'Ångan blir till vatten i kylaren och droppar ner i glaset.', 'ja': '{蒸気|じょうき}は{冷却器|れいきゃくき}で{水|みず}になり、グラスに{落|お}ちます。'}])
fix('s.turbo.1', defSv='En del som trycker in mer luft i motorn med hjälp av den heta gasen som kommer ut ur motorn, så att motorn blir starkare.',
    defJa='エンジンから{出|で}る{熱|あつ}いガスの{力|ちから}でエンジンにより{多|おお}くの{空気|くうき}を{送|おく}り{込|こ}み、エンジンを{強|つよ}くする{部品|ぶひん}。',
    explanation={'sv': 'En turbo har ett litet hjul som snurrar när den heta gasen strömmar ut ur motorn. Hjulet driver ett annat hjul som pressar in luft i motorn. Med mer luft kan motorn bränna mer bränsle och bli starkare, fast den är liten. I vardagen säger man ofta bara ”en bil med turbo”.',
                 'ja': 'ターボには、エンジンから{熱|あつ}いガスが{流|なが}れ{出|で}ると{回|まわ}る{小|ちい}さな{羽根車|はねぐるま}があります。その{羽根車|はねぐるま}が{別|べつ}の{羽根車|はねぐるま}を{回|まわ}し、エンジンに{空気|くうき}を{押|お}し{込|こ}みます。{空気|くうき}が{多|おお}いと、エンジンは{小|ちい}さくても{燃料|ねんりょう}を{多|おお}く{燃|も}やして{強|つよ}くなります。ふだんは「en bil med turbo（ターボ{車|しゃ}）」とよく{言|い}います。'})

reading = ('Så fungerar en förbränningsmotor', [
 'De flesta bilar har länge haft en förbränningsmotor. I en sådan motor brinner bränslet inne i motorn, i små rör som kallas cylindrar. När bränslet brinner blir gasen het och trycker ner en kolv. Kolvarna sitter fast i vevaxeln, som gör om rörelsen upp och ner till en rörelse i en cirkel. Den rörelsen får till slut hjulen att snurra.',
 'Det finns två vanliga sorter. I en bensinmotor tänds bränslet av ett tändstift, en liten del som gör en gnista. En dieselmotor har inga tändstift. Där trycks luften ihop så hårt att den blir mycket varm, och då börjar dieseln brinna av sig själv.',
 'Ventilerna i cylindrarna måste öppnas och stängas i exakt rätt ögonblick. Därför finns det en kamrem, en rem med kuggar som får delarna att gå i samma takt. Om kamremmen går av kan kolvarna slå i ventilerna, och då kan hela motorn gå sönder. Kamremmen byts därför efter ett visst antal mil.',
 'En motor blir både varm och sliten om man inte tar hand om den. Motoroljan smörjer delarna, så att metall inte gnider mot metall. Man kontrollerar oljan med oljestickan, en lång pinne som man drar upp ur motorn och torkar av. Kylaren längst fram i bilen ser till att motorn inte blir för varm.',
 'Många mindre motorer har i dag en turbo. Den använder den heta gasen som kommer ut ur motorn för att trycka in mer luft i cylindrarna. Med mer luft kan motorn bränna mer bränsle, och en liten motor kan bli lika stark som en större.'],
 [ch('q1', 'detail', 'Vad gör vevaxeln?', ['Gör om rörelsen upp och ner till en rörelse i en cirkel', 'Gör en gnista', 'Kyler motorn', 'Visar hur mycket olja det finns'],
     'Kolvarna sitter fast i vevaxeln, som gör om rörelsen upp och ner till en rörelse i en cirkel.', 'クランクシャフトは、ピストンの{上下|じょうげ}の{動|うご}きを{回|まわ}る{動|うご}きに{変|か}えます。'),
  tf('q2', 'detail', 'En dieselmotor har tändstift.', False,
     'En dieselmotor har inga tändstift.', 'ディーゼルエンジンには{点火|てんか}プラグがありません。'),
  ch('q3', 'usage', 'Vilket ord passar? ”Dra upp ___ och se hur mycket olja det finns.”', ['oljestickan', 'kamremmen', 'kylaren', 'turbon'],
     'Man kontrollerar oljan med oljestickan, en lång pinne som man drar upp ur motorn och torkar av.', 'オイルの{量|りょう}は、オイルレベルゲージを{引|ひ}き{抜|ぬ}いて{確|たし}かめます。'),
  tf('q4', 'inference', 'Det kan bli mycket dyrt om kamremmen går av.', True,
     'Om kamremmen går av kan kolvarna slå i ventilerna, och då kan hela motorn gå sönder.', 'タイミングベルトが{切|き}れるとエンジン{全体|ぜんたい}が{壊|こわ}れることがあるので、{修理|しゅうり}はとても{高|たか}くなります。'),
  ch('q5', 'detail', 'Hur kan en liten motor med turbo bli stark?', ['Turbon trycker in mer luft, så att motorn kan bränna mer bränsle', 'Turbon kyler motorn', 'Turbon gör en gnista', 'Turbon smörjer kolvarna'],
     'Med mer luft kan motorn bränna mer bränsle, och en liten motor kan bli lika stark som en större.', '{空気|くうき}が{多|おお}いと{燃料|ねんりょう}を{多|おお}く{燃|も}やせるので、{小|ちい}さなエンジンでも{強|つよ}くなります。')])
conv = ('Ni pratar om bilar och om att ta hand om en bil.',
 ['Har du kört en bil med bensinmotor, dieselmotor eller el? Vad var skillnaden?', 'Har du kontrollerat oljan i en bil själv?',
  'Tror du att bilar med förbränningsmotor kommer att försvinna? Varför eller varför inte?', 'Vad tycker du är viktigast när man väljer en bil?'])
fo(106, 'forbranningsmotorer', 'Förbränningsmotorer', '{内燃機関|ないねんきかん}',
   'Lär dig förklara hur en förbränningsmotor gör bränsle till rörelse, vad som skiljer en bensinmotor från en dieselmotor och hur man tar hand om motorn.',
   '{内燃機関|ないねんきかん}が{燃料|ねんりょう}をどう{動|うご}きに{変|か}えるか、ガソリンエンジンとディーゼルエンジンの{違|ちが}い、エンジンの{手入|てい}れの{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'fordon', 'motorer'])

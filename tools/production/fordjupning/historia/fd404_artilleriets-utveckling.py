import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Kanoner på hjul', [
 'De första kanonerna i Europa byggdes på 1300-talet. De var stora och tunga och kunde nästan inte flyttas. De användes mest för att beskjuta städer och fästningar. Kanonerna gjordes av brons eller järn, och kanonkulorna var av sten eller järn.',
 'Under 1500- och 1600-talet blev artilleriet allt viktigare. I Sverige fanns mycket järn, och svenska kanoner av järn såldes till många länder. Kung Gustav Adolf ville att kanonerna skulle följa med infanteriet ut på slagfältet. Därför fick armén lätta kanoner som satt på en lavett med två hjul och som bara några få hästar behövde dra.',
 'Det fanns olika sorters kanoner. Vanliga kanoner sköt ganska rakt och hade lång skottvidd. En mörsare sköt i stället högt upp i luften, så att granaten föll ner bakom fiendens murar. Med en mörsare kunde man beskjuta en stad utan att komma nära.',
 'När fienden var mycket nära sköt artilleristerna med kartescher, burkar fulla med små kulor. Efter varje skott rullade kanonen bakåt, och artilleristerna måste rulla fram den igen och ladda på nytt. Det var viktigt att alla kanoner hade samma kaliber, så att man inte behövde många olika sorters ammunition.',
 'Ett stort slag började ofta med att kanonerna sköt länge. Snart låg tjock rök över hela slagfältet. Befälhavarna kunde inte se sina egna soldater, och order kom ofta fram för sent.',
 ], [
  ch('q1', 'detail', 'Vad användes de första kanonerna mest till?', ['Att beskjuta städer och fästningar', 'Att skydda musketörer', 'Att skjuta mot ryttare', 'Att ge signaler'],
     'De användes mest för att beskjuta städer och fästningar.', 'おもに{町|まち}や{要塞|ようさい}を{砲撃|ほうげき}するために{使|つか}われました。'),
  ch('q2', 'inference', 'Varför fick armén lätta kanoner på hjul?', ['Kanonerna skulle följa med ut på slagfältet', 'Järnet var slut i Sverige', 'Hästarna var för svaga', 'De tunga kanonerna var för dyra att sälja'],
     'Kung Gustav Adolf ville att kanonerna skulle följa med infanteriet ut på slagfältet.', 'グスタフ・アドルフ{王|おう}は、{大砲|たいほう}が{歩兵|ほへい}といっしょに{戦場|せんじょう}へ{出|で}ることを{望|のぞ}みました。'),
  ch('q3', 'usage', 'Vad var speciellt med en mörsare?', ['Den sköt högt upp i luften', 'Den sköt mycket rakt', 'Den hade fyra hjul', 'Den sköt bara kartescher'],
     'En mörsare sköt i stället högt upp i luften, så att granaten föll ner bakom fiendens murar.', '{臼砲|きゅうほう}は{弾|たま}を{空高|そらたか}く{撃|う}ち{上|あ}げ、{榴弾|りゅうだん}は{敵|てき}の{城壁|じょうへき}の{向|む}こう{側|がわ}に{落|お}ちました。'),
  tf('q4', 'detail', 'Kartescher användes när fienden var långt borta.', False,
     'När fienden var mycket nära sköt artilleristerna med kartescher, burkar fulla med små kulor.', '{敵|てき}がとても{近|ちか}いとき、{砲兵|ほうへい}は{小|ちい}さな{弾|たま}がいっぱい{入|はい}った{散弾|さんだん}を{撃|う}ちました。'),
  tf('q5', 'inference', 'Samma kaliber på alla kanoner gjorde det lättare att ha rätt ammunition.', True,
     'Det var viktigt att alla kanoner hade samma kaliber, så att man inte behövde många olika sorters ammunition.', 'すべての{大砲|たいほう}が{同|おな}じ{口径|こうけい}であれば、{何種類|なんしゅるい}もの{弾薬|だんやく}を{用意|ようい}する{必要|ひつよう}がありませんでした。'),
 ])
conv = ('Ni pratar om hur kanonerna förändrade kriget.',
 ['Varför tror du att Sverige kunde sälja så många kanoner?', 'Vad tror du att det var svårast med att vara artillerist?', 'Hur tror du att röken på slagfältet påverkade striden?', 'Har du sett en gammal kanon på ett museum eller ett slott?'])
fd(404, 'artilleriets-utveckling', 'Artilleriets utveckling', '{大砲|たいほう}の{発達|はったつ}',
   'Lär dig hur kanonerna utvecklades från tunga belägringsvapen till lätta kanoner som följde armén ut på slagfältet.',
   '{大砲|たいほう}が、{重|おも}い{攻城|こうじょう}{兵器|へいき}から、{軍|ぐん}といっしょに{戦場|せんじょう}へ{出|で}る{軽|かる}い{大砲|たいほう}へとどのように{発達|はったつ}したかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'krig', '1600-talet'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.anfall.1', defSv='När en grupp soldater plötsligt går mot fienden för att slåss.',
    defJa='{兵士|へいし}の{集団|しゅうだん}が{戦|たたか}うために、{急|きゅう}に{敵|てき}に{向|む}かっていくこと。')
fix('s.nät.2', defSv='Ett system av vägar, rör eller förbindelser som hänger ihop.',
    defJa='つながり{合|あ}った{道路|どうろ}や{管|かん}、{連絡|れんらく}などのシステム。')

reading = ('En helg med bollsport', [
 'Mia är elva år och spelar fotboll i ett lag i sin stad. På lördagen möter laget ett lag från en stad i närheten. Före matchen pratar tränaren med flickorna. – Vi måste spela bra försvar i dag, säger hon. Deras anfall är snabbt.',
 'Efter tjugo minuter får Mias lag en frispark. Bollen slås in framför målet, och målvakten slår ut den. Mia tar returen och skjuter, men bollen går över. I andra halvlek får laget en hörna, och en flicka i laget sätter bollen i nätet. Strax efter gör hon mål igen, men domaren blåser för offside.',
 '– Vad är offside? frågar Aiko. Erik försöker förklara, men det är inte så lätt. – Det handlar om var spelaren står när bollen passas, säger han till slut.',
 'I sista minuten får det andra laget en straff och gör mål. Matchen slutar 1–1. Mia är ledsen en stund, men sedan ler hon. – Vi spelade bra ändå, säger hon.',
 'På söndagen är det Eriks tur. Han spelar tennis med en kollega, och de spelar singel, en mot en. Erik slår bollen i nätet tre gånger i rad. – Fotboll är lättare, skrattar Mia.',
 ], [
  ch('q1', 'detail', 'Vad säger tränaren före matchen?', ['Att de måste spela bra försvar', 'Att de måste göra många mål', 'Att de ska spela långsamt', 'Att matchen är inställd'],
     '– Vi måste spela bra försvar i dag, säger hon.', 'コーチは、{今日|きょう}はいいディフェンスをしなければならないと{言|い}います。'),
  ch('q2', 'usage', 'Vad betyder det att Mia tar returen?', ['Hon tar bollen när den kommer tillbaka från målvakten.', 'Hon skickar tillbaka en tröja.', 'Hon sparkar från hörnet av planen.', 'Hon går tillbaka till försvaret.'],
     'Mia tar returen och skjuter, men bollen går över.', 'ゴールキーパーがはじいたボールを、ミアが{取|と}ってシュートします。'),
  ch('q3', 'detail', 'Varför räknas inte det andra målet?', ['Spelaren stod offside.', 'Bollen gick inte in.', 'Matchen var slut.', 'Hon tog bollen med handen.'],
     'Strax efter gör hon mål igen, men domaren blåser för offside.', '{審判|しんぱん}がオフサイドの{笛|ふえ}を{吹|ふ}いたからです。'),
  tf('q4', 'inference', 'Mias lag vinner matchen.', False,
     'Matchen slutar 1–1.', '{試合|しあい}は1{対|たい}1の{引|ひ}き{分|わ}けです。'),
  tf('q5', 'usage', 'Erik och hans kollega spelar två mot två.', False,
     'Han spelar tennis med en kollega, och de spelar singel, en mot en.', 'シングルスなので、{一人|ひとり}{対|たい}{一人|ひとり}です。'),
 ])
conv = ('Ni pratar om bollsporter och om att titta på eller spela match.',
 ['Har du spelat fotboll eller tennis någon gång? Hur gick det?', 'Är du bäst i försvar eller i anfall? Varför?', 'Kan du förklara offside med egna ord?', 'Vill du hellre spela match eller titta på en match? Varför?'])
v2(206, 'matcher-och-regler-i-bollsport', 'Matcher och regler i bollsport', '{球技|きゅうぎ}の{試合|しあい}とルール',
   'Lär dig följa och berätta om en match i fotboll eller tennis: vad som händer på planen och vad de vanligaste reglerna heter.',
   'サッカーやテニスの{試合|しあい}を{見|み}て、フィールドで{何|なに}が{起|お}きるか、よく{聞|き}くルールの{名前|なまえ}を{理解|りかい}し、{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'bollsport'])

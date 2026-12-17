import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.spela.1', defSv='Göra musik, till exempel på piano, eller sätta på musik.',
    defJa='ピアノなどで{音楽|おんがく}を{奏|かな}でる、または{音楽|おんがく}をかける。')
fix('s.spela.4', examples=[{'sv': 'Han spelade glad, men alla visste att han var ledsen.', 'ja': '{彼|かれ}は{楽|たの}しそうなふりをしていましたが、{本当|ほんとう}は{悲|かな}しいことをみんな{知|し}っていました。'}])
reading = ('Fotboll på lördag', [
 'Mia är elva år och spelar fotboll i ett lag i sin stad. I hennes ålder spelar man nio mot nio på en mindre plan. Laget tränar två kvällar i veckan på planen bakom skolan, och på lördagarna spelar de match. Aiko och Erik brukar stå vid planen och titta.',
 'Den här lördagen möter Mias lag ett lag från en stad i närheten. Det regnar lite, men ingen bryr sig. Mia får spela i första halvlek. Hon sparkar bollen långt och passar ofta till sina kompisar. Efter tjugo minuter får laget en frispark. Bollen slås in framför målet, och Mia nickar den mot mål, men målvakten tar den.',
 'I andra halvlek gör det andra laget mål på ett skott från långt håll. Sedan får Mias lag en hörna. Bollen hamnar framför målet, och en flicka i laget sätter den i nätet. Nu står det 1–1. Strax efter sätter hon bollen i nätet igen, men domaren säger att det inte räknas.',
 '– Varför räknas det inte? frågar Aiko. Erik försöker förklara regeln, men det är inte så lätt. – Det handlar om var spelaren står när bollen passas, säger han till slut.',
 'I sista minuten får Mias lag en straff. Mia skjuter, och bollen går in. Nu står det 2–1, och strax efter är matchen slut. – Vi vann! ropar Mia. Hemma visar Aiko en bild av matchen för sin mamma i Japan, som aldrig har sett Mia spela fotboll.'],
 [ch('q1', 'detail', 'När spelar Mias lag match?', ['På lördagarna', 'På söndagarna', 'Två kvällar i veckan', 'Bara på sommaren'],
     'Laget tränar två kvällar i veckan på planen bakom skolan, och på lördagarna spelar de match.', '{土曜日|どようび}に{試合|しあい}をします。'),
  ch('q2', 'detail', 'Vad händer när Mia nickar bollen mot målet?', ['Målvakten tar bollen', 'Det blir mål', 'Bollen går över målet', 'Domaren blåser av matchen'],
     'Bollen slås in framför målet, och Mia nickar den mot mål, men målvakten tar den.', 'ゴールキーパーがボールを{取|と}ります。'),
  ch('q3', 'usage', 'Vad gör Mia när hon passar?', ['Hon skickar bollen till en kompis i laget', 'Hon tar bollen med händerna', 'Hon sparkar bollen ut från planen', 'Hon står i målet'],
     'Hon sparkar bollen långt och passar ofta till sina kompisar.', '「passa」は、ボールを{同|おな}じチームの{仲間|なかま}に{送|おく}ることです。'),
  tf('q4', 'detail', 'Mia gör mål på straffen i sista minuten.', True,
     'Mia skjuter, och bollen går in.', 'ミアがシュートして、ボールはゴールに{入|はい}ります。'),
  tf('q5', 'inference', 'Aikos mamma bor inte i Sverige.', True,
     'Hemma visar Aiko en bild av matchen för sin mamma i Japan, som aldrig har sett Mia spela fotboll.', 'アイコのお{母|かあ}さんは{日本|にほん}に{住|す}んでいます。')])
conv = ('Ni pratar om fotboll och om att titta på eller spela match.',
 ['Har du spelat fotboll någon gång? Var på planen spelade du?', 'Är fotboll stort i Japan? Vilka sporter tittar man mest på där?',
  'Kan du förklara en regel i fotboll med egna ord?', 'Vill du hellre spela match eller titta på en match? Varför?'])
vd(206, 'fotboll-pa-lordag', 'Fotboll på lördag', '{土曜日|どようび}のサッカー',
   'Lär dig att berätta vad som händer på planen under en fotbollsmatch och vad spelarna och målvakten gör.',
   'サッカーの{試合|しあい}でフィールドの{上|うえ}で{何|なに}が{起|お}きているか、{選手|せんしゅ}やゴールキーパーが{何|なに}をしているかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['sport', 'bollsport', 'fotboll'])

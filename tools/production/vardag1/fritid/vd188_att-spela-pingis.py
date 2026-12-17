import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.skruv.2', explanation={
    'sv': 'Skruv är när bollen snurrar runt sig själv medan den flyger. I bordtennis och tennis är skruv mycket viktigt: en boll med skruv kan hoppa högt, lågt eller åt sidan när den slår i bordet eller marken, och då blir den svår att returnera. Man säger att man ”sätter skruv på bollen” eller ”slår med skruv”. Slår man så att bollen snurrar bakåt kallas det underskruv.',
    'ja': '「skruv」は、ボールが{飛|と}びながら{回|まわ}ることです。{卓球|たっきゅう}やテニスでは{回転|かいてん}がとても{大切|たいせつ}で、{回転|かいてん}のかかったボールは{台|だい}や{地面|じめん}に{当|あ}たると{高|たか}く、{低|ひく}く、または{横|よこ}にはねるので、{打|う}ち{返|かえ}しにくくなります。「sätter skruv på bollen（ボールに{回転|かいてん}をかける）」「slår med skruv（{回転|かいてん}をかけて{打|う}つ）」と{言|い}います。ボールが{後|うし}ろ{向|む}きに{回|まわ}るように{打|う}つことを「underskruv（{下回転|したかいてん}、バックスピン）」と{言|い}います。'})
fix('s.rundpingis.1', examples=[{'sv': 'I skolan spelade vi ofta rundpingis.',
    'ja': '{学校|がっこう}では、よく{台|だい}の{周|まわ}りを{回|まわ}る{卓球|たっきゅう}をしていました。'}])
fix('s.klassiker.2', explanation={
    'sv': 'En svensk klassiker består av fyra lopp: Vasaloppet eller Engelbrektsloppet på skidor, Vätternrundan på cykel, Vansbrosimningen och Lidingöloppet, som man springer på stigar i skogen. Alla fyra ska klaras inom tolv månader, och man får börja med vilket lopp man vill. I vardagen säger man bara att man gör klassikern.',
    'ja': '「En svensk klassiker（スウェーデン・クラシック）」は4つのレースからなります。スキーのヴァーサロペット（またはエンゲルブレクツロペット）、{自転車|じてんしゃ}のヴェッテルンルンダン、{水泳|すいえい}のヴァンスブロシムニンゲン、そして{森|もり}の{小道|こみち}を{走|はし}るリーディンゲーロペットです。4つすべてを12か{月|げつ}のうちに{完走|かんそう}しなければならず、どのレースから{始|はじ}めてもかまいません。ふだんは「göra klassikern（クラシックをする）」と{言|い}います。'})
reading = ('Pingis på jobbet', [
 'På Kenjis jobb står det ett pingisbord i lunchrummet. Varje dag efter lunch spelar några kollegor ett parti pingis. Kenji spelade bordtennis i en klubb när han gick i skolan i Japan, men han har inte hållit i en racket på tio år.',
 'En dag frågar Johan om Kenji vill spela. Kenji tar racketen och slår en serve med mycket skruv. Bollen hoppar åt sidan, och Johan missar. – Vad var det där? skrattar Johan. – Skruv, säger Kenji. Det är det viktigaste i bordtennis.',
 'Johan lärde sig spela i skolan när han var ung. Han returnerar de flesta bollar över nätet, men han spelar nästan bara forehand. Kenji slår hellre backhand. Man spelar till elva poäng och måste vinna med två poäng. Kenji vinner med 11–7. Den sista bollen blir en kantboll, och Kenji säger förlåt, så som man brukar göra i bordtennis.',
 '– I skolan spelade vi mest rundpingis, berättar Johan. Tio personer springer runt bordet, och den som missar åker ut. Kenji har aldrig hört talas om det. Nästa dag spelar hela kontoret rundpingis efter lunch.',
 'Efter matchen berättar Johan att han tränar för klassikern i år. – Fyra långa lopp på ett år, säger han stolt. Deras kollega Karin gjorde en triathlon förra sommaren: först simma, sedan cykla och sist springa. – Det låter jobbigt, säger Kenji. Jag stannar nog vid pingisbordet.'],
 [ch('q1', 'detail', 'Var står pingisbordet?', ['I lunchrummet', 'I källaren', 'I en klubb', 'Utomhus'],
     'På Kenjis jobb står det ett pingisbord i lunchrummet.', '{職場|しょくば}の{休憩室|きゅうけいしつ}にあります。'),
  ch('q2', 'inference', 'Varför missar Johan Kenjis serve?', ['Bollen har mycket skruv', 'Bollen går i nätet', 'Johan har ingen racket', 'Kenji slår för högt'],
     'Kenji tar racketen och slår en serve med mycket skruv.', 'ボールに{強|つよ}い{回転|かいてん}がかかっていて、{横|よこ}にはねたからです。'),
  ch('q3', 'usage', 'Vad gör kollegorna när de spelar ett parti pingis?', ['De spelar en match från början till slut', 'De köper ett nytt bord', 'De tittar på pingis på tv', 'De tränar bara serve'],
     'Varje dag efter lunch spelar några kollegor ett parti pingis.', '「ett parti」は、ゲームを{始|はじ}めから{終|お}わりまで{一回|いっかい}することです。'),
  tf('q4', 'detail', 'I rundpingis springer spelarna runt bordet.', True,
     'Tio personer springer runt bordet, och den som missar åker ut.', '{台|だい}の{周|まわ}りを{走|はし}り、ミスした{人|ひと}は{抜|ぬ}けます。'),
  tf('q5', 'inference', 'Kenji vill också göra klassikern.', False,
     '– Det låter jobbigt, säger Kenji.', 'ケンジは「{大変|たいへん}そうだ」と{言|い}って、{卓球|たっきゅう}を{続|つづ}けるつもりです。')])
conv = ('Ni pratar om pingis och om långa lopp.',
 ['Har du spelat pingis? Var spelade du?', 'Är bordtennis populärt i Japan? Varför, tror du?',
  'Vad brukar man göra när man vinner en poäng på en kantboll? Varför, tror du?', 'Skulle du vilja göra en triathlon eller klassikern? Varför eller varför inte?'])
vd(188, 'att-spela-pingis', 'Att spela pingis', '{卓球|たっきゅう}をする',
   'Lär dig att prata om pingis och bordtennis: hur man slår och returnerar bollen, hur poängen räknas och vad svenskar menar med rundpingis.',
   '{卓球|たっきゅう}について、ボールの{打|う}ち{方|かた}や{返|かえ}し{方|かた}、{点|てん}の{数|かぞ}え{方|かた}、スウェーデンの「rundpingis」とは{何|なに}かを{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'bollsport'],
   factSources=[('I bordtennis spelar man till elva poäng och måste vinna med minst två poängs marginal; en boll som träffar bordets kant räknas.', 'Svenska Bordtennisförbundet, Spelregler (ITTF:s regler)', 'årligen'),
                ('En svensk klassiker består av Vasaloppet (eller Engelbrektsloppet), Vätternrundan, Vansbrosimningen och Lidingöloppet inom tolv månader.', 'En Svensk Klassiker (ensvenskklassiker.se)', 'årligen')])

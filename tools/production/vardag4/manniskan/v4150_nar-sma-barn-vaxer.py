import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Ett besök på BVC', [
 'Ida har två barn: Maja, som är två och ett halvt, och lillebror Albin, som är sju månader. I dag har de en tid på BVC, där en sköterska följer hur barnen växer.',
 'Först är det Albins tur. Han ligger på bordet och jollrar glatt. Han har just börjat få tänder och sover sämre på nätterna. – Det är helt normalt, säger sköterskan. Hon ser också att han kan sitta själv och ta saker med båda händerna.',
 'Sedan pratar de om Maja. Hon tog sina första steg när hon var ett år, och nu springer och klättrar hon överallt. – Grovmotoriken är det inget fel på, skrattar sköterskan. Finmotoriken är också bra: hon kan rita och äta med sked själv.',
 'Ida berättar att Maja är mitt i trotsåldern. Hon säger nej till allt och vill vara självständig. Hon vill klä på sig själv, även när de har bråttom. Sköterskan frågar också om hennes språkutveckling. Maja säger redan korta meningar, så där finns inga problem.',
 'När de kommer hem ringer Idas pappa från sjukhuset. Han har gallsten, och en sten har fastnat i en gallgång. Nu ska läkarna ta bort den.'],
 [ch('q1', 'detail', 'Hur gammal är Albin?', ['Sju månader', 'Ett år', 'Två och ett halvt år', 'Elva månader'],
     'Ida har två barn: Maja, som är två och ett halvt, och lillebror Albin, som är sju månader.', 'アルビンは{生後|せいご}7か{月|げつ}です。'),
  tf('q2', 'detail', 'Albin sover sämre för att tänderna kommer.', True,
     'Han har just börjat få tänder och sover sämre på nätterna.', 'アルビンは{歯|は}が{生|は}え{始|はじ}めたので、{夜|よる}よく{眠|ねむ}れません。'),
  ch('q3', 'usage', 'Vilken rörelse tränar grovmotoriken?', ['Att springa och klättra', 'Att rita', 'Att äta med sked', 'Att knäppa knappar'],
     'Hon tog sina första steg när hon var ett år, och nu springer och klättrar hon överallt.', '{粗大|そだい}{運動|うんどう}は{走|はし}る・よじ{登|のぼ}るなど{全身|ぜんしん}を{使|つか}う{大|おお}きな{動|うご}きです。'),
  ch('q4', 'inference', 'Hur märks det att Maja är i trotsåldern?', ['Hon säger nej till allt.', 'Hon jollrar mycket.', 'Hon sover dåligt.', 'Hon kan inte gå.'],
     'Hon säger nej till allt och vill vara självständig.', 'マヤは{何|なん}にでも「いや」と{言|い}い、{自分|じぶん}でやりたがります。'),
  tf('q5', 'detail', 'Idas pappa ringer från BVC.', False,
     'När de kommer hem ringer Idas pappa från sjukhuset.', 'お{父|とう}さんは{病院|びょういん}から{電話|でんわ}をかけてきました。')])
conv = ('Ni pratar om hur små barn växer och lär sig nya saker.',
 ['Vad kommer du ihåg om när du eller ett barn du känner lärde sig gå eller prata?', 'Hur kan föräldrar hjälpa ett barns språkutveckling?',
  'Hur gör man när ett barn är i trotsåldern?', 'Hur följer man små barns utveckling i Japan?'])
v4(150, 'nar-sma-barn-vaxer', 'När små barn växer', '{小|ちい}さな{子|こ}どもが{育|そだ}つとき',
   'Lär dig prata om hur små barn utvecklas och förstå vad en sköterska säger vid ett besök på BVC.',
   '{小|ちい}さな{子|こ}どもの{発達|はったつ}について{話|はな}し、{乳幼児|にゅうようじ}{健診|けんしん}で{看護師|かんごし}が{言|い}うことを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'barn', 'familj'])

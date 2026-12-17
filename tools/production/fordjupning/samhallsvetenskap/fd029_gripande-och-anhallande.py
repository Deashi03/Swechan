import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.handfängsel.1', examples=[
    {'sv': 'Polisen satte handfängsel på mannen.', 'ja': '{警察|けいさつ}は{男|おとこ}に{手錠|てじょう}をかけました。'},
    {'sv': 'Den misstänkta mannen fördes ut ur huset i handfängsel.', 'ja': '{容疑者|ようぎしゃ}の{男|おとこ}は{手錠|てじょう}をかけられたまま{家|いえ}から{連|つ}れ{出|だ}されました。'}])
fix('s.anhållande.1', examples=[
    {'sv': 'Anhållandet gäller bara i några dagar.', 'ja': 'この{身柄|みがら}{拘束|こうそく}は{数日間|すうじつかん}しか{有効|ゆうこう}ではありません。'},
    {'sv': 'Mannen släpptes direkt när anhållandet tog slut.', 'ja': '{身柄|みがら}の{拘束|こうそく}が{終|お}わると、{男|おとこ}はすぐに{釈放|しゃくほう}されました。'}])
reading = ('Från gripande till anhållande', [
 'Den som tas på bar gärning, alltså just när hen håller på att begå ett brott, kan gripas direkt. I sådana fall får även en vanlig människa gripa personen, men hen måste då lämna personen till polisen så snart som möjligt. Oftast är det ändå polisen som griper någon.',
 'Ett gripande ska helst gå lugnt till, men ibland gör personen motstånd och försöker springa iväg eller slår. Då kan polisen sätta handfängsel på hen. Den som använder våld för att göra motstånd kan få straff för det, även om det senare visar sig att hen inte hade gjort det första brottet.',
 'Att frihetsberöva en människa är något mycket allvarligt, och därför har lagen tydliga regler. Den som är frihetsberövad har rätt att få veta varför. Polisen måste också förhöra personen snabbt efter gripandet.',
 'Efter förhöret beslutar en jurist som leder utredningen om man ska anhålla personen. Ett anhållande betyder att personen får stanna kvar i en cell medan utredningen fortsätter. Anhållandet gäller bara i några dagar. Om personen ska stanna kvar längre måste en domstol besluta om det.',
 'Under tiden arbetar polisen med bevisen. Ett skoavtryck på brottsplatsen kan jämföras med skorna hos den misstänkta personen, och blodspår kan visa vem som har varit på platsen. Om bevisen inte räcker måste personen släppas, men hen kan fortfarande vara misstänkt.'],
 [ch('q1', 'usage', 'Vad betyder det att någon tas på bar gärning?', ['Hen ses just när hen begår brottet', 'Hen hittas hemma dagen efter', 'Polisen får ett tips om hen', 'Hen syns på en film efteråt'],
     'Den som tas på bar gärning, alltså just när hen håller på att begå ett brott, kan gripas direkt.', '「på bar gärning」は、{犯罪|はんざい}をしているちょうどその{時|とき}に{見|み}つかる、という{意味|いみ}です。'),
  tf('q2', 'detail', 'Bara polisen får gripa någon som tas på bar gärning.', False,
     'I sådana fall får även en vanlig människa gripa personen, men hen måste då lämna personen till polisen så snart som möjligt.', '{現行犯|げんこうはん}なら{一般|いっぱん}の{人|ひと}も{逮捕|たいほ}できますが、すぐに{警察|けいさつ}に{引|ひ}き{渡|わた}さなければなりません。'),
  ch('q3', 'detail', 'Hur länge gäller ett anhållande?', ['Bara i några dagar', 'I ett helt år', 'Tills personen själv vill gå', 'I en timme'],
     'Anhållandet gäller bara i några dagar.', '{身柄|みがら}の{拘束|こうそく}は{数日間|すうじつかん}だけ{有効|ゆうこう}です。'),
  tf('q4', 'inference', 'Ett skoavtryck kan hjälpa polisen att visa vem som har varit på brottsplatsen.', True,
     'Ett skoavtryck på brottsplatsen kan jämföras med skorna hos den misstänkta personen, och blodspår kan visa vem som har varit på platsen.', '{現場|げんば}の{靴|くつ}の{跡|あと}を{容疑者|ようぎしゃ}の{靴|くつ}と{比|くら}べることができます。'),
  ch('q5', 'inference', 'Varför har lagen tydliga regler för när man får frihetsberöva någon?', ['För att det är något mycket allvarligt', 'För att polisen har för lite tid', 'För att cellerna är för små', 'För att vittnen ska kunna vittna'],
     'Att frihetsberöva en människa är något mycket allvarligt, och därför har lagen tydliga regler.', '{人|ひと}の{自由|じゆう}を{奪|うば}うことはとても{重大|じゅうだい}なので、{法律|ほうりつ}にはっきりした{規則|きそく}があります。')])
conv = ('Ni pratar om vad som händer när polisen griper någon.',
 ['Vad tycker du om att vanliga människor ibland får gripa någon på bar gärning?', 'Varför tror du att bara en domstol får besluta att någon ska stanna kvar länge?',
  'Hur skulle du känna dig om du var frihetsberövad men oskyldig?', 'Vad vet du om hur gripanden går till i Japan?'])
fd(29, 'gripande-och-anhallande', 'Gripande och anhållande', '{逮捕|たいほ}と{身柄|みがら}{拘束|こうそく}',
   'Lär dig förklara vad som händer från det att någon grips tills det blir ett anhållande, vem som bestämmer i varje steg och vilka rättigheter den gripna har.',
   '{人|ひと}が{逮捕|たいほ}されてから{身柄|みがら}{拘束|こうそく}が{決|き}まるまでに{何|なに}が{起|お}きるか、それぞれの{段階|だんかい}で{誰|だれ}が{決|き}めるか、そして{逮捕|たいほ}された{人|ひと}にどんな{権利|けんり}があるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'polis'])

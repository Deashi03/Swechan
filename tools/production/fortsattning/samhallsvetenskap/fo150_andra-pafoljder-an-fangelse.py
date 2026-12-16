import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Straff utanför fängelset', [
 'Fängelse är inte den enda påföljden för brott. För många brott kan domstolen välja en påföljd där den dömde får bo kvar hemma. Vilken påföljd det blir beror på brottet, på personen och på om det finns förmildrande omständigheter, till exempel att personen var mycket ung.',
 'Den som inte har begått brott förut kan få villkorlig dom. Då behöver man inte sitta i fängelse, men det finns en prövotid på två år. Om man begår ett nytt brott under prövotiden kan straffet bli hårdare. Domstolen tar alltid hänsyn till återfall, alltså om personen redan har dömts för brott tidigare.',
 'Om det finns en risk för nya brott kan domstolen i stället döma till skyddstillsyn. Då har den dömde kontakt med en person som ska stödja och kontrollera, och måste följa vissa regler under tre år. Båda påföljderna kan kombineras med samhällstjänst, alltså arbete utan lön under ett visst antal timmar.',
 'Unga som var under 21 år när de begick brottet kan få ungdomstjänst. Den som har dömts till fängelse i högst sex månader kan ibland avtjäna straffet hemma med fotboja. Och den som har begått ett brott på grund av en allvarlig sjukdom kan få rättspsykiatrisk vård i stället för fängelse.',
 'Tanken bakom alla dessa påföljder är densamma: brottsligheten ska minska. Många som har suttit i fängelse begår nya brott. Därför är det ofta bättre att personen kan behålla sitt arbete och sina kontakter.'],
 [ch('q1', 'detail', 'Hur lång är prövotiden vid villkorlig dom?', ['Två år', 'Tre år', 'Sex månader', 'Ett år'],
     'Då behöver man inte sitta i fängelse, men det finns en prövotid på två år.', '{条件|じょうけん}つき{判決|はんけつ}の{試験期間|しけんきかん}は2{年|ねん}です。'),
  tf('q2', 'inference', 'Skyddstillsyn passar bäst för den som inte har någon risk att begå nya brott.', False,
     'Om det finns en risk för nya brott kan domstolen i stället döma till skyddstillsyn.', '{保護観察|ほごかんさつ}は、{再犯|さいはん}の{危険|きけん}がある{人|ひと}に{使|つか}われます。'),
  ch('q3', 'usage', 'Vad kallas arbete utan lön som en vuxen dömd person måste göra?', ['Samhällstjänst', 'Ungdomstjänst', 'Fotboja', 'Prövotid'],
     'Båda påföljderna kan kombineras med samhällstjänst, alltså arbete utan lön under ett visst antal timmar.', '{大人|おとな}の{無給|むきゅう}の{仕事|しごと}は「samhällstjänst（{社会奉仕|しゃかいほうし}）」です。'),
  tf('q4', 'detail', 'Med fotboja kan man avtjäna ett kort fängelsestraff hemma.', True,
     'Den som har dömts till fängelse i högst sex månader kan ibland avtjäna straffet hemma med fotboja.', '6か{月|げつ}{以下|いか}の{拘禁刑|こうきんけい}なら、{電子足輪|でんしあしわ}をつけて{自宅|じたく}で{服役|ふくえき}できることがあります。'),
  ch('q5', 'inference', 'Varför är det ofta bättre att den dömde får bo kvar hemma?', ['Hon kan behålla sitt arbete och sina kontakter', 'Det blir billigare för henne', 'Hon slipper all kontroll', 'Domstolen behöver inte välja påföljd'],
     'Därför är det ofta bättre att personen kan behålla sitt arbete och sina kontakter.', '{仕事|しごと}や{人|ひと}とのつながりを{保|たも}てると、{再犯|さいはん}しにくくなるからです。')])
conv = ('Ni diskuterar om det är bättre att straffa med fängelse eller med andra påföljder.',
 ['Vilken påföljd tycker du passar bäst för en ung person som har stulit för första gången?', 'Vad kan vara en förmildrande omständighet?',
  'Tror du att fotboja är ett riktigt straff? Varför eller varför inte?', 'Vad tror du är det bästa sättet att minska brottsligheten?'])
fo(150, 'andra-pafoljder-an-fangelse', 'Andra påföljder än fängelse', '{拘禁刑|こうきんけい}{以外|いがい}の{刑事制裁|けいじせいさい}',
   'Lär dig beskriva de påföljder som domstolen kan välja i stället för fängelse och varför de finns.',
   '{裁判所|さいばんしょ}が{拘禁刑|こうきんけい}の{代|か}わりに{選|えら}べる{刑事制裁|けいじせいさい}と、それがある{理由|りゆう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['juridik', 'brott'])

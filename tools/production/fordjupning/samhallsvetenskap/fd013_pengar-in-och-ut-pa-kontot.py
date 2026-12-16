import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.clearingnummer.1', explanation={
    'sv': 'I Sverige består ett kontonummer av två delar. Först kommer clearingnumret, som har fyra eller fem siffror och visar vilken bank kontot tillhör. Sedan kommer själva kontonumret. När man för över pengar till ett konto i en annan bank måste man skriva båda delarna.',
    'ja': 'スウェーデンの{口座番号|こうざばんごう}は{二|ふた}つの{部分|ぶぶん}からできています。まず4{桁|けた}か5{桁|けた}のクリアリング{番号|ばんごう}があり、どの{銀行|ぎんこう}の{口座|こうざ}かを{示|しめ}します。その{後|あと}に{口座番号|こうざばんごう}そのものが{続|つづ}きます。ほかの{銀行|ぎんこう}の{口座|こうざ}にお{金|かね}を{送|おく}るときは、{両方|りょうほう}を{入力|にゅうりょく}しなければなりません。'})
fix('s.föra-över.1', explanation={
    'sv': 'Att föra över pengar betyder att flytta pengar från ett konto till ett annat, mellan sina egna konton eller till någon annan. Man gör det oftast i internetbanken eller i mobilen. I vardagen säger man också att man flyttar pengar.',
    'ja': '「föra över」は、{自分|じぶん}の{口座|こうざ}どうし、または{他|た}の{人|ひと}の{口座|こうざ}へ、お{金|かね}を{移|うつ}すことです。ふつうはインターネットバンキングやスマートフォンで{行|おこな}います。{日常|にちじょう}では「flytta pengar」とも{言|い}います。'})
fix('s.stående-överföring.1',
    defSv='Ett sätt att låta banken automatiskt föra över samma summa varje månad, till exempel efter löningen.',
    defJa='たとえば{給料日|きゅうりょうび}の{後|あと}に、{毎月|まいつき}{同|おな}じ{金額|きんがく}を{銀行|ぎんこう}が{自動的|じどうてき}に{振|ふ}り{込|こ}むしくみ。',
    explanation={
    'sv': 'En stående överföring ställer man in en gång i internetbanken. Sedan flyttar banken samma summa varje månad på ett visst datum. Många använder det för att spara: pengarna går till sparkontot direkt efter löningen. Det liknar autogiro, men med autogiro är det ett företag som drar pengar för en räkning.',
    'ja': '「stående överföring」は、インターネットバンキングで{一度|いちど}{設定|せってい}しておく{送金|そうきん}です。その{後|あと}は{銀行|ぎんこう}が{毎月|まいつき}{決|き}まった{日|ひ}に{同|おな}じ{金額|きんがく}を{移|うつ}します。{給料日|きゅうりょうび}のすぐ{後|あと}に{貯蓄口座|ちょちくこうざ}へお{金|かね}を{移|うつ}すために{使|つか}う{人|ひと}が{多|おお}いです。「autogiro（{口座振替|こうざふりかえ}）」と{似|に}ていますが、autogiroは{会社|かいしゃ}が{請求|せいきゅう}の{代金|だいきん}を{引|ひ}き{落|お}とすものです。'})
reading = ('Hur ett bankkonto fungerar', [
 'Ett bankkonto är i grunden en lista över pengar som kommer in och går ut. Varje konto har ett kontonummer. I Sverige börjar det med ett clearingnummer på fyra eller fem siffror, som visar vilken bank kontot finns i. Efter clearingnumret kommer själva numret på kontot.',
 'Pengar som kommer in på kontot kallas en insättning. Det kan vara lönen, pengar från en vän eller kontanter som man sätter in själv. När pengar går ut kallas det ett uttag, till exempel när man betalar med kort eller tar ut kontanter. Saldot är det som finns kvar på kontot just nu: alla insättningar minus alla uttag.',
 'I dag gör de flesta sina bankärenden i internetbanken eller i en app i mobilen. Där kan man betala räkningar och föra över pengar mellan sina egna konton eller till någon annan. Om man ska föra över pengar till en annan bank måste man skriva både clearingnumret och kontonumret. Ett fel i en siffra kan göra att pengarna hamnar hos fel person.',
 'Den som vill spara kan göra en stående överföring. Då flyttar banken samma summa varje månad, till exempel dagen efter löningen, från lönekontot till ett sparkonto. Det är ett enkelt sätt att spara, eftersom man inte behöver komma ihåg det själv.',
 'Ett kontoutdrag visar alla insättningar och uttag under en viss tid, med datum och belopp. Det är bra att läsa sitt kontoutdrag ibland för att se vart pengarna tar vägen. Ibland måste man också visa kontoutdrag, till exempel när man vill hyra en lägenhet eller låna pengar.'],
 [ch('q1', 'detail', 'Vad visar clearingnumret?', ['Vilken bank kontot finns i', 'Hur mycket pengar som finns på kontot', 'Vem som äger kontot', 'När lönen kommer in'],
     'I Sverige börjar det med ett clearingnummer på fyra eller fem siffror, som visar vilken bank kontot finns i.', 'クリアリング{番号|ばんごう}は、どの{銀行|ぎんこう}の{口座|こうざ}かを{示|しめ}します。'),
  ch('q2', 'usage', 'Vilket ord passar? Det som finns kvar på kontot just nu kallas …', ['saldot', 'uttaget', 'kontoutdraget', 'clearingnumret'],
     'Saldot är det som finns kvar på kontot just nu: alla insättningar minus alla uttag.', '{今|いま}{口座|こうざ}に{残|のこ}っているお{金|かね}を「saldo（{残高|ざんだか}）」と{言|い}います。'),
  tf('q3', 'detail', 'När man betalar med kort blir det ett uttag från kontot.', True,
     'När pengar går ut kallas det ett uttag, till exempel när man betalar med kort eller tar ut kontanter.', 'カードで{払|はら}うと、{口座|こうざ}からお{金|かね}が{出|で}ていくので「uttag（{引|ひ}き{出|だ}し）」になります。'),
  tf('q4', 'inference', 'Med en stående överföring måste man själv komma ihåg att flytta pengarna varje månad.', False,
     'Det är ett enkelt sätt att spara, eftersom man inte behöver komma ihåg det själv.', '{定期送金|ていきそうきん}は{銀行|ぎんこう}が{自動|じどう}で{行|おこな}うので、{自分|じぶん}で{覚|おぼ}えておく{必要|ひつよう}はありません。'),
  ch('q5', 'inference', 'Vad kan hända om man skriver fel siffra när man för över pengar?', ['Pengarna kan hamna hos fel person', 'Banken stänger kontot', 'Saldot blir dubbelt så stort', 'Man får ett nytt clearingnummer'],
     'Ett fel i en siffra kan göra att pengarna hamnar hos fel person.', '{数字|すうじ}をひとつまちがえると、お{金|かね}が{別|べつ}の{人|ひと}に{届|とど}いてしまうことがあります。')])
conv = ('Ni pratar om hur ni sköter era bankärenden.',
 ['Använder du internetbanken, en app eller går du till banken?', 'Hur ofta kollar du saldot på ditt konto?',
  'Har du en stående överföring till ett sparkonto? Varför eller varför inte?', 'Hur skiljer sig bankkonton i Japan från bankkonton i Sverige?'])
fd(13, 'pengar-in-och-ut-pa-kontot', 'Pengar in och ut på kontot', '{口座|こうざ}のお{金|かね}の{出入|でい}り',
   'Lär dig förklara hur ett svenskt bankkonto fungerar: hur kontonumret är byggt, hur pengar kommer in och går ut och hur du följer dina pengar i internetbanken.',
   'スウェーデンの{銀行口座|ぎんこうこうざ}のしくみ、つまり{口座番号|こうざばんごう}の{構成|こうせい}、お{金|かね}の{出入|でい}り、インターネットバンキングでお{金|かね}の{動|うご}きを{確|たし}かめる{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['ekonomi', 'bank'])

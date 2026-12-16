import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.på-fri-fot.1', examples=[
    {'sv': 'Den misstänkta mannen är på fri fot igen.', 'ja': '{容疑者|ようぎしゃ}の{男|おとこ}は{再|ふたた}び{自由|じゆう}の{身|み}になっています。'},
    {'sv': 'Polisen tror att gärningspersonen fortfarande är på fri fot.', 'ja': '{警察|けいさつ}は、{犯人|はんにん}がまだ{捕|つか}まっていないと{考|かんが}えています。'}])
reading = ('Tvångsmedel i en utredning', [
 'När polisen arbetar med ett brott får de ibland använda tvångsmedel. Det är saker som polisen får göra mot en person fast personen inte vill, till exempel gripa hen, häkta hen eller leta i hens bostad. Eftersom tvångsmedel är allvarliga får de bara användas när lagen tillåter det.',
 'Ett vanligt tvångsmedel är husrannsakan. Då får polisen genomsöka en bostad, ett rum eller en bil för att hitta bevis. Om ingen öppnar dörren kan polisen bryta upp den. Beslutet fattas oftast av den som leder utredningen, men om det är bråttom får polisen göra husrannsakan direkt.',
 'Den som har gripits och anhållits kan inte sitta i en cell hur länge som helst. Om personen ska stanna kvar längre måste en domstol besluta att häkta hen. Då måste personen vara misstänkt på sannolika skäl, och det måste också finnas ett särskilt skäl.',
 'Ett sådant skäl är flyktfara, alltså risken att personen flyr och gömmer sig. Ett annat är att personen kan försvåra utredningen, till exempel genom att förstöra bevis eller prata med vittnen. Den som häktas får sitta på ett häkte. Där väntar hen på domstolen, men hen är inte dömd.',
 'Om domstolen inte tycker att det finns skäl att häkta personen släpps hen på fri fot. Hen kan ändå vara misstänkt, och utredningen fortsätter. När någon har anhållits ska polisen också underrätta en närstående, till exempel en förälder eller en partner, om det inte skadar utredningen.'],
 [ch('q1', 'detail', 'Vem beslutar att häkta någon?', ['En domstol', 'Polisen på gatan', 'Den misstänkta personen själv', 'En närstående'],
     'Om personen ska stanna kvar längre måste en domstol besluta att häkta hen.', '{勾留|こうりゅう}を{決|き}めるのは{裁判所|さいばんしょ}です。'),
  ch('q2', 'usage', 'Vilket ord passar? Risken att en misstänkt person flyr och gömmer sig kallas …', ['flyktfara', 'tvångsmedel', 'husrannsakan', 'häkte'],
     'Ett sådant skäl är flyktfara, alltså risken att personen flyr och gömmer sig.', '{逃|に}げて{隠|かく}れるおそれを「flyktfara（{逃亡|とうぼう}のおそれ）」と{言|い}います。'),
  tf('q3', 'detail', 'Den som sitter på ett häkte är redan dömd.', False,
     'Där väntar hen på domstolen, men hen är inte dömd.', '{拘置所|こうちしょ}にいる{人|ひと}は{裁判|さいばん}を{待|ま}っているだけで、まだ{有罪|ゆうざい}ではありません。'),
  tf('q4', 'inference', 'Polisen får ibland bryta upp en dörr vid en husrannsakan.', True,
     'Om ingen öppnar dörren kan polisen bryta upp den.', '{誰|だれ}もドアを{開|あ}けなければ、{警察|けいさつ}はドアをこじ{開|あ}けることができます。'),
  ch('q5', 'inference', 'Varför kan det vara ett problem om en misstänkt person pratar med vittnen?', ['Hen kan försvåra utredningen', 'Hen blir då dömd direkt', 'Hen släpps då på fri fot', 'Hen kan då inte häktas'],
     'Ett annat är att personen kan försvåra utredningen, till exempel genom att förstöra bevis eller prata med vittnen.', '{目撃者|もくげきしゃ}と{話|はな}すことで、{捜査|そうさ}を{妨|さまた}げるおそれがあるからです。')])
conv = ('Ni pratar om vad polisen får och inte får göra under en utredning.',
 ['Varför tror du att bara en domstol får häkta någon?', 'Vad tycker du är viktigast att tänka på när polisen gör en husrannsakan?',
  'Varför ska en närstående underrättas när någon har anhållits?', 'Hur länge får man sitta i en cell innan rättegången i Japan, tror du?'])
fd(34, 'haktning-och-husrannsakan', 'Häktning och husrannsakan', '{勾留|こうりゅう}と{家宅捜索|かたくそうさく}',
   'Lär dig förklara vilka tvångsmedel polisen får använda, när en domstol kan häkta någon och vilka skäl som krävs för det.',
   '{警察|けいさつ}が{使|つか}える{強制処分|きょうせいしょぶん}、{裁判所|さいばんしょ}が{人|ひと}を{勾留|こうりゅう}できる{場合|ばあい}、そしてそれに{必要|ひつよう}な{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'polis'])

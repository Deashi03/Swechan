import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.säkerhetsavstånd.1', explanation={'sv': 'Ett säkerhetsavstånd behöver man till exempel vid en ledning som har fallit ner när det har blåst mycket, eftersom strömmen kan hoppa över en bit i luften. Det vanligaste verbet är hålla: man håller säkerhetsavstånd. Ordet används också i trafiken, om avståndet till bilen framför.',
 'ja': 'たとえば{強|つよ}い{風|かぜ}が{吹|ふ}いたあとで{電線|でんせん}が{落|お}ちているときには、{電気|でんき}が{空気|くうき}の{中|なか}を{少|すこ}し{飛|と}ぶことがあるので、{安全距離|あんぜんきょり}が{必要|ひつよう}です。いちばんよく{使|つか}う{動詞|どうし}は「hålla（{保|たも}つ）」です。{交通|こうつう}で{前|まえ}の{車|くるま}との{距離|きょり}についても{使|つか}います。'})
fix('s.stamnät.1', examples=[
 {'sv': 'Svenska kraftnät har ansvar för stamnätet.', 'ja': '{基幹送電網|きかんそうでんもう}はスウェーデン{国営送電会社|こくえいそうでんがいしゃ}が{管理|かんり}しています。'},
 {'sv': 'Regeringen vill bygga ut stamnätet snabbare.', 'ja': '{政府|せいふ}は{基幹送電網|きかんそうでんもう}をもっと{早|はや}く{増強|ぞうきょう}したいと{考|かんが}えています。'}])
reading = ('El kan vara livsfarlig', [
 'Elnätet i Sverige har flera nivåer. Stamnätet är de största ledningarna. De för el långa vägar, från kraftverken i norr till städerna i söder. Längst ut finns lokalnätet, med mindre ledningar och kablar som för fram elen till varje hus. Lokalnätet ägs av en nätägare, som man inte kan välja själv. Det bestäms av var man bor.',
 'På landet hänger många ledningar fortfarande på elstolpar av trä. När det blåser hårt kan träd falla över ledningarna, och då blir det strömavbrott. Det är nätägaren som ska laga ledningarna, och det är dit man ringer när strömmen är borta.',
 'En ledning som har fallit ner kan fortfarande ha ström. Det är livsfara att gå fram till den. Man ska hålla ett stort säkerhetsavstånd, eftersom strömmen kan gå genom marken en bit runt ledningen. Vid stora ledningar och transformatorer sitter det ofta en varningsskylt med en blixt.',
 'Även hemma kan el vara dödlig. Varje år sker elolyckor, till exempel när någon lagar en lampa utan att bryta strömmen eller använder en trasig sladd. Om någon har fått ström genom kroppen ska man aldrig röra personen innan man har brutit strömmen. Sedan ringer man 112.',
 'Elsäkerhet handlar om att använda el så att ingen blir skadad och ingen brand börjar. I Sverige får man byta en lampa eller en säkring själv, men arbete med elen i väggarna ska göras av en behörig elektriker.'],
 [ch('q1', 'detail', 'Vem ska man ringa när strömmen är borta?', ['Nätägaren', 'Elbolaget som säljer elen', 'Kommunen', 'En elektriker'],
     'Det är nätägaren som ska laga ledningarna, och det är dit man ringer när strömmen är borta.', '{停電|ていでん}のときに{電話|でんわ}するのは、{電線|でんせん}を{直|なお}す{責任|せきにん}がある{送配電事業者|そうはいでんじぎょうしゃ}です。'),
  tf('q2', 'detail', 'Man kan själv välja vem som äger lokalnätet där man bor.', False,
     'Lokalnätet ägs av en nätägare, som man inte kan välja själv.', '{配電網|はいでんもう}の{事業者|じぎょうしゃ}は{自分|じぶん}で{選|えら}べません。'),
  ch('q3', 'usage', 'Vad visar en varningsskylt med en blixt?', ['Att det finns farlig el i närheten', 'Att man får klättra upp i stolpen', 'Att strömmen är borta', 'Att elen kommer från stamnätet'],
     'Vid stora ledningar och transformatorer sitter det ofta en varningsskylt med en blixt.', '{大|おお}きな{送電線|そうでんせん}や{変圧器|へんあつき}のそばには、よく{稲妻|いなずま}のマークの{警戒|けいかい}{標識|ひょうしき}があります。'),
  tf('q4', 'inference', 'Det är säkert att gå nära en ledning som ligger på marken om den inte rör sig.', False,
     'En ledning som har fallit ner kan fortfarande ha ström.', '{落|お}ちた{電線|でんせん}にもまだ{電気|でんき}が{流|なが}れていることがあります。'),
  ch('q5', 'inference', 'Varför ska man inte röra en person som har fått ström genom kroppen?', ['För att man själv kan få ström om man inte har brutit strömmen', 'För att personen måste vila', 'För att elektrikern måste komma först', 'För att det är förbjudet att ringa 112'],
     'Om någon har fått ström genom kroppen ska man aldrig röra personen innan man har brutit strömmen.', '{電源|でんげん}を{切|き}る{前|まえ}に{感電|かんでん}した{人|ひと}に{触|さわ}ると、{自分|じぶん}も{感電|かんでん}するおそれがあります。')])
conv = ('Ni pratar om el, strömavbrott och säkerhet.',
 ['Har du varit med om ett långt strömavbrott? Vad gjorde du?', 'Vad får man laga själv när det gäller el där du kommer ifrån?',
  'Hänger elledningarna i luften eller går de under marken där du bor?', 'Vad skulle du göra om du såg en ledning som hade fallit ner?'])
fd(162, 'elnatet-och-elsakerheten', 'Elnätet och elsäkerheten', '{電力網|でんりょくもう}と{電気|でんき}の{安全|あんぜん}',
   'Lär dig förklara hur elnätet är uppbyggt, vem man kontaktar vid strömavbrott och hur man undviker och hanterar elolyckor.',
   '{電力網|でんりょくもう}のしくみや、{停電|ていでん}のときの{連絡先|れんらくさき}を{説明|せつめい}し、{感電事故|かんでんじこ}を{防|ふせ}ぐ{方法|ほうほう}と{起|お}きたときの{対応|たいおう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['energi', 'säkerhet'])

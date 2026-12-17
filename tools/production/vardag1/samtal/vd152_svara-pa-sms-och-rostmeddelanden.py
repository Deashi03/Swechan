import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.abonnent.1', explanation={
    'sv': 'Abonnent är ett formellt ord för den som har ett abonnemang, till exempel på en mobil eller en tidning. Många känner igen ordet från den röst som man hör när någon har stängt av sin mobil: då säger rösten att abonnenten inte kan svara. I vardagen säger man oftare kund.',
    'ja': '「abonnent」は、{携帯電話|けいたいでんわ}や{新聞|しんぶん}などの{契約|けいやく}をしている{人|ひと}を{指|さ}すかたい{言葉|ことば}です。{相手|あいて}が{携帯|けいたい}の{電源|でんげん}を{切|き}っているときに{流|なが}れる{録音|ろくおん}の{声|こえ}で、よく{耳|みみ}にします。「おかけになった{電話|でんわ}（abonnenten）は{出|で}られません」という{意味|いみ}です。ふだんは「kund（{客|きゃく}）」のほうがよく{使|つか}われます。'})
reading = ('Ett långt meddelande från Olle', [
 'När Markus kommer ut från gymmet har han ett röstmeddelande från sin vän Olle. Det är fyra minuter långt. Olle pratar om vädret, om sin nya cykel och om en film han har sett. Det är ett långrandigt meddelande.',
 'Först i slutet kommer det viktiga: – Jag har fest på lördag. Kan du komma? Svara snarast, för jag måste veta hur mycket mat jag ska köpa.',
 'Markus ringer Olle direkt. Men han hör bara en röst: ”Abonnenten kan inte svara för tillfället.” Olle har nog stängt av mobilen. Då skriver Markus ett sms i stället. Han har bråttom och skickar iväg det utan att läsa det en gång till.',
 'Efter en stund ser Markus att Olle har skrivit tillbaka. Han har bara svarat med ett frågetecken. Markus läser sitt sms igen och ser att han har skrivit ”Jag kommer på söndag!”. – Förlåt, jag skrev fel, skriver han. Jag menar lördag!',
 '”Toppen! Jag återkommer med adressen”, skriver Olle. Markus ler. Sedan raderar han det långa röstmeddelandet. Han vet redan allt han behöver veta.'],
 [ch('q1', 'detail', 'Hur långt är Olles röstmeddelande?', ['Fyra minuter', 'En minut', 'Tio minuter', 'Trettio sekunder'],
     'Det är fyra minuter långt.', 'メッセージは4{分|ふん}の{長|なが}さです。'),
  tf('q2', 'usage', 'Olles meddelande är långrandigt eftersom det viktiga kommer först.', False,
     'Först i slutet kommer det viktiga: – Jag har fest på lördag.', '{大事|だいじ}なことは{最後|さいご}に{来|き}ます。{関係|かんけい}のない{話|はなし}が{長|なが}いので「långrandig」です。'),
  ch('q3', 'inference', 'Varför kan Olle inte svara när Markus ringer?', ['Han har nog stängt av mobilen', 'Han pratar med någon annan', 'Markus har ringt fel', 'Han är på gymmet'],
     'Olle har nog stängt av mobilen.', 'オッレはたぶん{携帯|けいたい}の{電源|でんげん}を{切|き}っています。'),
  ch('q4', 'detail', 'Vad gör Markus fel i sitt sms?', ['Han skriver fel dag', 'Han skickar det till fel person', 'Han glömmer att skriva sitt namn', 'Han skriver att han inte kan komma'],
     'Markus läser sitt sms igen och ser att han har skrivit ”Jag kommer på söndag!”.', '{土曜日|どようび}のつもりが、「{日曜日|にちようび}」と{書|か}き{間違|まちが}えました。'),
  ch('q5', 'usage', 'Vad betyder det när Olle svarar med ett frågetecken?', ['Han förstår inte vad Markus menar', 'Han blir arg', 'Han är glad', 'Han vill ringa Markus'],
     'Han har bara svarat med ett frågetecken.', 'パーティーは{土曜日|どようび}なので、はてなマークだけの{返事|へんじ}は、「どういう{意味|いみ}？」と{思|おも}っていることを{表|あらわ}します。')])
conv = ('Du får ett röstmeddelande eller ett sms från en vän och ska svara.',
 ['Lyssnar du på röstmeddelanden, eller ringer du hellre tillbaka direkt?', 'Har du någon gång skickat iväg ett meddelande som blev fel?',
  'Hur snabbt skriver du tillbaka när någon skriver till dig?', 'Vad tycker du om långa röstmeddelanden?'])
vd(152, 'svara-pa-sms-och-rostmeddelanden', 'Svara på sms och röstmeddelanden', 'SMSや{留守電|るすでん}に{返事|へんじ}をする',
   'Lär dig förstå röstmeddelanden och sms, svara på dem och rätta något som blev fel när du skrev.',
   '{留守電|るすでん}やSMSの{内容|ないよう}を{理解|りかい}して{返事|へんじ}をし、{書|か}き{間違|まちが}えたときに{訂正|ていせい}できるようになります。',
   'B1', reading, conv, tags=['samtal', 'telefon', 'meddelanden'])

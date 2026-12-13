import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.logga.1', examples=[{'sv': 'Frysen loggar temperaturen var tionde minut.', 'ja': 'この{冷凍庫|れいとうこ}は10{分|ぷん}ごとに{温度|おんど}を{記録|きろく}します。'},
                           {'sv': 'Alla larm loggas, så att vi kan se vad som hände i natt.', 'ja': 'すべての{警報|けいほう}が{記録|きろく}されるので、{昨夜|さくや}{何|なに}があったかを{確認|かくにん}できます。'}])
fix('s.aktiv-vila.1', defSv='Lätt och lugn rörelse en dag när man vilar från träningen, till exempel en promenad eller en lugn cykeltur, i stället för att bara sitta still.')
reading = ('Tio kilometer före sommaren', [
 'Emma började springa i våras. Hennes träningsmål är att orka springa tio kilometer före sommaren. Hon loggar varje pass i en app, så att hon kan se hur långt och hur snabbt hon har sprungit.',
 'I början orkade hon bara två kilometer. Nu springer hon sju. I lördags satte hon personbästa på fem kilometer, och hon var mycket glad. Men dagen efter hade hon träningsvärk i hela benen.',
 'Hennes vän Lena har tränat i många år. – Du måste också vila, säger Lena. Musklerna blir starkare när du vilar, inte bara när du springer. Lyssna på kroppen. Om du är mycket trött eller har ont, ska du ta det lugnt.',
 'Därför har Emma nu två dagar i veckan med aktiv vila. Då cyklar hon lugnt till jobbet eller går en lång promenad med sin pappa. – Jag tränar inte, jag motionerar bara, säger pappan och skrattar.',
 'Efter två månader har Emma förbättrat sin tid på fem kilometer med tre minuter. Nästa vecka ska hon försöka springa tio kilometer för första gången.'],
 [ch('q1', 'detail', 'Vad är Emmas träningsmål?', ['Att orka springa tio kilometer', 'Att springa fem kilometer varje dag', 'Att cykla till jobbet', 'Att träna lika mycket som Lena'],
     'Hennes träningsmål är att orka springa tio kilometer före sommaren.', '{夏|なつ}までに10キロ{走|はし}れるようになることです。'),
  tf('q2', 'inference', 'Emma hade sprungit hårdare än vanligt i lördags.', True,
     'Men dagen efter hade hon träningsvärk i hela benen.', '{次|つぎ}の{日|ひ}に{脚|あし}が{筋肉痛|きんにくつう}になったので、いつもより{激|はげ}しく{走|はし}ったことがわかります。'),
  ch('q3', 'usage', 'Vad menar Lena med ”Lyssna på kroppen”?', ['Att märka hur kroppen mår och träna efter det', 'Att lyssna på musik när man springer', 'Att fråga en läkare varje vecka', 'Att springa varje dag'],
     'Om du är mycket trött eller har ont, ska du ta det lugnt.', '{体|からだ}の{状態|じょうたい}に{気|き}づいて、{疲|つか}れや{痛|いた}みがあれば{無理|むり}をしないという{意味|いみ}です。'),
  ch('q4', 'detail', 'Vad gör Emma på dagarna med aktiv vila?', ['Hon cyklar lugnt eller går en lång promenad', 'Hon springer tio kilometer', 'Hon ligger i soffan hela dagen', 'Hon tränar på gym'],
     'Då cyklar hon lugnt till jobbet eller går en lång promenad med sin pappa.', 'ゆっくり{自転車|じてんしゃ}で{通勤|つうきん}したり、お{父|とう}さんと{長|なが}い{散歩|さんぽ}をしたりします。'),
  tf('q5', 'usage', 'Emmas pappa rör på sig för att må bra, inte för att bli bättre i en sport.', True,
     '– Jag tränar inte, jag motionerar bara, säger pappan och skrattar.', '「motionera」は{健康|けんこう}のために{体|からだ}を{動|うご}かすことで、スポーツが{上達|じょうたつ}するための「träna」とは{少|すこ}し{違|ちが}います。')])
conv = ('Ni pratar om mål för träning och om hur man vilar.',
 ['Har du ett träningsmål just nu? Vad är det?', 'Loggar du din träning? Varför, eller varför inte?',
  'Vad gör du när du har träningsvärk?', 'Tränar du, eller motionerar du? Vad är skillnaden för dig?'])
vd(192, 'traningsmal-och-progression', 'Träningsmål och vila', 'トレーニングの{目標|もくひょう}と{休養|きゅうよう}',
   'Lär dig att berätta om mål för din träning, hur det går och varför vila också är en del av träningen.',
   '{自分|じぶん}のトレーニングの{目標|もくひょう}や{進|すす}み{具合|ぐあい}、そして{休|やす}むこともトレーニングの{一部|いちぶ}である{理由|りゆう}を{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'träning', 'hälsa'])

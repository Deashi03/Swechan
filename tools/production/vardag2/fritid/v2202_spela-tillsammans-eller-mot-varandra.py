import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.samarbetsspel.1', defSv='Ett spel där alla spelare samarbetar i stället för att försöka vinna över varandra. Alla vinner eller förlorar tillsammans.')
fix('s.besegra.1', examples=[
    {'sv': 'Kungens soldater besegrade fienden.', 'ja': '{王|おう}の{兵士|へいし}たちは{敵|てき}を{打|う}ち{負|ま}かしました。'},
    {'sv': 'Laget blev besegrat i matchen.', 'ja': 'そのチームは{試合|しあい}で{負|ま}けました。'}],
    frame={'subject': 'Soldaterna', 'complement': 'fienden'})
fix('s.papper.1', explanation={'sv': 'Papper görs oftast av trä. När man ritar väljer man papper efter tekniken: tunt papper när man ritar med penna och tjockt papper till färg och vatten.',
    'ja': '{紙|かみ}はたいてい{木|き}から{作|つく}られます。{絵|え}をかくときは、{技法|ぎほう}に{合|あ}わせて{紙|かみ}を{選|えら}びます。{鉛筆|えんぴつ}でかくときはうすい{紙|かみ}、{絵|え}の{具|ぐ}や{水|みず}を{使|つか}うときには{厚|あつ}い{紙|かみ}です。'})
fix('s.papper.2', defSv='I plural: dokument, till exempel betyg eller pass.', defJa='{複数形|ふくすうけい}で：{成績証明書|せいせきしょうめいしょ}やパスポートなどの{書類|しょるい}。')

reading = ('Tillsammans eller mot varandra?', [
 'Erik vill alltid vinna när han spelar, och han tycker inte alls om att förlora. Aiko tycker bättre om samarbetsspel. Där spelar man inte mot varandra. Alla spelare hjälps åt och har samma mål, till exempel att rädda en stad innan tiden är slut.',
 'På lördag har de spelkväll med Kenji och Sara. Först spelar de ett samarbetsspel. Alla pratar om vad varje medspelare ska göra. Till slut besegrar de spelet tillsammans. – Vi vann! ropar Sara.',
 'Sedan vill Erik vinna själv. De spelar ett frågespel i två lag: Erik och Sara mot Aiko och Kenji. Erik och Sara leder länge, men Kenji kan alla frågor om musik. Aiko och Kenji slår sina motspelare med två poäng.',
 'Erik blir tyst. – Var inte en dålig förlorare nu, säger Aiko och ler. – Jag vill ha revansch, säger Erik. Nu spelar vi ett partyspel! I partyspelet ska man rita ord på ett papper, och de andra ska gissa. Alla skrattar så mycket att ingen räknar poängen.',
 '– Vem är svårast att vinna över? frågar Sara efteråt. – Aiko, säger Erik. Henne slår jag nästan aldrig.',
 ], [
  ch('q1', 'detail', 'Vilken sorts spel tycker Aiko bäst om?', ['Samarbetsspel', 'Frågespel', 'Partyspel', 'Spel om pengar'],
     'Aiko tycker bättre om samarbetsspel.', 'アイコは{協力|きょうりょく}ゲームのほうが{好|す}きです。'),
  ch('q2', 'detail', 'Vilka vinner frågespelet?', ['Aiko och Kenji', 'Erik och Sara', 'Erik och Aiko', 'Ingen av dem'],
     'Aiko och Kenji slår sina motspelare med två poäng.', 'アイコとケンジが2{点差|てんさ}で{勝|か}ちます。'),
  ch('q3', 'usage', 'Varför vill Erik spela ett partyspel?', ['Han vill ha revansch.', 'Han vill sluta spela.', 'Sara ber honom.', 'Han har vunnit frågespelet.'],
     '– Jag vill ha revansch, säger Erik.', '{負|ま}けたので、リベンジしたいからです。'),
  tf('q4', 'usage', 'I ett samarbetsspel har alla spelare samma mål.', True,
     'Alla spelare hjälps åt och har samma mål, till exempel att rädda en stad innan tiden är slut.', '{全員|ぜんいん}が{協力|きょうりょく}し、{同|おな}じ{目標|もくひょう}を{持|も}っています。'),
  tf('q5', 'inference', 'Erik brukar vinna över Aiko.', False,
     'Henne slår jag nästan aldrig.', 'エリックはアイコにほとんど{勝|か}てません。'),
 ])
conv = ('Ni planerar en spelkväll och ska välja spel som passar alla.',
 ['Tycker du bäst om att samarbeta eller att spela mot varandra? Varför?', 'Vill du alltid vinna? Berätta.', 'Vad gör du om någon i sällskapet är en dålig förlorare?', 'Vilket partyspel eller frågespel skulle du välja till en fest?'])
v2(202, 'spela-tillsammans-eller-mot-varandra', 'Spela tillsammans eller mot varandra', 'いっしょに{遊|あそ}ぶか、{対戦|たいせん}するか',
   'Lär dig prata om spel där man samarbetar och spel där man spelar mot varandra, och om hur man är som vinnare och förlorare.',
   '{協力|きょうりょく}するゲームと{対戦|たいせん}するゲームについて、また{勝|か}ったときや{負|ま}けたときの{態度|たいど}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['fritid', 'spel', 'umgänge'])

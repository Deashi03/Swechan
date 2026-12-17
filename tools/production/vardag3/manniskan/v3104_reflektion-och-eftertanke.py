import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.spänd-i-axlarna.1', explanation={'sv': 'Den som är stressad eller sitter länge vid en dator blir ofta spänd i axlarna. Axlarna åker upp mot öronen, och det kan göra ont i nacken. Det hjälper ofta att röra på sig och sänka axlarna.', 'ja': 'ストレスがあるときや、{長|なが}い{間|あいだ}パソコンの{前|まえ}に{座|すわ}っているときは、よく{肩|かた}がこります。{肩|かた}が{耳|みみ}のほうに{上|あ}がり、{首|くび}が{痛|いた}くなることもあります。{体|からだ}を{動|うご}かして{肩|かた}を{下|さ}げると、よく{楽|らく}になります。'})
fix('s.muskelspänning.1', defSv='När musklerna är hårda och stela, ofta av stress eller att man sitter stilla.',
    examples=[{'sv': 'Att röra på sig kan hjälpa mot muskelspänningar.', 'ja': '{体|からだ}を{動|うご}かすと、こりに{効|き}くことがあります。'}],
    explanation={'sv': 'Hårda muskler i nacken, ryggen eller käken kan göra ont och ge huvudvärk. Stress gör att man spänner musklerna utan att märka det. Rörelse, värme och vila brukar hjälpa.', 'ja': '{首|くび}や{背中|せなか}やあごの{筋肉|きんにく}がこわばると、{痛|いた}みや{頭痛|ずつう}が{出|で}ることがあります。ストレスがあると、{気|き}づかないうちに{筋肉|きんにく}に{力|ちから}が{入|はい}ります。{体|からだ}を{動|うご}かしたり、{温|あたた}めたり、{休|やす}んだりすると、たいてい{楽|らく}になります。'})
reading = ('Fyrtio år', [
 'Per fyller fyrtio år i november. Hösten har varit tung. Han har haft sömnsvårigheter i flera veckor, och på morgonen är han spänd i axlarna. Läkaren säger att muskelspänningar ofta kommer av stress.',
 'Han har också tappat sugen på jobbet. Förr tyckte han att det var roligt, men nu vill han bara att dagen ska ta slut.',
 'På sin födelsedag går han ut i skogen ensam. Han behöver tid för eftertanke. Han sätter sig på en sten och blir eftertänksam. Länge sitter han och begrundar sitt liv: Vad är viktigt för honom? Vad vill han göra de närmaste åren?',
 'Förra veckan dog en gammal kollega, bara femtio år gammal. Det blev en tankeställare. Per inser att han arbetar för mycket och träffar sina vänner och sina barn för sällan.',
 'På kvällen berättar han om sina reflektioner för sin fru Maria. – Jag vill arbeta mindre och leva mer, säger han. Maria tar hans hand. – Det har jag väntat länge på att höra, säger hon.'],
 [ch('q1', 'detail', 'Vilket problem har Per haft i flera veckor?', ['Han har sovit dåligt', 'Han har haft feber', 'Han har haft ont i magen', 'Han har haft ont i en tand'],
     'Han har haft sömnsvårigheter i flera veckor, och på morgonen är han spänd i axlarna.', 'ペールは{何週間|なんしゅうかん}もよく{眠|ねむ}れず、{朝|あさ}は{肩|かた}がこっています。'),
  ch('q2', 'usage', 'Vad betyder det att Per har tappat sugen på jobbet?', ['Han vill inte längre och tycker inte att det är roligt', 'Han har tappat något på jobbet', 'Han har fått ett nytt jobb', 'Han jobbar mer än förut'],
     'Han har också tappat sugen på jobbet.', '「tappa sugen」は「やる{気|き}をなくす」という{意味|いみ}です。ペールはもう{仕事|しごと}が{楽|たの}しくありません。'),
  tf('q3', 'detail', 'Per firar sin födelsedag med en stor fest.', False,
     'På sin födelsedag går han ut i skogen ensam.', 'ペールは{誕生日|たんじょうび}に、{一人|ひとり}で{森|もり}へ{行|い}きます。'),
  ch('q4', 'inference', 'Varför blev kollegans död en tankeställare?', ['Den fick Per att tänka på hur han lever', 'Per fick kollegans jobb', 'Per blev sjuk', 'Per måste flytta'],
     'Per inser att han arbetar för mycket och träffar sina vänner och sina barn för sällan.', '{同僚|どうりょう}の{死|し}をきっかけに、ペールは{働|はたら}きすぎで、{友達|ともだち}や{子|こ}どもに{会|あ}うのが{少|すく}なすぎると{気|き}づきました。'),
  tf('q5', 'inference', 'Maria är glad över det som Per har bestämt.', True,
     '– Det har jag väntat länge på att höra, säger hon.', 'マリアは「ずっとそれを{聞|き}きたかった」と{言|い}っているので、{喜|よろこ}んでいます。')])
conv = ('Ni pratar om att stanna upp och tänka på livet.',
 ['När behöver du tid för eftertanke?', 'Har något gett dig en tankeställare?', 'Vad gör du när du har sömnsvårigheter eller är spänd i axlarna?',
  'Har du någon gång tappat sugen på något som du tyckte om?'])
v3(104, 'reflektion-och-eftertanke', 'Reflektion och eftertanke', '{振|ふ}り{返|かえ}りと{熟慮|じゅくりょ}',
   'Lär dig prata om att stanna upp och tänka på livet, om att förstå vad som är viktigt och om hur stress kan kännas i kroppen.',
   '{立|た}ち{止|ど}まって{人生|じんせい}について{考|かんが}えること、{何|なに}が{大切|たいせつ}かに{気|き}づくこと、そしてストレスが{体|からだ}にどう{表|あらわ}れるかについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['tankar', 'stress', 'livet'])

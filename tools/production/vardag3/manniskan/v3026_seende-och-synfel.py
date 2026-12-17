import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.blind.1', explanation={'sv': 'Blind betyder att man inte ser alls. Den som ser lite, men mycket dåligt, är inte helt blind.', 'ja': '「blind」は、まったく{目|め}が{見|み}えないことです。{少|すこ}しは{見|み}えるけれど、とても{見|み}えにくい{人|ひと}は、{完全|かんぜん}に「blind」ではありません。'})
reading = ('Farfars ögon', [
 'Eriks pappa är åttiofem år och bor på ett äldreboende. Han har demens och glömmer ofta vad som har hänt samma dag. Men han känner alltid igen Erik och Leo när de kommer på besök.',
 'Den senaste tiden har farfar börjat se sämre. Han hittar inte sina läsglasögon, och när han har dem på sig hjälper de inte. Personalen bokar en synundersökning hos en ögonläkare.',
 'Ögonläkaren tittar noga i farfars ögon. – Det är inte bara ett vanligt synfel, säger hon. Han har grå starr i båda ögonen. Det går att operera, och efteråt ser de flesta mycket bättre.',
 '– Kan man bli blind av grå starr? frågar Erik. – Om man inte gör något kan man till slut bli synskadad, säger läkaren. Men operationen är vanlig och går snabbt.',
 'Innan operationen blir farfar sjuk i magen och har diarré i några dagar, så den måste flyttas en vecka. Sedan går allt bra. Efteråt väljer Leo en ny glasögonbåge åt honom, en röd. – Nu ser jag ju allt! säger farfar och skrattar.'],
 [ch('q1', 'detail', 'Vilken sjukdom gör att farfar glömmer?', ['Demens', 'Grå starr', 'Diarré', 'Ett synfel'],
     'Han har demens och glömmer ofta vad som har hänt samma dag.', 'おじいさんは{認知症|にんちしょう}で、その{日|ひ}にあったことをよく{忘|わす}れます。'),
  tf('q2', 'detail', 'Läsglasögonen hjälper inte farfar längre.', True,
     'Han hittar inte sina läsglasögon, och när han har dem på sig hjälper de inte.', '{老眼鏡|ろうがんきょう}をかけても、もう{見|み}えるようになりません。'),
  ch('q3', 'usage', 'Vad betyder det att bli synskadad?', ['Att se mycket dåligt', 'Att bli trött i ögonen', 'Att behöva nya glasögon', 'Att få ont i magen'],
     '– Om man inte gör något kan man till slut bli synskadad, säger läkaren.', '「synskadad」は、{目|め}がとても{見|み}えにくくなった{状態|じょうたい}、つまり{視覚障害|しかくしょうがい}があることです。'),
  tf('q4', 'inference', 'Farfar opereras på den dag som de först bestämde.', False,
     'Innan operationen blir farfar sjuk i magen och har diarré i några dagar, så den måste flyttas en vecka.', 'おじいさんが{下痢|げり}になったので、{手術|しゅじゅつ}は1{週間|しゅうかん}{延|の}びました。'),
  ch('q5', 'inference', 'Hur går det för farfar efter operationen?', ['Han ser mycket bättre', 'Han är fortfarande blind', 'Han måste opereras igen', 'Han vill inte ha glasögon'],
     '– Nu ser jag ju allt! säger farfar och skrattar.', 'おじいさんは「もう{全部|ぜんぶ}{見|み}える！」と{笑|わら}っているので、よく{見|み}えるようになりました。')])
conv = ('Ni pratar om syn och om sjukdomar som är vanliga hos äldre.',
 ['Har du glasögon? Hur valde du glasögonbåge?', 'När gjorde du en synundersökning senast?', 'Hur tar man hand om äldre med demens i Japan?',
  'Hur kan man hjälpa någon som är blind eller synskadad på gatan?'])
v3(26, 'seende-och-synfel', 'Syn och sjukdomar hos äldre', '{高齢者|こうれいしゃ}の{目|め}と{病気|びょうき}',
   'Lär dig prata om synfel, glasögon och ett besök hos ögonläkaren, och om vanliga sjukdomar när en äldre släkting behöver vård.',
   '{視力|しりょく}の{問題|もんだい}や{眼鏡|めがね}、{眼科|がんか}での{診察|しんさつ}、そして{年|とし}をとった{家族|かぞく}が{医療|いりょう}を{必要|ひつよう}とするときのよくある{病気|びょうき}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['kropp', 'syn', 'äldre'])

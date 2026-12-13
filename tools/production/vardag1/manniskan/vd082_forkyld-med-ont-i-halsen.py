import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.torrhosta.1', examples=[
    {'sv': 'Torrhostan gör att jag inte kan sova på natten.', 'ja': '{空咳|からぜき}で{夜|よる}{眠|ねむ}れません。'},
    {'sv': 'Efter förkylningen hade han torrhosta i tre veckor.', 'ja': '{風邪|かぜ}のあと、{彼|かれ}は3{週間|しゅうかん}{空咳|からぜき}が{続|つづ}きました。'}])
fix('s.hostmedicin.1', examples=[{'sv': 'Hon tar hostmedicin innan hon går och lägger sig.', 'ja': '{彼女|かのじょ}は{寝|ね}る{前|まえ}に{咳止|せきど}めを{飲|の}みます。'}])
fix('s.hes.1', explanation={'sv': 'Den som är hes har en röst som låter trasig och svag, och ibland kommer det nästan inget ljud alls. Man kan bli hes av en förkylning eller av att ha ropat mycket på en match.',
    'ja': '「hes」は、{声|こえ}がかすれて{弱|よわ}く{聞|き}こえ、ときにはほとんど{声|こえ}が{出|で}ないことです。{風邪|かぜ}をひいたときや、{試合|しあい}でたくさん{叫|さけ}んだあとによくなります。'})
reading = ('En förkyld vecka', [
 'Mia är förkyld. Det började med halsont, och nu har hon också hosta. På morgonen är hon så hes att hon nästan inte kan prata.',
 'I skolan får hon en hostattack mitt i matten. Det är torrhosta som kliar i halsen. Läraren ger henne ett glas vatten.',
 'Hemma är lillebror Leo också förkyld. Hans näsa rinner hela tiden. – Snyt dig, säger Mia och ger honom en näsduk.',
 'Aiko berättar att många i Japan tycker att det är oartigt att snyta sig när andra ser på. I Sverige är det vanligare.',
 'Erik köper hostmedicin till barnen. – Drick mycket varmt, så blir slemmet lösare, säger Aiko. På kvällen ska Erik läsa en saga. Han harklar sig och börjar läsa, men snart sover båda barnen.'],
 [ch('q1', 'detail', 'Hur började Mias förkylning?', ['Med halsont', 'Med ont i magen', 'Med ont i huvudet', 'Med en hostattack'],
     'Det började med halsont, och nu har hon också hosta.', 'のどの{痛|いた}みから{始|はじ}まって、{今|いま}は{咳|せき}も{出|で}ています。'),
  ch('q2', 'detail', 'Vilken sorts hosta har Mia?', ['Torrhosta', 'Hosta med mycket slem', 'Ingen hosta', 'Bara hosta på natten'],
     'Det är torrhosta som kliar i halsen.', 'のどがむずむずする{空咳|からぜき}です。'),
  ch('q3', 'usage', 'Vad gör man med en näsduk?', ['Man snyter sig i den', 'Man dricker ur den', 'Man tar medicin med den', 'Man läser i den'],
     '– Snyt dig, säger Mia och ger honom en näsduk.', 'ティッシュやハンカチは{鼻|はな}をかむときに{使|つか}います。'),
  tf('q4', 'detail', 'Erik köper hostmedicin till barnen.', True,
     'Erik köper hostmedicin till barnen.', 'エリックは{子|こ}どもたちのために{咳止|せきど}めを{買|か}います。'),
  tf('q5', 'inference', 'Man ser olika på att snyta sig i Japan och i Sverige.', True,
     'Aiko berättar att många i Japan tycker att det är oartigt att snyta sig när andra ser på.', '{日本|にほん}では{人前|ひとまえ}で{鼻|はな}をかむのは{失礼|しつれい}だと{思|おも}う{人|ひと}が{多|おお}いですが、スウェーデンではもっと{普通|ふつう}です。')])
conv = ('Ni pratar om förkylning och om vad man gör åt den.',
 ['Hur ofta är du förkyld?', 'Vad gör du när du har halsont?', 'Är det oartigt att snyta sig när andra ser på i Japan?', 'Vad tar du för medicin när du har hosta?'])
vd(82, 'forkyld-med-ont-i-halsen', 'Förkyld med ont i halsen', '{風邪|かぜ}でのどが{痛|いた}い',
   'Lär dig berätta hur en förkylning känns i halsen och näsan, och vad man gör för att må bättre.',
   '{風邪|かぜ}をひいたときののどや{鼻|はな}の{様子|ようす}と、よくなるために{何|なに}をするかを{話|はな}せるようになります。',
   'A2', reading, conv, tags=['hälsa', 'förkylning'])

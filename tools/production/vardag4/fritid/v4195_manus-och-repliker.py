import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Kenjis första repliker', [
 'Kenji har fått en liten roll i en pjäs som en liten teater i Göteborg ska spela. Pjäsen är skriven av en ung svensk dramatiker och handlar om en familj som flyttar till landet. Den har tre akter, och varje akt har fyra eller fem scener.',
 'Kenji får manuset i ett tjockt kuvert. Han spelar en granne som bara är med i andra akten. Han har tolv repliker och ingen monolog. Det mesta är dialog med huvudpersonen. Mellan replikerna står scenanvisningar, till exempel: (Grannen öppnar dörren och tittar in.)',
 'Kenji måste lära sig alla repliker utantill. Han måste också kunna sina stickrepliker, alltså de ord som den andra skådespelaren säger precis innan Kenji ska tala. Hans fru Naoko hjälper honom på kvällarna. Hon läser de andra rollerna.',
 'Första kvällen händer något pinsamt: Kenji kommer av sig mitt i en mening. Det blir helt tyst. Då viskar sufflören repliken från sin plats vid scenen, och Kenji kan fortsätta.',
 'Han gör sin första entré genom en dörr i scenografin och sin sorti genom köket. Efteråt berättar regissören att hon vill dramatisera en känd svensk roman nästa år. – Då får du en större roll, säger hon.',
 ],
 [
  ch('q1', 'detail', 'Hur många akter har pjäsen?', ['Tre', 'Fyra', 'Fem', 'Tolv'],
     'Den har tre akter, och varje akt har fyra eller fem scener.', '{三幕|さんまく}あります。'),
  ch('q2', 'usage', 'Vad är en stickreplik enligt texten?', ['Orden som den andra skådespelaren säger precis innan Kenji ska tala', 'En replik som Kenji har skrivit själv', 'En lång replik där Kenji talar ensam', 'En text om vad som händer på scenen'],
     'Han måste också kunna sina stickrepliker, alltså de ord som den andra skådespelaren säger precis innan Kenji ska tala.', 'ケンジが{話|はな}す{直前|ちょくぜん}に{相手|あいて}が{言|い}う{言葉|ことば}です。'),
  ch('q3', 'detail', 'Vad gör sufflören när Kenji kommer av sig?', ['Viskar repliken', 'Stänger ridån', 'Ropar på regissören', 'Läser de andra rollerna'],
     'Då viskar sufflören repliken från sin plats vid scenen, och Kenji kan fortsätta.', 'プロンプターが{台詞|せりふ}をささやきます。'),
  tf('q4', 'detail', 'Kenji har en lång monolog i pjäsen.', False,
     'Han har tolv repliker och ingen monolog.', 'モノローグはありません。'),
  tf('q5', 'inference', 'Regissören vill göra en pjäs av en bok nästa år.', True,
     'Efteråt berättar regissören att hon vill dramatisera en känd svensk roman nästa år.', '{来年|らいねん}、{有名|ゆうめい}な{小説|しょうせつ}を{劇|げき}にしたいと{言|い}っています。'),
 ])
conv = ('Ni pratar om manus, repliker och om att lära sig en text utantill.',
 ['Hur gör du när du ska lära dig något utantill?', 'Har du någon gång kommit av dig när du talat inför andra?', 'Vilken bok skulle du vilja se dramatiserad på teater?', 'Läser du hellre en pjäs eller ser du den på scen?'])
fs = None
v4(195, 'manus-och-repliker', 'Manus och repliker', '{台本|だいほん}と{台詞|せりふ}',
   'Hur en pjäs är uppbyggd och hur skådespelare arbetar med texten: vem som skriver pjäsen, hur den delas in, vad som står i manuset förutom replikerna, hur man lär sig sin text och får hjälp när man kommer av sig, och hur man kommer in på och går ut från scenen.',
   '{劇|げき}の{構成|こうせい}と、{俳優|はいゆう}が{台本|だいほん}をどう{扱|あつか}うかを{学|まな}びます：{誰|だれ}が{劇|げき}を{書|か}くのか、どう{区切|くぎ}られているのか、{台本|だいほん}には{台詞|せりふ}のほかに{何|なに}が{書|か}かれているのか、{台詞|せりふ}の{覚|おぼ}え{方|かた}と{詰|つ}まったときの{助|たす}け、そして{舞台|ぶたい}への{登場|とうじょう}と{退場|たいじょう}です。',
   'B1', reading, conv, tags=['teater', 'kultur', 'fritid'], factSources=fs)

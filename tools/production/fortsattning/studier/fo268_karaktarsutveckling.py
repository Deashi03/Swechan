import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.gestalta.1', defSv='Skildra en person, en känsla eller en idé så att den blir levande och konkret för den som läser eller tittar.',
 defJa='{人物|じんぶつ}や{感情|かんじょう}、{考|かんが}えを、{読|よ}む{人|ひと}や{見|み}る{人|ひと}にとって{生|い}き{生|い}きと{具体的|ぐたいてき}になるように{描|えが}く。')
fix('s.platt.2', explanation={'sv': 'En platt karaktär har bara en egenskap: hon är bara snäll eller han är bara elak. Läsaren kan inte bli överraskad av personen. Motsatsen är en komplex karaktär, som har flera sidor och kan förändras.',
 'ja': '「platt」な{人物|じんぶつ}には{性質|せいしつ}が{一|ひと}つしかありません。{親切|しんせつ}なだけ、あるいは{意地悪|いじわる}なだけです。{読者|どくしゃ}がその{人物|じんぶつ}に{驚|おどろ}かされることはありません。{反対|はんたい}は、いくつもの{面|めん}があって{変|か}わることもできる「komplex（{複雑|ふくざつ}な）」{人物|じんぶつ}です。'})
reading = ('Personerna i en berättelse', [
 'När man analyserar en roman tittar man noga på personerna. Vem är huvudperson, och vilka är bifigurer? En bifigur är inte huvudperson men påverkar ändå handlingen, till exempel en vän, en granne eller en fiende. Bifigurerna visar ofta nya sidor hos huvudpersonen.',
 'Varje person har karaktärsdrag, alltså egenskaper som är typiska för just den personen. Någon är envis, en annan nyfiken eller feg. En skicklig författare skriver sällan rakt ut vilka karaktärsdrag en person har. I stället gestaltar hon dem genom vad personen gör och säger. Ordvalet är också viktigt: ett enda träffande ord kan säga mer än en lång beskrivning.',
 'Karaktärsutveckling betyder hur en person förändras från början till slut. Ett känt exempel är Bröderna Lejonhjärta av Astrid Lindgren. I början är Skorpan sjuk och rädd för allt, och hans storebror Jonatan är bokens hjälte: modig, snäll och sympatisk. Men steg för steg växer Skorpan, och till slut gör han saker trots att han är rädd.',
 'Alla personer förändras inte. Skurken Tengil är bara elak från början till slut. En sådan person kallas platt, eftersom han bara har en sida. Platta personer kan behövas i en berättelse, men läsaren blir sällan överraskad av dem.',
 'I många moderna böcker och filmer är huvudpersonen en antihjälte. Hon kan ljuga, vara lat eller göra fel, och hon är kanske inte sympatisk. Ändå vill läsaren veta hur det går för henne.'],
 [ch('q1', 'detail', 'Vad är en bifigur, enligt texten?', ['En person som inte är huvudperson men påverkar handlingen', 'Den som har skrivit boken', 'En person som bara finns i filmer', 'Den som läser boken'],
     'En bifigur är inte huvudperson men påverkar ändå handlingen, till exempel en vän, en granne eller en fiende.', '{脇役|わきやく}は{主人公|しゅじんこう}ではありませんが、{物語|ものがたり}の{筋|すじ}に{影響|えいきょう}を{与|あた}えます。'),
  ch('q2', 'usage', 'Hur gestaltar en skicklig författare en persons karaktärsdrag?', ['Genom vad personen gör och säger', 'Genom att skriva dem rakt ut', 'Genom att rita bilder', 'Genom att ge personen ett långt namn'],
     'I stället gestaltar hon dem genom vad personen gör och säger.', '{上手|じょうず}な{作者|さくしゃ}は、{人物|じんぶつ}の{行動|こうどう}や{言葉|ことば}を{通|とお}して{性格|せいかく}を{描|えが}きます。'),
  tf('q3', 'detail', 'I början av Bröderna Lejonhjärta är Skorpan modig.', False,
     'I början är Skorpan sjuk och rädd för allt, och hans storebror Jonatan är bokens hjälte: modig, snäll och sympatisk.', '{初|はじ}めのスコルパンは{病気|びょうき}で、{何|なに}でも{怖|こわ}がります。{勇敢|ゆうかん}なのは{兄|あに}のヨナタンです。'),
  ch('q4', 'detail', 'Varför kallas Tengil platt?', ['Han har bara en sida', 'Han är huvudperson', 'Han förändras mycket', 'Han är sympatisk'],
     'En sådan person kallas platt, eftersom han bara har en sida.', 'テンギルには{一|ひと}つの{面|めん}しかないので、{深|ふか}みのない{人物|じんぶつ}と{言|い}われます。'),
  tf('q5', 'inference', 'En person som ljuger och gör fel kan ändå vara huvudperson i en bok.', True,
     'I många moderna böcker och filmer är huvudpersonen en antihjälte.', '{多|おお}くの{現代|げんだい}の{本|ほん}や{映画|えいが}では、{主人公|しゅじんこう}がアンチヒーローです。')])
conv = ('Ni pratar om personer i böcker, filmer och serier som ni tycker om.',
 ['Vilken hjälte i en bok eller film minns du bäst? Varför?', 'Känner du till en antihjälte som du ändå tycker om?',
  'Vilken bifigur har varit viktig i en berättelse du har läst?', 'Har du läst en bok där en person förändras mycket? Berätta.'])
fo(268, 'karaktarsutveckling', 'Karaktärsutveckling', '{登場人物|とうじょうじんぶつ}の{成長|せいちょう}',
   'Lär dig beskriva personerna i en berättelse, hur de förändras och hur författaren visar vilka de är.',
   '{物語|ものがたり}の{登場人物|とうじょうじんぶつ}について、どのように{変|か}わっていくか、{作者|さくしゃ}がどのように{人物|じんぶつ}を{描|えが}いているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['studier', 'litteratur', 'personer'])

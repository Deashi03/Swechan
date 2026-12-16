import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Ett mejl om sommaren', [
 'Kenji har haft semester i tre veckor. Nu skriver han ett mejl till sin syster Yuki i Osaka och berättar om sommaren i Sverige.',
 '”Den första veckan var jag hos Karin på västkusten. Vi badade varje dag. Hennes barn byggde ett stort sandslott, och vi låg på en uppblåsbar madrass i vattnet. En dag var det många brännmaneter vid stranden, så vi badade inte då. Det gör ont om man rör vid dem!',
 'Sedan gick jag i skogen nästan varje morgon. Jag ville rensa tankarna efter ett långt år på jobbet. Karin kallar det skogsbad. Hon blev förvånad när jag sa att ordet kommer från japanska! En morgon såg jag djurspår i leran vid en liten sjö. Karin tror att det var en älg.',
 'Den sista veckan vandrade vi i fjällen. På vissa ställen finns det ingen stig, så vi valde ett riktmärke, till exempel en stor sten, och gick mot det. En gång fick vi vada genom kallt vatten för att komma över till andra sidan.',
 'Fjällvädret ändrades snabbt. På morgonen var det sol, men på eftermiddagen kom dimma och regn. Vi såg en helikopter från fjällräddningen som letade efter två personer som hade gått vilse. Som tur var hittade de dem. Nästa sommar måste du komma hit!”'],
 [ch('q1', 'detail', 'Varför badade de inte en av dagarna?', ['Det var många brännmaneter vid stranden.', 'Vattnet var för kallt.', 'Det regnade hela dagen.', 'Madrassen var trasig.'],
     'En dag var det många brännmaneter vid stranden, så vi badade inte då.', 'ある{日|ひ}、{浜辺|はまべ}に{刺|さ}すクラゲがたくさんいたので、{泳|およ}ぎませんでした。'),
  ch('q2', 'usage', 'Varför går Kenji i skogen på morgonen?', ['För att få bort tankarna på jobbet och bli lugn', 'För att leta efter svamp', 'För att träna inför ett lopp', 'För att hitta en älg'],
     'Jag ville rensa tankarna efter ett långt år på jobbet.', '「rensa tankarna」は、{仕事|しごと}などのことを{考|かんが}えるのをやめて、{落|お}ち{着|つ}いた{気持|きも}ちになることです。'),
  tf('q3', 'detail', 'Ordet skogsbad kommer från japanska.', True,
     'Hon blev förvånad när jag sa att ordet kommer från japanska!', '「skogsbad」は{日本語|にほんご}の「{森林浴|しんりんよく}」を{訳|やく}した{言葉|ことば}です。'),
  ch('q4', 'usage', 'Hur använder de ett riktmärke i fjällen?', ['De väljer något som syns, till exempel en stor sten, och går mot det.', 'De följer en stig.', 'De ringer fjällräddningen.', 'De följer djurspår.'],
     'På vissa ställen finns det ingen stig, så vi valde ett riktmärke, till exempel en stor sten, och gick mot det.', '{大|おお}きな{石|いし}など、{遠|とお}くから{見|み}えるものを{選|えら}んで、それに{向|む}かって{歩|ある}きます。'),
  tf('q5', 'inference', 'Vädret i fjällen var likadant hela dagen.', False,
     'Fjällvädret ändrades snabbt.', '{朝|あさ}は{晴|は}れていましたが、{午後|ごご}は{霧|きり}と{雨|あめ}になりました。{山|やま}の{天気|てんき}はすぐに{変|か}わります。')])
conv = ('Ni berättar för varandra om en sommar eller en semester i naturen.',
 ['Är du helst vid havet, i skogen eller på fjället? Varför?', 'Vad gör du för att rensa tankarna?',
  'Har du varit med om att vädret plötsligt blev dåligt ute i naturen?', 'Vad är viktigt att tänka på när man vandrar i fjällen?'])
v3(233, 'skog-strand-och-fjall', 'Skog, strand och fjäll', '{森|もり}、{浜辺|はまべ}、{山|やま}',
   'Lär dig berätta om en sommar i den svenska naturen: dagar på stranden, lugna promenader i skogen och vandring i fjällen, där man måste tänka på vädret och hitta rätt utan stig.',
   'スウェーデンの{自然|しぜん}の{中|なか}で{過|す}ごす{夏|なつ}について{話|はな}せるようになります。{浜辺|はまべ}での{一日|いちにち}、{森|もり}の{静|しず}かな{散歩|さんぽ}、そして{天気|てんき}に{気|き}をつけ、{道|みち}のないところで{方向|ほうこう}を{見|み}つける{山歩|やまある}きです。',
   'B1', reading, conv, tags=['friluftsliv', 'natur', 'sommar'])

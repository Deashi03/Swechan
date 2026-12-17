import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('En runda runt flygplanet', [
 'Innan ett flygplan lyfter går en pilot eller en tekniker en runda runt hela planet. Det kallas ofta en yttre kontroll, och den följer samma ordning varje gång. Här följer vi en sådan runda runt ett vanligt passagerarplan.',
 'Rundan börjar vid nosen. Där bakom ligger cockpiten, där piloterna sitter. Under nosen sitter ett av landningsställen, och teknikern tittar på hjulen och kontrollerar att inget läcker. Längre bak finns huvudhjulen, som bär det mesta av planets vikt vid landningen.',
 'Sedan går man längs vingen ut till spetsen. På ett mellanstort plan är vingspannet ofta mellan 30 och 40 meter. Många vet inte att vingarna också fungerar som bränsletankar. Därför kontrollerar man att det inte droppar bränsle från undersidan.',
 'Längst bak står stjärtfenan rakt upp. På den sitter sidrodret, som får nosen att svänga åt sidan. På de små vingarna nedanför sitter höjdrodret, som får nosen att gå upp eller ner. Båda måste kunna röra sig fritt.',
 'Till sist tittar man på luckorna till lastrummet. Där ligger resenärernas väskor, men ofta också post och varor. Ett fraktplan har inga säten alls, utan hela planet är ett enda stort utrymme för last. När rundan är klar och allt ser bra ut, kan resenärerna börja gå ombord.'],
 [ch('q1', 'detail', 'Var börjar rundan runt planet?', ['Vid nosen', 'Vid stjärtfenan', 'Vid lastrummet', 'Vid vingspetsen'],
     'Rundan börjar vid nosen.', '{点検|てんけん}は{機首|きしゅ}から{始|はじ}まります。'),
  tf('q2', 'detail', 'På ett passagerarplan ligger en del av bränslet i vingarna.', True,
     'Många vet inte att vingarna också fungerar som bränsletankar.', '{翼|つばさ}が{燃料|ねんりょう}タンクの{役目|やくめ}もしていることは、あまり{知|し}られていません。'),
  ch('q3', 'usage', 'Vilken del får nosen att svänga åt sidan?', ['Sidrodret', 'Höjdrodret', 'Landningsstället', 'Lastrummet'],
     'På den sitter sidrodret, som får nosen att svänga åt sidan.', 'そこには{方向舵|ほうこうだ}がついていて、{機首|きしゅ}を{横|よこ}に{向|む}けます。'),
  ch('q4', 'inference', 'Vad är skillnaden mellan ett fraktplan och ett passagerarplan?', ['Fraktplanet har inga säten utan bara plats för last', 'Fraktplanet har ingen cockpit', 'Fraktplanet saknar landningsställ', 'Fraktplanet har större vingspann'],
     'Ett fraktplan har inga säten alls, utan hela planet är ett enda stort utrymme för last.', '{貨物機|かもつき}には{座席|ざせき}がまったくなく、{機体|きたい}{全体|ぜんたい}が{荷物|にもつ}のための{一|ひと}つの{大|おお}きな{空間|くうかん}になっています。'),
  tf('q5', 'inference', 'Resenärerna kan gå ombord innan rundan runt planet är klar.', False,
     'När rundan är klar och allt ser bra ut, kan resenärerna börja gå ombord.', '{点検|てんけん}が{終|お}わって{問題|もんだい}がなければ、{乗客|じょうきゃく}の{搭乗|とうじょう}が{始|はじ}まります。')])
conv = ('Ni sitter vid gaten på en flygplats och tittar ut på planen.',
 ['Har du någon gång fått titta in i en cockpit?', 'Vilken del av ett flygplan tycker du ser mest intressant ut?',
  'Brukar du ha väskan i lastrummet eller bara handbagage?', 'Skulle du vilja arbeta som tekniker på en flygplats? Varför eller varför inte?'])
fd(300, 'en-runda-runt-flygplanet', 'En runda runt flygplanet', '{飛行機|ひこうき}のまわりを{点検|てんけん}する',
   'Följ en tekniker runt ett flygplan före start och lär dig vad de olika delarna heter och gör.',
   '{出発前|しゅっぱつまえ}に{飛行機|ひこうき}のまわりを{点検|てんけん}する{整備士|せいびし}について{行|い}き、それぞれの{部分|ぶぶん}の{名前|なまえ}と{働|はたら}きを{学|まな}びます。',
   'B2', reading, conv, tags=['teknik', 'transport'])

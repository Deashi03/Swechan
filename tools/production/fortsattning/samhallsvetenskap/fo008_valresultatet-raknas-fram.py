import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.preliminär.1', explanation={
    'sv': 'Något som är preliminärt är inte färdigt ännu. Man använder ordet om siffror, planer och tider som kan ändras, till exempel ett preliminärt resultat på valnatten eller en preliminär tid för ett möte. Motsatsen är slutlig.',
    'ja': '「preliminär」は、まだ{確定|かくてい}していないものを{表|あらわ}します。{選挙|せんきょ}の{夜|よる}の{暫定結果|ざんていけっか}や、{会議|かいぎ}の{仮|かり}の{時間|じかん}など、{変|か}わる{可能性|かのうせい}がある{数字|すうじ}や{計画|けいかく}、{時間|じかん}に{使|つか}います。{反対|はんたい}の{言葉|ことば}は「slutlig」です。'})
reading = ('Från valnatt till slutligt resultat', [
 'När vallokalerna stänger klockan åtta på valdagen visar tv direkt en vallokalundersökning. Där har man frågat människor som har röstat hur de röstade. Undersökningen ger en tidig bild av valet, men den är inte det riktiga resultatet.',
 'Sedan börjar man räkna rösterna i varje vallokal. Under natten kommer det preliminära resultatet. Det gäller just nu men kan ändras senare, eftersom alla röster inte är räknade. Valnämnden har ansvar för valet i kommunen. Valnämnden räknar de röster som kommer in sent, på onsdagen efter valet.',
 'Inte alla röster ger platser åt ett parti. En blankröst är en röst utan namn på något parti. Den räknas och syns i statistiken, men den påverkar inte hur platserna fördelas. En röst kan också vara ogiltig, till exempel om det ligger valsedlar för två olika partier i kuvertet. En ogiltig röst går inte till något parti.',
 'Några dagar efter valet gör en myndighet i varje län den slutliga sammanräkningen. Då räknar man ihop alla röster i länet och kontrollerar dem en gång till. Det slutliga resultatet ändras inte mer. Om valet är mycket jämnt, så att det bara skiljer några få röster, kan det bli en omräkning.',
 'Efter valet talar man också om valdeltagandet, alltså hur många av dem som får rösta som verkligen har röstat. I Sverige brukar valdeltagandet vara högt, ofta över 80 procent. I många andra länder är det lägre.'],
 [ch('q1', 'detail', 'Vad visar tv direkt när vallokalerna stänger?', ['En vallokalundersökning', 'Det slutliga resultatet', 'Valdeltagandet i varje län', 'En omräkning av rösterna'],
     'När vallokalerna stänger klockan åtta på valdagen visar tv direkt en vallokalundersökning.', '{投票所|とうひょうじょ}が{閉|し}まると、テレビはすぐに{出口調査|でぐちちょうさ}の{結果|けっか}を{伝|つた}えます。'),
  tf('q2', 'detail', 'Valnämnden räknar de röster som kommer in sent.', True,
     'Valnämnden räknar de röster som kommer in sent, på onsdagen efter valet.', '{遅|おく}れて{届|とど}いた{票|ひょう}は、{選挙|せんきょ}の{後|あと}の{水曜日|すいようび}に{選挙管理委員会|せんきょかんりいいんかい}が{数|かぞ}えます。'),
  ch('q3', 'usage', 'Vilket ord passar? Resultatet på valnatten är …, eftersom alla röster inte är räknade.', ['preliminärt', 'slutligt', 'ogiltigt', 'jämnt'],
     'Det gäller just nu men kan ändras senare, eftersom alla röster inte är räknade.', 'すべての{票|ひょう}がまだ{数|かぞ}えられていないので、{開票|かいひょう}の{夜|よる}の{結果|けっか}は{暫定的|ざんていてき}（preliminärt）です。'),
  tf('q4', 'inference', 'En blankröst kan hjälpa ett parti att få fler platser.', False,
     'Den räknas och syns i statistiken, men den påverkar inte hur platserna fördelas.', '{白票|はくひょう}は{数|かぞ}えられますが、{議席|ぎせき}の{配分|はいぶん}には{影響|えいきょう}しないので、どの{党|とう}の{助|たす}けにもなりません。'),
  ch('q5', 'inference', 'När kan det bli en omräkning?', ['När det skiljer mycket lite mellan partierna', 'När valdeltagandet är högt', 'När tv visar en undersökning', 'När vallokalerna stänger'],
     'Om valet är mycket jämnt, så att det bara skiljer några få röster, kan det bli en omräkning.', '{差|さ}がほんの{数票|すうひょう}しかない{接戦|せっせん}のときに、{再集計|さいしゅうけい}が{行|おこな}われることがあります。')])
conv = ('Ni följer ett val och pratar om hur resultatet blir klart.',
 ['Hur får man veta resultatet av ett val i Japan, och hur snabbt?', 'Tycker du att tv ska visa vallokalundersökningar? Varför eller varför inte?',
  'Varför tror du att valdeltagandet är högt i vissa länder och lågt i andra?', 'Vad skulle du göra för att fler unga ska rösta?'])
fo(8, 'valresultatet-raknas-fram', 'Valresultatet räknas fram', '{選挙結果|せんきょけっか}が{出|で}るまで',
   'Lär dig följa ett valresultat från de första siffrorna till det slutliga resultatet och förstå vilka röster som räknas.',
   '{最初|さいしょ}の{数字|すうじ}から{最終結果|さいしゅうけっか}まで{選挙結果|せんきょけっか}の{流|なが}れを{追|お}い、どの{票|ひょう}が{数|かぞ}えられるかを{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'val'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Middag hos Eva och Johan', [
 'Aiko är bjuden på middag hos sin kollega Eva och hennes man Johan. Eva höll sig på sin kant det första året på jobbet, men nu är de goda vänner. Aiko har köpt blommor som värdinnepresent. När hon ringer på öppnar Eva och säger: – Hej, välkommen in!',
 'I hallen ser hon att alla tar av sig skorna, precis som i Japan. Aiko har tagit med sig inneskor, för det gör många svenskar när de går på fest. Hon hänger av sig jackan, och Johan säger: – Känn dig som hemma!',
 'Eva och Johan är mycket gästfria. Johan är en glad värd som står vid grillen, och Eva är en fin värdinna. De bjuder på lax, potatis och sallad. – Ta för er! säger Eva. Allt är så gott, och Aiko vågar ta för sig.',
 'Till kaffet kommer Johans mamma med ett fat fullt av kakor. – Det är nästan sju sorters kakor, skrattar hon. Hon berättar att en bra värdinna förr skulle baka exakt sju sorter. Aiko tycker att svensk gästfrihet och japanskt värdskap är ganska lika.',
 'Efter maten säger Aiko tack för maten. Sedan blir klockan elva. Aiko vill inte dröja sig kvar för länge, så hon säger: – Nu måste jag nog bryta upp. Tack för en underbar kväll!'],
 [ch('q1', 'detail', 'Vad har Aiko med sig som värdinnepresent?', ['Blommor', 'Choklad', 'En flaska vin', 'Kakor'],
     'Aiko har köpt blommor som värdinnepresent.', 'アイコは{手土産|てみやげ}に{花|はな}を{買|か}いました。'),
  ch('q2', 'inference', 'Varför har Aiko tagit med sig inneskor?', ['Alla tar av sig skorna, och många svenskar tar med inneskor på fest.', 'Hennes skor är smutsiga.', 'Eva bad henne om det.', 'Det är kallt ute.'],
     'Aiko har tagit med sig inneskor, för det gör många svenskar när de går på fest.', 'みんな{玄関|げんかん}で{靴|くつ}を{脱|ぬ}ぎ、パーティーに{室内履|しつないば}きを{持|も}っていくスウェーデン{人|じん}が{多|おお}いからです。'),
  ch('q3', 'usage', 'Vad menar Johan med ”Känn dig som hemma!”?', ['Att Aiko ska känna sig fri och inte vara blyg', 'Att Aiko ska gå hem', 'Att Aiko ska laga maten', 'Att Aiko ska ta av sig skorna'],
     'Hon hänger av sig jackan, och Johan säger: – Känn dig som hemma!', '{遠慮|えんりょ}せずにくつろいでほしい、という{意味|いみ}です。'),
  tf('q4', 'detail', 'Förr skulle en bra värdinna baka sju sorters kakor.', True,
     'Hon berättar att en bra värdinna förr skulle baka exakt sju sorter.', '{昔|むかし}は、よいホステスはちょうど7{種類|しゅるい}のお{菓子|かし}を{焼|や}くものとされていました。'),
  ch('q5', 'inference', 'Varför säger Aiko att hon måste bryta upp?', ['Det är sent och hon vill inte stanna för länge.', 'Hon tycker inte om maten.', 'Hon är arg på Johan.', 'Hon måste jobba på natten.'],
     'Aiko vill inte dröja sig kvar för länge, så hon säger: – Nu måste jag nog bryta upp.', '{遅|おそ}くなったので、{長居|ながい}したくないからです。')])
conv = ('Du är bjuden hem till en svensk familj, eller så har du själv gäster.',
 ['Vad brukar du ta med när du blir bjuden hem till någon?', 'Tar man av sig skorna hemma hos människor i ditt land?',
  'Vad betyder gott värdskap för dig?', 'Hur vet man att det är dags att bryta upp?'])
v3(265, 'gastfrihet-och-vardskap', 'Gästfrihet och värdskap', 'おもてなしとホスト{役|やく}',
   'Lär dig vad som gäller när du är gäst eller värd i ett svenskt hem: från skorna i hallen och värdinnepresenten till hur du tackar och går hem i rätt tid.',
   'スウェーデンの{家庭|かてい}でお{客|きゃく}になるときや、お{客|きゃく}を{迎|むか}えるときの{習慣|しゅうかん}を{学|まな}びます。{玄関|げんかん}で{靴|くつ}を{脱|ぬ}ぐことや{手土産|てみやげ}から、お{礼|れい}の{言|い}い{方|かた}やちょうどよい{時間|じかん}に{帰|かえ}ることまでわかるようになります。',
   'B1', reading, conv, tags=['vardag', 'artighet', 'gäster'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.fint.1', examples=[
    {'sv': 'Med en snabb fint kom hon förbi den andra spelaren.', 'ja': 'すばやいフェイントで、{彼女|かのじょ}は{相手|あいて}の{選手|せんしゅ}をかわしました。'},
    {'sv': 'Målvakten gick på finten och kastade sig åt fel håll.', 'ja': 'ゴールキーパーはフェイントに{引|ひ}っかかって、{逆|ぎゃく}の{方|ほう}に{飛|と}びました。'}])
fix('s.utvisning.2', explanation={'sv': 'I handboll betyder utvisning att spelaren måste gå av planen i två minuter. Under tiden spelar laget med en spelare mindre. Man säger att någon ”får utvisning” och att domaren ”visar ut” en spelare. Ordet används på samma sätt i innebandy. Utvisning ur landet, när en person måste lämna Sverige, är en annan betydelse.',
    'ja': 'ハンドボールで「utvisning」とは、{選手|せんしゅ}が2{分間|ふんかん}コートを{出|で}なければならないことです。その{間|あいだ}、チームは{一人|ひとり}{少|すく}ない{人数|にんずう}でプレーします。「få utvisning（{退場|たいじょう}になる）」「visa ut（{退場|たいじょう}させる）」と{言|い}います。フロアボールでも{同|おな}じように{使|つか}います。{国外|こくがい}への{退去|たいきょ}は{別|べつ}の{意味|いみ}です。'})

reading = ('Handboll med Karin', [
 'Yuki har bott i Göteborg i ett år. Hennes kollega Karin spelar handboll i en klubb, och en söndag går Yuki till idrottshallen för att se henne spela. Läktaren är full av människor, och många har med sig barn.',
 'Handboll går fort. Spelarna springer, passar och fångar bollen hela tiden. Karin förklarar en regel i pausen: man får bara ta tre steg med bollen och hålla den i tre sekunder. Sedan måste man studsa den, passa eller skjuta. Karin visar också linjen runt målgården. Där får bara målvakten vara.',
 'Karin gör två mål. Det första är ett hoppskott högt över försvaret. Det andra kommer efter en fint, när målvakten tror att hon ska passa. Men det andra lagets målvakt är också bra och gör flera räddningar. En gång tar Karin fyra steg med bollen, och domaren ger det andra laget frikast.',
 'I andra halvlek får en spelare i Karins lag två minuters utvisning. Laget spelar med en spelare mindre, men de klarar sig. Strax efter tar de bollen och springer snabbt mot det andra målet. Karin får en lång passning och kastar in bollen i mål.',
 'Efter matchen säger Yuki att det påminner om handboll i skolan i Japan, fast här kommer fler och tittar. – Kom och träna med oss, säger Karin. Vi har en grupp för vuxna som vill börja.',
 ], [
  ch('q1', 'detail', 'Var spelar Karin sin match?', ['I en idrottshall', 'På en fotbollsplan', 'I en park', 'Utomhus vid havet'],
     'Hennes kollega Karin spelar handboll i en klubb, och en söndag går Yuki till idrottshallen för att se henne spela.', 'カリンの{試合|しあい}は{体育館|たいいくかん}で{行|おこな}われます。'),
  ch('q2', 'detail', 'Hur många steg får man ta med bollen?', ['Tre', 'Två', 'Fem', 'Hur många man vill'],
     'Karin förklarar en regel i pausen: man får bara ta tre steg med bollen och hålla den i tre sekunder.', 'ボールを{持|も}って{歩|ある}けるのは3{歩|ほ}までです。'),
  ch('q3', 'usage', 'Vad händer när målvakten går på Karins fint?', ['Karin gör mål', 'Karin får utvisning', 'Målvakten fångar bollen', 'Domaren ger frikast'],
     'Det andra kommer efter en fint, när målvakten tror att hon ska passa.', 'キーパーがフェイントに{引|ひ}っかかり、カリンはゴールを{決|き}めます。'),
  tf('q4', 'inference', 'Laget spelar med en spelare mindre i två minuter.', True,
     'Laget spelar med en spelare mindre, men de klarar sig.', '{退場|たいじょう}の2{分間|ふんかん}、チームは{一人|ひとり}{少|すく}ない{人数|にんずう}でプレーします。'),
  tf('q5', 'detail', 'Karins klubb har bara lag för barn.', False,
     'Vi har en grupp för vuxna som vill börja.', 'クラブには、これから{始|はじ}めたい{大人|おとな}のためのグループもあります。'),
 ])
conv = ('Ni pratar om handboll och andra lagsporter.',
 ['Har du spelat handboll eller sett en match?', 'Vilka lagsporter är populära i Japan och i Sverige?', 'Vad tycker du om reglerna i handboll?', 'Skulle du vilja börja spela i en grupp för vuxna?'])
v2(126, 'handboll', 'Handboll', 'ハンドボール',
   'Lär dig berätta om en handbollsmatch och förklara de viktigaste reglerna.',
   'ハンドボールの{試合|しあい}について{話|はな}し、{大切|たいせつ}なルールを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'lagsport'])

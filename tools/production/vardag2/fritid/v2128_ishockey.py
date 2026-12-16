import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.klubba.1', examples=[{'sv': 'Han slår på verktyget med en klubba.', 'ja': '{彼|かれ}は{木槌|きづち}で{道具|どうぐ}をたたきます。'}])
fix('s.rink.1', examples=[{'sv': 'Spelarna åker ut på rinken, och alla i hallen jublar.', 'ja': '{選手|せんしゅ}たちがリンクに{出|で}てくると、{会場|かいじょう}の{全員|ぜんいん}が{歓声|かんせい}を{上|あ}げます。'}])
fix('s.forward.1', defSv='I ishockey och några andra lagsporter: en spelare som mest spelar längst fram och ska göra mål.',
    defJa='アイスホッケーなどのチームスポーツで、{主|おも}に{前|まえ}のほうでプレーし、ゴールを{決|き}める{役目|やくめ}の{選手|せんしゅ}。')

reading = ('Kenji går på ishockey', [
 'Kenji kommer från Kushiro på Hokkaido, där han spelade ishockey som barn. Hans kollega Johan har biljetter till en match i SHL, den högsta ligan i Sverige. De möts utanför ishallen en kall lördag i januari.',
 'Inne i hallen är det fullt med folk. När spelarna åker ut på rinken jublar alla. Spelarna har skridskor, hjälm och en klubba, och pucken studsar mot sargen när de värmer upp. Varje lag har fem spelare på isen och en målvakt. Johan förklarar att backarna mest spelar i försvaret och att forwardsen ska göra mål.',
 'En match har tre perioder på tjugo minuter, och klockan stannar varje gång domaren blåser. Lagen byter spelare hela tiden, och spelarna tacklar varandra hårt längs sargen. – De orkar bara spela en minut i taget, säger Johan.',
 'I den andra perioden slår en back i bortalaget en forward med klubban. Han får utvisning i två minuter och måste sitta utanför isen. Hemmalaget har nu en spelare mer, och efter en minut skjuter en back ett hårt skott. Pucken går in, och spelaren som satt utanför får komma tillbaka.',
 'Hemmalaget vinner med 3–2. På vägen hem berättar Johan att han åkte skridskor på sjön varje vinter när han var liten. – Det gjorde jag också, säger Kenji. Hokkaido och Sverige är ganska lika på vintern.',
 ], [
  ch('q1', 'detail', 'Hur många spelare har varje lag på isen?', ['Fem spelare och en målvakt', 'Elva spelare', 'Fyra spelare och en målvakt', 'Sex spelare och två målvakter'],
     'Varje lag har fem spelare på isen och en målvakt.', '{各|かく}チームは{氷|こおり}の{上|うえ}に{選手|せんしゅ}5{人|にん}とゴールキーパー1{人|ひとり}を{出|だ}しています。'),
  ch('q2', 'detail', 'Hur lång är en period?', ['Tjugo minuter', 'Tio minuter', 'Femton minuter', 'En halvtimme'],
     'En match har tre perioder på tjugo minuter, och klockan stannar varje gång domaren blåser.', '1ピリオドは20{分|ぷん}です。'),
  ch('q3', 'usage', 'Varför får backen i bortalaget utvisning?', ['Han slår en forward med klubban', 'Han skjuter för hårt', 'Han kommer för sent', 'Han tappar sin klubba'],
     'I den andra perioden slår en back i bortalaget en forward med klubban.', 'ディフェンスの{選手|せんしゅ}がスティックでフォワードをたたいたので、{退場|たいじょう}になります。'),
  tf('q4', 'inference', 'Spelaren som har utvisning får komma tillbaka när hemmalaget gör mål.', True,
     'Pucken går in, och spelaren som satt utanför får komma tillbaka.', 'ゴールが{決|き}まると、{退場|たいじょう}していた{選手|せんしゅ}は{氷|こおり}の{上|うえ}に{戻|もど}れます。'),
  tf('q5', 'detail', 'Bortalaget vinner matchen.', False,
     'Hemmalaget vinner med 3–2.', 'ホームチームが3{対|たい}2で{勝|か}ちます。'),
 ])
conv = ('Ni pratar om ishockey och andra vintersporter.',
 ['Har du sett en ishockeymatch? Var och hur var det?', 'Kan du åka skridskor?', 'Är ishockey populärt i Japan?', 'Vilken vintersport tycker du mest om?'])
v2(128, 'ishockey', 'Ishockey', 'アイスホッケー',
   'Lär dig berätta om en ishockeymatch och förklara hur spelet går till och vilka spelare som finns på isen.',
   'アイスホッケーの{試合|しあい}について{話|はな}し、ゲームの{進|すす}め{方|かた}や{氷|こおり}の{上|うえ}にいる{選手|せんしゅ}について{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['fritid', 'sport', 'vintersport'])

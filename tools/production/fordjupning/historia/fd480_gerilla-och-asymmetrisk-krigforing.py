import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('När den svage slåss mot den starke', [
 'I många krig har den ena sidan varit mycket underlägsen den andra. Den har haft färre soldater, sämre vapen och inga flygplan. Ändå har den svaga sidan ibland vunnit, eller i alla fall gjort kriget så dyrt att den starka gav upp. Det beror på att den svaga sidan slåss på ett annat sätt.',
 'Under andra världskriget var Norge ockuperat av Tyskland. Små grupper av norrmän kämpade i hemlighet mot ockupationsmakten. År 1943 lyckades de sabotera en fabrik där Tyskland gjorde ett ämne som behövdes för att forska om nya vapen. De tog sig in på natten, förstörde maskinerna och kom därifrån utan att någon dog.',
 'I andra krig har en milis, en grupp vanliga människor med vapen, slagits mot en riktig armé. En krypskytt som gömmer sig och skjuter mot mål långt bort kan stoppa en hel grupp soldater. Den svaga sidan försöker undvika öppna slag, där den skulle förlora.',
 'Men gränsen mellan krig och brott är viktig. Terrorism är när en grupp med vilja skadar oskyldiga människor för att sprida rädsla och nå politiska mål. Ett attentat är ett planerat anfall mot en viktig person eller plats. Ett attentat kan förändra världen: år 1914 sköts tronföljaren från Österrike i en stad på Balkan, och några veckor senare började första världskriget.',
 'I dag kan man också anfalla utan vapen. Ett cyberangrepp går genom datorer och nätverk och kan stoppa banker, sjukhus eller elnätet. År 2007 drabbades Estland av stora cyberangrepp. Därför bygger länder upp ett cyberförsvar. Samtidigt pågår ett informationskrig, en kamp om vad folk ska tro, med lögner och falska nyheter på nätet. Även här kan en liten grupp göra stor skada.'],
 [ch('q1', 'inference', 'Hur kan en underlägsen sida vinna ett krig, enligt texten?', ['Genom att slåss på ett annat sätt', 'Genom att köpa fler flygplan', 'Genom att möta fienden i öppna slag', 'Genom att ge upp'],
     'Det beror på att den svaga sidan slåss på ett annat sätt.', 'それは、{弱|よわ}い{側|がわ}が{違|ちが}うやり{方|かた}で{戦|たたか}うからです。'),
  ch('q2', 'detail', 'Vad gjorde grupperna i Norge 1943?', ['De saboterade en fabrik', 'De sköt en tronföljare', 'De gjorde ett cyberangrepp', 'De byggde en armé'],
     'År 1943 lyckades de sabotera en fabrik där Tyskland gjorde ett ämne som behövdes för att forska om nya vapen.', '1943{年|ねん}、{彼|かれ}らは、ドイツが{新|あたら}しい{兵器|へいき}の{研究|けんきゅう}に{必要|ひつよう}な{物質|ぶっしつ}を{作|つく}っていた{工場|こうじょう}の{破壊工作|はかいこうさく}に{成功|せいこう}しました。'),
  tf('q3', 'usage', 'En milis är en del av landets riktiga armé.', False,
     'I andra krig har en milis, en grupp vanliga människor med vapen, slagits mot en riktig armé.', '{民兵|みんぺい}は、{武器|ぶき}を{持|も}った{普通|ふつう}の{人々|ひとびと}の{集団|しゅうだん}で、{正規|せいき}の{軍隊|ぐんたい}とは{違|ちが}います。'),
  ch('q4', 'detail', 'Vad hände några veckor efter attentatet 1914?', ['Första världskriget började', 'Andra världskriget tog slut', 'Norge blev ockuperat', 'Estland drabbades av cyberangrepp'],
     'Ett attentat kan förändra världen: år 1914 sköts tronföljaren från Österrike i en stad på Balkan, och några veckor senare började första världskriget.', '1914{年|ねん}、バルカン{半島|はんとう}の{町|まち}でオーストリアの{皇太子|こうたいし}が{撃|う}たれ、その{数週間後|すうしゅうかんご}に{第一次世界大戦|だいいちじせかいたいせん}が{始|はじ}まりました。'),
  tf('q5', 'inference', 'Ett cyberangrepp kan skada ett land utan att någon skjuter.', True,
     'Ett cyberangrepp går genom datorer och nätverk och kan stoppa banker, sjukhus eller elnätet.', 'サイバー{攻撃|こうげき}はコンピューターやネットワークを{通|とお}して{行|おこな}われ、{銀行|ぎんこう}や{病院|びょういん}、{電力網|でんりょくもう}を{止|と}めることがあります。')])
conv = ('Ni pratar om krig där sidorna är mycket olika starka.',
 ['Var går gränsen mellan en gerilla och en grupp som sysslar med terrorism, tycker du?', 'Varför tror du att cyberangrepp har blivit vanligare?',
  'Hur kan man skydda sig mot falska nyheter på nätet?', 'Vad tror du att vanliga människor kan göra om deras land blir ockuperat?'])
fd(480, 'gerilla-och-asymmetrisk-krigforing', 'Gerilla och asymmetrisk krigföring', 'ゲリラと{非対称戦争|ひたいしょうせんそう}',
   'Lär dig förklara hur en mycket svagare sida kan slåss mot en starkare och var gränsen går mellan krig och terrorism. Du kan också beskriva hur man i dag kan anfalla ett land med datorer och falska nyheter.',
   'はるかに{弱|よわ}い{側|がわ}が{強|つよ}い{相手|あいて}とどう{戦|たたか}うか、{戦争|せんそう}とテロの{境目|さかいめ}がどこにあるかを{説明|せつめい}できるようになります。また、{今|いま}ではコンピューターや{偽|にせ}のニュースで{国|くに}を{攻撃|こうげき}できることも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', 'säkerhet'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Soldater i långa linjer', [
 'Under 1700-talet slogs arméerna i Europa på ett sätt som i dag kan se konstigt ut. Infanteriet stod i långa och tunna rader, bara tre eller fyra soldater djupt, och gick rakt mot fienden. Det här sättet att slåss kallas linjetaktik.',
 'Varför gjorde man så? Gevären var långsamma att ladda och träffade dåligt på långt håll. Om soldaterna stod i en lång linje kunde nästan alla skjuta på en gång. Arméns front blev då mycket bred men tunn. En salva från hundratals gevär gjorde mer verkan än många skott som kom ett och ett, och den skrämde dessutom fienden.',
 'För att detta skulle fungera måste soldaterna göra exakt samma sak samtidigt. Därför var exercis en stor del av livet som soldat. Man exercerade varje dag: marscherade, vände sig, laddade och sköt på kommando. Målet var att allt skulle gå automatiskt, även när soldaterna var rädda. Den som inte lystrade till ett kommando kunde bli straffad.',
 'I ett slag avancerade linjen långsamt mot fienden. Officerarna väntade ofta så länge som möjligt med att ge eld, eftersom gevären träffade bättre när fienden var nära. Ibland sköt en rad i taget, så att eldgivningen aldrig tog slut helt. När raden hade laddat igen var det dess tur att skjuta.',
 'Omkring år 1700 blev bajonetten vanlig. Den sattes fast längst fram på geväret, som då blev ett slags spjut. Efter några salvor kunde soldaterna därför anfalla med bajonett. Linjetaktiken var vanlig i Europa ända till början av 1800-talet, när bättre vapen gjorde det för farligt att stå i öppna rader.'],
 [ch('q1', 'detail', 'Varför stod soldaterna i långa och tunna rader?', ['Så att nästan alla kunde skjuta på en gång', 'Så att fienden inte skulle se dem', 'Så att de kunde springa snabbare', 'Så att officerarna fick plats'],
     'Om soldaterna stod i en lång linje kunde nästan alla skjuta på en gång.', '{長|なが}い{横隊|おうたい}に{並|なら}べば、ほとんどの{兵士|へいし}が{同時|どうじ}に{撃|う}てたからです。'),
  tf('q2', 'detail', 'Soldaterna exercerade bara några gånger om året.', False,
     'Man exercerade varje dag: marscherade, vände sig, laddade och sköt på kommando.', '{兵士|へいし}は{毎日|まいにち}{教練|きょうれん}をして、{号令|ごうれい}で{行進|こうしん}し、{向|む}きを{変|か}え、{弾|たま}を{込|こ}めて{撃|う}ちました。'),
  ch('q3', 'usage', 'Vad betyder det att officerarna ”väntade med att ge eld”?', ['De väntade med att låta soldaterna skjuta', 'De väntade med att tända en eld i lägret', 'De väntade med att anfalla med bajonett', 'De väntade med att gå hem'],
     'Officerarna väntade ofta så länge som möjligt med att ge eld, eftersom gevären träffade bättre när fienden var nära.', '「ge eld」は「{撃|う}て」と{命|めい}じることです。{敵|てき}が{近|ちか}いほうがよく{当|あ}たるので、{士官|しかん}はできるだけ{待|ま}ちました。'),
  tf('q4', 'inference', 'När en rad i taget sköt, blev det inga långa pauser i skjutandet.', True,
     'Ibland sköt en rad i taget, så att eldgivningen aldrig tog slut helt.', '{一列|いちれつ}ずつ{撃|う}つと、{射撃|しゃげき}が{完全|かんぜん}に{止|と}まることはありませんでした。'),
  ch('q5', 'inference', 'Varför slutade man med linjetaktik, enligt texten?', ['Bättre vapen gjorde det för farligt', 'Soldaterna ville inte exercera', 'Bajonetten blev förbjuden', 'Arméerna blev för små'],
     'Linjetaktiken var vanlig i Europa ända till början av 1800-talet, när bättre vapen gjorde det för farligt att stå i öppna rader.', 'よりよい{武器|ぶき}ができて、{開|ひら}けた{場所|ばしょ}に{並|なら}んで{立|た}つことが{危険|きけん}になりすぎたからです。')])
conv = ('Ni pratar om hur soldater tränade och slogs på 1700-talet.',
 ['Varför tror du att exercis var så viktig för soldaterna?', 'Hur tror du att det kändes att stå i en linje och gå mot fienden?',
  'Finns det något i dag där man övar samma rörelser om och om igen?', 'Vad vet du om hur samurajer tränade i Japan?'])
fd(426, 'exercis-och-salvor', 'Exercis och salvor', '{教練|きょうれん}と{一斉射撃|いっせいしゃげき}',
   'Lär dig förklara hur arméerna slogs i långa linjer på 1700-talet och varför soldaterna övade så mycket. Du kan också beskriva hur man sköt och anföll i ett slag.',
   '1700{年代|ねんだい}の{軍隊|ぐんたい}が{長|なが}い{横隊|おうたい}でどのように{戦|たたか}い、なぜ{兵士|へいし}がそれほど{訓練|くんれん}したのかを{説明|せつめい}できるようになります。また、{戦|たたか}いの{中|なか}でどのように{撃|う}ち、{攻撃|こうげき}したかも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', '1700-talet'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
reading = ('När material blir varma och blandas', [
 'Människor gör saker av många olika material. Hus, bord och stolar gör man ofta av trä. Påsar, flaskor och leksaker är ofta gjorda av plast, som är lätt. Broar och skepp bygger man av järn. Järn är en metall, precis som guld och silver.',
 'Metaller har en viktig egenskap: de blir varma snabbt. Därför gör man kastruller av metall. Om man värmer järn mycket, blir det först rött. Vid en ännu högre temperatur smälter det och blir flytande. Trä smälter inte. Det börjar brinna i stället.',
 'Is smälter redan när det blir varmare än noll grader. När vatten kokar, kommer det ånga från det. Ånga är vatten som gas. Om man håller en kall tallrik över kastrullen, blir ångan vatten igen på tallrikens yta.',
 'Om man blandar två ämnen, får man en blandning. Luft är en blandning av olika gaser. Om man blandar salt i vatten, kan man inte se saltet längre. Men vattnet smakar salt, så saltet finns kvar.',
 'Man kan också visa det på ett annat sätt. Väg först saltet och vattnet var för sig. Väg sedan blandningen. Den väger lika mycket som saltet och vattnet tillsammans.'],
 [tf('q1', 'detail', 'Trä smälter när det blir mycket varmt.', False,
     'Trä smälter inte.', '{木|き}は{溶|と}けません。{代|か}わりに{燃|も}え{始|はじ}めます。'),
  ch('q2', 'usage', 'Vilket ord passar? ”Kastrullen är gjord av …, så den blir varm snabbt.”', ['metall', 'trä', 'plast', 'ånga'],
     'Därför gör man kastruller av metall.', '{金属|きんぞく}はすぐに{熱|あつ}くなるので、なべは{金属|きんぞく}で{作|つく}ります。'),
  tf('q3', 'inference', 'Saltet är borta när man inte kan se det i vattnet.', False,
     'Men vattnet smakar salt, så saltet finns kvar.', '{水|みず}が{塩|しお}からいので、{塩|しお}はなくなっていません。'),
  ch('q4', 'detail', 'Var blir ångan vatten igen, enligt texten?', ['På ytan av en kall tallrik', 'I kastrullen', 'I saltet', 'I en påse av plast'],
     'Om man håller en kall tallrik över kastrullen, blir ångan vatten igen på tallrikens yta.', '{冷|つめ}たい{皿|さら}をなべの{上|うえ}に{持|も}つと、{蒸気|じょうき}は{皿|さら}の{表面|ひょうめん}で{水|みず}に{戻|もど}ります。'),
  ch('q5', 'inference', 'Man blandar 100 gram vatten och 10 gram salt. Hur mycket väger blandningen?', ['110 gram', '100 gram', '10 gram', '90 gram'],
     'Den väger lika mycket som saltet och vattnet tillsammans.', '{混|ま}ぜたものの{重|おも}さは、{塩|しお}と{水|みず}を{合|あ}わせた{重|おも}さと{同|おな}じです。100＋10で110グラムです。')])
conv = ('Ni pratar om material och blandningar i köket: vad saker är gjorda av och vad som händer när man värmer och blandar.',
 ['Vilka saker i ditt kök är gjorda av metall, trä eller plast?', 'Varför har en kastrull ofta ett handtag av trä eller plast?',
  'Vad blandar du när du lagar mat eller dricker något?', 'Vilka saker smälter när de blir varma?'])
gk(9, 'material-varme-och-blandningar', 'Material, värme och blandningar', '{材料|ざいりょう}、{熱|ねつ}、{混合物|こんごうぶつ}',
   'Lär dig berätta vad vanliga saker är gjorda av, vad som händer med olika material när de blir varma, och vad en blandning är.',
   '{身近|みぢか}なものが{何|なに}でできているか、{材料|ざいりょう}が{熱|あつ}くなるとどうなるか、そして{混合物|こんごうぶつ}とは{何|なに}かを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['kemi', 'fysik', 'naturvetenskap'])

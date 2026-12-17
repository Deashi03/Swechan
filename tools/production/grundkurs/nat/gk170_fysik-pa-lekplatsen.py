import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.svängning.1', defSv='En rörelse fram och tillbaka eller upp och ner kring samma läge, som händer igen och igen.')
fix('s.gungbräda.1', defSv='En lång bräda som vilar på mitten, så att två barn kan sitta i var sin ände och åka upp och ner.')
fix('s.balans.2', defSv='När olika delar är lika starka eller viktiga, så att helheten känns lugn och trygg.',
    defJa='いろいろな{部分|ぶぶん}が{同|おな}じくらい{強|つよ}い、または{大切|たいせつ}で、{全体|ぜんたい}が{落|お}ち{着|つ}いて{安心|あんしん}できる{感|かん}じがすること。')
fix('s.centrifugalkraft.1',
    defSv='Den kraft som man känner utåt, bort från mitten, när man åker runt och runt.',
    defJa='ぐるぐる{回|まわ}るときに、{中心|ちゅうしん}から{外|そと}へ{向|む}かって{感|かん}じる{力|ちから}。',
    examples=[{'sv': 'I karusellen trycker centrifugalkraften oss utåt.', 'ja': 'メリーゴーラウンドでは、{遠心力|えんしんりょく}で{体|からだ}が{外|そと}に{押|お}されます。'},
              {'sv': 'När bussen svänger snabbt, känner man centrifugalkraften.', 'ja': 'バスが{急|きゅう}に{曲|ま}がると、{遠心力|えんしんりょく}を{感|かん}じます。'}],
    explanation={'sv': 'Centrifugalkraften är det man känner när bilen svänger snabbt och man trycks mot dörren. Fysiker kallar den en skenbar kraft: det är egentligen trögheten som gör att kroppen vill fortsätta rakt fram. Tvättmaskinen använder samma idé när den snurrar snabbt för att få ut vatten ur kläderna.',
                 'ja': '{遠心力|えんしんりょく}は、{車|くるま}が{急|きゅう}に{曲|ま}がってドアに{押|お}しつけられるときに{感|かん}じる{力|ちから}です。{物理学者|ぶつりがくしゃ}はこれを{見|み}かけの{力|ちから}と{呼|よ}びます。{本当|ほんとう}は、{慣性|かんせい}のために{体|からだ}がまっすぐ{進|すす}み{続|つづ}けようとしているのです。{洗濯機|せんたくき}が{速|はや}く{回|まわ}って{服|ふく}から{水|みず}を{出|だ}すのも、{同|おな}じしくみです。'})
fix('s.centripetalkraft.1',
    defSv='Den kraft som får ett föremål att röra sig runt i en ring och som pekar in mot mitten.',
    defJa='{物|もの}を{円|えん}を{描|えが}くように{動|うご}かす、{中心|ちゅうしん}に{向|む}かう{力|ちから}。',
    explanation={'sv': 'Allt som rör sig runt i en ring behöver en kraft in mot mitten, annars skulle det fortsätta rakt fram. För en bil i en kurva är det friktionen mellan hjulen och vägen som ger centripetalkraften. För månen är det jordens tyngdkraft.',
                 'ja': '{円|えん}を{描|えが}いて{動|うご}くものには、{中心|ちゅうしん}に{向|む}かう{力|ちから}が{必要|ひつよう}です。それがなければ、まっすぐ{進|すす}んでしまいます。カーブを{曲|ま}がる{車|くるま}では、タイヤと{道路|どうろ}の{間|あいだ}の{摩擦|まさつ}が{向心力|こうしんりょく}になります。{月|つき}の{場合|ばあい}は{地球|ちきゅう}の{重力|じゅうりょく}です。'})
fix('s.svängning.1', explanation={
    'sv': 'En svängning är en rörelse som går fram och tillbaka kring ett mittläge, igen och igen. En gunga, en pendel och en vikt i en fjäder gör svängningar. Inom fysiken säger man att något svänger eller är i svängning. Svängningar kan också skapa vågor och ljud.',
    'ja': '「svängning」は、{真|ま}ん{中|なか}の{位置|いち}を{中心|ちゅうしん}に{行|い}ったり{来|き}たりをくり{返|かえ}す{動|うご}きです。ブランコ、{振|ふ}り{子|こ}、ばねにつけたおもりは、どれも{振動|しんどう}します。{物理|ぶつり}では「något svänger」「är i svängning」と{言|い}います。{振動|しんどう}は{波|なみ}や{音|おと}を{生|う}み{出|だ}すこともあります。'})
fix('s.svängning.2', examples=[{'sv': 'Efter mötet kom en svängning: plötsligt ville de flesta något annat.', 'ja': '{会議|かいぎ}のあと{流|なが}れが{変|か}わり、{急|きゅう}にほとんどの{人|ひと}が{別|べつ}のことを{望|のぞ}むようになりました。'}])
reading = ('En eftermiddag på lekplatsen', [
 'Kenji och hans dotter Saki är på lekplatsen. Först sitter de på gungbrädan. Kenji är mycket tyngre, så han sitter nära mitten, och Saki sitter längst ut. Då blir det balans. Det är samma regel som för en hävstång.',
 'Sedan står Saki på ett ben på en låg sten. – Håll tyngdpunkten över foten! säger Kenji. Om tyngdpunkten hamnar utanför foten, ramlar man.',
 'Till sist åker de karusell. – Det känns som om jag ska flyga ut! ropar Saki. – Det kallas centrifugalkraft, säger Kenji. Men egentligen vill kroppen bara fortsätta rakt fram. Det är centripetalkraften från karusellen som håller dig kvar och drar dig in mot mitten.',
 'En gunga fungerar som en pendel. När den hänger rakt ner, är den i sitt jämviktsläge. Kenji knuffar Saki, och gungan gör långa svängningar fram och tillbaka. Ju hårdare han knuffar, desto större blir utslaget.',
 'När Kenji slutar knuffa, blir svängningarna mindre och mindre. Det beror på att friktionen och luften hela tiden tar lite av energin. Men tiden för en hel svängning ändras nästan inte. Därför använde man förr pendlar i klockor.'],
 [ch('q1', 'detail', 'Var sitter Kenji på gungbrädan?', ['Nära mitten', 'Längst ut', 'På marken bredvid', 'I samma ände som Saki'],
     'Kenji är mycket tyngre, så han sitter nära mitten, och Saki sitter längst ut.', 'ケンジはずっと{重|おも}いので、{真|ま}ん{中|なか}の{近|ちか}くに{座|すわ}ります。'),
  tf('q2', 'inference', 'Saki är lättare än Kenji.', True,
     'Kenji är mycket tyngre, så han sitter nära mitten, och Saki sitter längst ut.', 'ケンジのほうがずっと{重|おも}いので、サキのほうが{軽|かる}いです。'),
  ch('q3', 'detail', 'Vad håller Saki kvar i karusellen, enligt Kenji?', ['Centripetalkraften från karusellen', 'Centrifugalkraften', 'Tyngdpunkten', 'Utslaget'],
     'Det är centripetalkraften från karusellen som håller dig kvar och drar dig in mot mitten.', 'サキを{中心|ちゅうしん}に{向|む}かって{引|ひ}き、{落|お}ちないようにしているのは、メリーゴーラウンドからの{向心力|こうしんりょく}です。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Gungan hänger rakt ner och står still. Den är i sitt …”', ['jämviktsläge', 'utslag', 'balans', 'karusell'],
     'När den hänger rakt ner, är den i sitt jämviktsläge.', 'まっすぐ{下|した}にぶら{下|さ}がって{止|と}まっている{位置|いち}が「jämviktsläge（{平衡|へいこう}{位置|いち}）」です。'),
  tf('q5', 'inference', 'En pendel passar i en klocka, eftersom en hel svängning tar nästan lika lång tid hela tiden.', True,
     'Men tiden för en hel svängning ändras nästan inte.', '{振|ふ}れが{小|ちい}さくなっても、{一往復|いちおうふく}の{時間|じかん}はほとんど{変|か}わらないので、{時計|とけい}に{使|つか}えます。')])
conv = ('Ni pratar om lekplatser och om fysik i lek och vardag.',
 ['Vad tyckte du mest om att göra på lekplatsen när du var barn?', 'Har du åkt en karusell som snurrade mycket fort? Hur kändes det?',
  'Var i vardagen behöver man hålla balansen?', 'Har du sett en gammal klocka med pendel?'])
facts = [
 {'text': 'En svängning dämpas eftersom friktion och luftmotstånd hela tiden gör om en del av rörelseenergin till värme.', 'source': 'Nationalencyklopedin, uppslaget ”dämpning”', 'checked': '2026-12-02', 'recheck': 'aldrig'},
 ('För små utslag är en pendels svängningstid nästan oberoende av utslaget (isokronism), vilket gjorde pendeln användbar i klockor.', 'Nationalencyklopedin, uppslaget ”pendel”', 'aldrig'),
 ('Centrifugalkraften är en skenbar kraft; det är centripetalkraften som håller en kropp i cirkelrörelse. En gungbräda är i jämvikt när vridmomenten på båda sidor är lika stora.', 'Nationalencyklopedin, uppslagen ”centrifugalkraft” och ”hävstång”', 'aldrig'),
]
gk(170, 'fysik-pa-lekplatsen', 'Fysik på lekplatsen', '{公園|こうえん}の{遊具|ゆうぐ}と{物理|ぶつり}',
   'Lär dig hur balans, tyngdpunkt, krafter i en cirkelrörelse och svängningar fungerar, med exempel från en lekplats.',
   'バランス、{重心|じゅうしん}、{円運動|えんうんどう}の{力|ちから}、{振動|しんどう}のしくみを、{公園|こうえん}の{遊具|ゆうぐ}を{例|れい}にして{学|まな}びます。',
   'B2', reading, conv, tags=['fysik', 'mekanik', 'svängningar'], factSources=facts)

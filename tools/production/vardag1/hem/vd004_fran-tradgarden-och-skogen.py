import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.sallad.2', examples=[{'sv': 'Jag köper en sallad till middagen.', 'ja': '{夕食|ゆうしょく}{用|よう}にレタスを1つ{買|か}います。'}])
fix('s.odla.1', examples=[{'sv': 'Erik odlar sallad i trädgården.', 'ja': 'エリックは{庭|にわ}でレタスを{育|そだ}てています。'}])
fix('s.rå.1', examples=[{'sv': 'Sallad äter man nästan alltid rå.', 'ja': 'レタスはほとんどいつも{生|なま}で{食|た}べます。'}])
fix('s.skala.1', defSv='Ta bort skalet från något, till exempel ett ägg eller en frukt.',
    defJa='{卵|たまご}や{果物|くだもの}などの{皮|かわ}や{殻|から}を{取|と}る。',
    examples=[{'sv': 'Aiko skalar ett kokt ägg.', 'ja': 'アイコはゆで{卵|たまご}の{殻|から}をむきます。'}],
    frame={'complement': 'ägget'})
reading = ('En sommardag hos mormor', [
 'Det är juli, och Karin hälsar på sin mormor på landet. Mormor har en stor trädgård. Där odlar hon sallad, jordgubbar och många andra saker.',
 '– Jordgubbarna är röda nu, säger mormor. Vi tar några till lunch. Karin äter en jordgubbe direkt från trädgården. Den är söt och varm av solen.',
 'Till lunch gör de en stor sallad. Salladen är färsk, för mormor tog den från trädgården för en timme sedan. Karin skalar några ägg, och skalen lägger hon i en påse.',
 'På eftermiddagen går de till skogen. Mormor vet var det finns svamp. – Ät aldrig svamp rå, säger hon. Och ta bara svamp som du känner igen. Vissa är farliga.',
 'På kvällen kokar mormor sylt av jordgubbarna. Hon gör också saft. – Nu har vi sylt och saft hela vintern, säger hon. Karin får ta med sig lite sylt hem.'],
 [ch('q1', 'detail', 'Vad odlar mormor i trädgården?', ['Sallad och jordgubbar', 'Svamp och sallad', 'Bara jordgubbar', 'Ingenting, hon köper allt'],
     'Där odlar hon sallad, jordgubbar och många andra saker.', 'おばあちゃんは{庭|にわ}でレタスやいちごなどを{育|そだ}てています。'),
  tf('q2', 'inference', 'Salladen till lunch är färsk.', True,
     'Salladen är färsk, för mormor tog den från trädgården för en timme sedan.', '1{時間|じかん}{前|まえ}に{庭|にわ}から{取|と}ったばかりなので、{新鮮|しんせん}です。'),
  ch('q3', 'usage', 'Karin skalar några ägg. Vad gör hon?', ['Hon tar bort det hårda runt äggen.', 'Hon kokar äggen.', 'Hon köper äggen.', 'Hon lägger äggen i salladen hela.'],
     'Karin skalar några ägg, och skalen lägger hon i en påse.', '「skala」は{殻|から}や{皮|かわ}を{取|と}ることです。カリンは{卵|たまご}の{殻|から}をむいて、{殻|から}を{袋|ふくろ}に{入|い}れます。'),
  tf('q4', 'detail', 'Mormor säger att man kan äta all svamp i skogen.', False,
     'Och ta bara svamp som du känner igen. Vissa är farliga.', 'おばあちゃんは、{知|し}っているきのこだけを{取|と}るように{言|い}います。{危険|きけん}なきのこもあるからです。'),
  ch('q5', 'detail', 'Vad gör mormor av jordgubbarna på kvällen?', ['Sylt och saft', 'En sallad', 'En kaka', 'Ingenting, de äter dem'],
     'På kvällen kokar mormor sylt av jordgubbarna. Hon gör också saft.', '{夜|よる}、おばあちゃんはいちごでジャムを{煮|に}て、ジュースも{作|つく}ります。')])
conv = ('Ni pratar om frukt, bär och mat från naturen.',
 ['Vilka bär och frukter äter du helst på sommaren?', 'Har du odlat något själv? Vad?',
  'Vad äter man rått i Japan som man sällan äter rått i Sverige?', 'Har du letat svamp i skogen? Vad är viktigt att tänka på?'])
vd(4, 'fran-tradgarden-och-skogen', 'Från trädgården och skogen', '{庭|にわ}と{森|もり}からの{恵|めぐ}み',
   'Lär dig prata om mat som man odlar eller hittar i naturen, säga om den är färsk eller rå och berätta vad man gör av bär.',
   '{自分|じぶん}で{育|そだ}てたり{自然|しぜん}の{中|なか}で{見|み}つけたりする{食|た}べ{物|もの}について{話|はな}し、それが{新鮮|しんせん}か{生|なま}かを{言|い}い、ベリーで{何|なに}を{作|つく}るかを{説明|せつめい}できるようになります。',
   'A2', reading, conv, tags=['mat', 'trädgård', 'bär'])

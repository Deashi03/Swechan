import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.ingrediens.1', explanation={'sv': 'Ingredienser är allt som finns i en maträtt eller en vara. På en vara i affären står ingredienserna i ordning: det som det finns mest av står först.',
                                   'ja': '「ingrediens」は、{料理|りょうり}や{商品|しょうひん}に{入|はい}っているもの{全部|ぜんぶ}です。お{店|みせ}の{商品|しょうひん}には{順番|じゅんばん}に{書|か}いてあり、いちばん{多|おお}く{入|はい}っているものが{最初|さいしょ}に{来|き}ます。'})
fix('s.tonfisk.1', defSv='En stor fisk som lever i havet. Man köper den ofta färdig att äta, i en liten låda av metall.',
    defJa='{海|うみ}にすむ{大|おお}きな{魚|さかな}。そのまま{食|た}べられるように、{小|ちい}さな{金属|きんぞく}の{入|い}れ{物|もの}に{入|はい}ったもの（{缶詰|かんづめ}）をよく{買|か}う。',
    usageNote={'sv': 'I Sverige äter man mest tonfisk som är färdig att äta, och sällan färsk.', 'ja': 'スウェーデンでは{缶詰|かんづめ}のツナをよく{食|た}べ、{生|なま}のマグロはあまり{食|た}べません。'})
reading = ('Middag från balkongen', [
 'Emma har en liten balkong där hon odlar örter: persilja, basilika, gräslök och timjan. På sommaren använder hon dem nästan varje dag.',
 'I kväll kommer hennes vän Ingrid på middag. Emma vill laga något enkelt och nyttigt. Hon tittar i köket vad hon har för ingredienser.',
 'I skåpet finns pasta, tonfisk, olja och honung. Hennes mormor brukar säga att man alltid ska ha lite mat hemma som håller länge, om det blir kris. Därför har Emma alltid tonfisk och pasta i skåpet.',
 'Hon kokar pastan och blandar den med tonfisk, tomater och lite olja. Ovanpå lägger hon basilika och gräslök från balkongen. Till salladen gör hon en sås av olja, citron och lite honung.',
 '– Vad gott! säger Ingrid. Är det persilja? – Nej, det är gräslök, säger Emma. Persiljan och timjanen sparar jag till fisken på lördag.'],
 [ch('q1', 'detail', 'Var odlar Emma sina örter?', ['På balkongen', 'I trädgården', 'I köket', 'Hos mormor'],
     'Emma har en liten balkong där hon odlar örter: persilja, basilika, gräslök och timjan.', 'エマは{小|ちい}さなベランダでハーブを{育|そだ}てています。'),
  tf('q2', 'inference', 'Emma vill laga en svår och dyr middag.', False,
     'Emma vill laga något enkelt och nyttigt.', 'エマは{簡単|かんたん}で{体|からだ}にいいものを{作|つく}りたいと{思|おも}っています。'),
  ch('q3', 'detail', 'Varför har Emma alltid tonfisk och pasta hemma?', ['Hennes mormor säger att man ska ha mat som håller länge.', 'Hon äter det varje dag.', 'Ingrid tycker mycket om det.', 'Det växer på balkongen.'],
     'Hennes mormor brukar säga att man alltid ska ha lite mat hemma som håller länge, om det blir kris.', 'おばあさんは、{非常時|ひじょうじ}のために{長持|ながも}ちする{食|た}べ{物|もの}をいつも{家|いえ}に{置|お}いておくべきだと{言|い}っています。'),
  ch('q4', 'usage', 'Pasta, tonfisk och olja är saker som maten är gjord av. Vad kallas de?', ['Ingredienser', 'Örter', 'Möbler', 'Kriser'],
     'Hon tittar i köket vad hon har för ingredienser.', '{料理|りょうり}を{作|つく}るためのものは「ingredienser」（{材料|ざいりょう}）と{言|い}います。'),
  tf('q5', 'detail', 'Ingrid tror först att det är persilja i maten.', True,
     'Är det persilja?', 'イングリッドは「パセリ？」と{聞|き}きますが、{本当|ほんとう}はチャイブです。')])
conv = ('Ni pratar om örter, om mat som håller länge och om vad ni lagar när det ska gå fort.',
 ['Vilka örter använder du när du lagar mat?', 'Vad har du alltid hemma i skåpet?',
  'Vad lagar du när du vill äta något enkelt och nyttigt?', 'Har du mat hemma om det blir en kris? Vad?'])
vd(117, 'orter-och-mat-i-skapet', 'Örter och mat i skåpet', 'ハーブと{戸棚|とだな}の{食料|しょくりょう}',
   'Lär dig prata om örter och om mat som du har hemma, och berätta vad du lagar av det du har.',
   'ハーブや{家|いえ}にある{食料|しょくりょう}について{話|はな}し、あるもので{何|なに}を{作|つく}るかを{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['mat', 'kryddor', 'skafferi'])

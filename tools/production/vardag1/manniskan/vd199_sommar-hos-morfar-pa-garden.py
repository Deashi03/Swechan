import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Sommar på släktgården', [
 'Varje sommar åker Maja till släktgården i Värmland, där hennes morfar Olle bor. Gården har funnits i släkten i mer än hundra år.',
 'Morfar gick i pension för tio år sedan. Han har varit änkling sedan mormor dog för tre år sedan. Han bor ensam, men grannen Lena, som också är änka, kommer ofta och dricker kaffe med honom.',
 'Maja och morfar är väldigt olika. Han lyssnar på radio och läser tidningen på papper, och hon har alltid mobilen i handen. – Det är en generationsklyfta, säger morfar och skrattar. Men de tycker om att prata med varandra. Morfar har mycket livserfarenhet, och han ger henne ofta bra råd.',
 'En kväll tittar de på gamla bilder. – Titta, alla i släkten har samma näsa! säger Maja. – Ja, det är ett släktdrag, säger morfar. På en av bilderna står Majas förnamn. Hennes gammelmormor hette också Maja.',
 '– Jag vill ha en lugn ålderdom här på gården, säger morfar. Men en dag blir den ett arv till dig och din mamma. Ta väl hand om den då.'],
 [ch('q1', 'detail', 'Hur länge har gården funnits i släkten?', ['I mer än hundra år', 'I tio år', 'I tre år', 'I femtio år'],
     'Gården har funnits i släkten i mer än hundra år.', 'その{農場|のうじょう}は100{年|ねん}{以上|いじょう}、{一族|いちぞく}のものです。'),
  tf('q2', 'detail', 'Morfar bor tillsammans med mormor på gården.', False,
     'Han har varit änkling sedan mormor dog för tre år sedan.', 'おばあさんは3{年|ねん}{前|まえ}に{亡|な}くなり、おじいさんは{一人|ひとり}で{暮|く}らしています。'),
  ch('q3', 'usage', 'Varför säger morfar att det finns en generationsklyfta?', ['De har olika vanor', 'De bor långt ifrån varandra', 'De är arga på varandra', 'De pratar olika språk'],
     'Han lyssnar på radio och läser tidningen på papper, och hon har alltid mobilen i handen.', 'おじいさんはラジオや{紙|かみ}の{新聞|しんぶん}、マヤはいつもスマホと、{習慣|しゅうかん}がちがいます。'),
  tf('q4', 'inference', 'Maja har fått sitt förnamn efter en kvinna i släkten.', True,
     'Hennes gammelmormor hette också Maja.', 'マヤのひいおばあさんも「マヤ」という{名前|なまえ}でした。'),
  ch('q5', 'inference', 'Vad vill morfar att Maja ska göra en dag?', ['Ta hand om gården', 'Sälja gården', 'Gå i pension', 'Flytta till staden'],
     'Ta väl hand om den då.', 'おじいさんは、いつかマヤに{農場|のうじょう}を{大切|たいせつ}にしてほしいと{思|おも}っています。')])
conv = ('Ni pratar om äldre människor i familjen.',
 ['Vad gör dina äldre släktingar efter att de har gått i pension?', 'Finns det ett släktdrag i din familj?',
  'Vad har du lärt dig av någon med mycket livserfarenhet?', 'Märker du en generationsklyfta i din familj? När?'])
vd(199, 'sommar-hos-morfar-pa-garden', 'Sommar hos morfar på gården', '{夏|なつ}は{祖父|そふ}の{農場|のうじょう}で',
   'Lär dig berätta om äldre släktingar, om livet efter jobbet och om det som går i arv i en familj.',
   '{年配|ねんぱい}の{親戚|しんせき}のこと、{仕事|しごと}をやめたあとの{暮|く}らし、{家族|かぞく}に{受|う}け{継|つ}がれるものについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['familj', 'släkt', 'ålder'])

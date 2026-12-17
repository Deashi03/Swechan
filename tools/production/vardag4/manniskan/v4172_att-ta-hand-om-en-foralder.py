import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Karin och pappa', [
 'Karins pappa Lars är åttiotvå år och har demens. Han bor kvar i sitt hus, och Karin, som bor tio minuter bort, hjälper honom varje dag. Hon är anhörigvårdare, fast hon inte tänkte på det ordet förrän en sköterska använde det.',
 'Tre dagar i veckan är Lars på dagverksamhet. Där äter han lunch, sjunger och promenerar med andra. En sköterska från hemsjukvården kommer hem till honom två gånger i veckan och ger honom medicin.',
 'En kväll i januari ringer grannen. Lars har gått ut utan jacka och står och huttrar vid brevlådan. Det är femton grader kallt. – Jag fryser om händerna, säger han när Karin kommer. Läkaren kontrollerar senare att han inte har fått förfrysningar på fingrarna.',
 'Efter den kvällen får Lars bo två veckor på ett korttidsboende, så att Karin kan vila. Hon har en bonusfamilj med tre barn, och de har inte sett henne mycket de senaste månaderna.',
 'Karin pratar ofta med sin vän Jonas, som är hennes bollplank. Hon funderar på att gå ner i tid på jobbet. – Tänk på att du får lägre tjänstepension om lönen blir lägre, säger Jonas. Ring kommunen och fråga vilket stöd som finns för anhöriga.'],
 [ch('q1', 'detail', 'Var bor Karins pappa?', ['I sitt eget hus', 'Hos Karin', 'På ett äldreboende', 'På ett sjukhus'],
     'Han bor kvar i sitt hus, och Karin, som bor tio minuter bort, hjälper honom varje dag.', 'お{父|とう}さんのラーシュは{自分|じぶん}の{家|いえ}に{住|す}み{続|つづ}けています。'),
  tf('q2', 'detail', 'En sköterska kommer hem till Lars och ger honom medicin.', True,
     'En sköterska från hemsjukvården kommer hem till honom två gånger i veckan och ger honom medicin.', '{訪問看護|ほうもんかんご}の{看護師|かんごし}が{週|しゅう}に2{回|かい}{家|いえ}に{来|き}て、{薬|くすり}を{渡|わた}します。'),
  ch('q3', 'inference', 'Varför huttrar Lars vid brevlådan?', ['Han har ingen jacka och det är kallt.', 'Han är rädd för grannen.', 'Han har feber.', 'Han har sprungit.'],
     'Lars har gått ut utan jacka och står och huttrar vid brevlådan.', 'ジャケットを{着|き}ずに{寒|さむ}い{外|そと}に{出|で}たので、{震|ふる}えています。'),
  ch('q4', 'usage', 'Varför får Lars bo på ett korttidsboende?', ['Så att Karin kan vila', 'För att han har fått nytt hus', 'För att Karin flyttar', 'För att han ska träna'],
     'Efter den kvällen får Lars bo två veckor på ett korttidsboende, så att Karin kan vila.', 'カリンが{休|やす}めるように、ラーシュは2{週間|しゅうかん}ショートステイ{施設|しせつ}に{泊|と}まります。'),
  tf('q5', 'inference', 'Jonas tycker att Karin inte behöver tänka på pengar.', False,
     '– Tänk på att du får lägre tjänstepension om lönen blir lägre, säger Jonas.', 'ヨナスは、{収入|しゅうにゅう}が{減|へ}ると{企業年金|きぎょうねんきん}も{少|すく}なくなると{注意|ちゅうい}しています。')])
conv = ('Ni pratar om att ta hand om en äldre person i familjen.',
 ['Vem tar hand om de äldre i familjen i Japan?', 'Vad kan en anhörigvårdare behöva för hjälp?',
  'Vem är ditt bollplank när du ska bestämma något viktigt?', 'Hur skyddar du dig mot kylan på vintern?'])
v4(172, 'att-ta-hand-om-en-foralder', 'Att ta hand om en förälder', '{親|おや}の{世話|せわ}をすること',
   'Lär dig prata om att hjälpa en gammal förälder och om vilken vård och vilket stöd som finns i Sverige.',
   '{年老|としお}いた{親|おや}を{手伝|てつだ}うこと、そしてスウェーデンにある{医療|いりょう}や{支援|しえん}について{話|はな}せるようになります。',
   'B2', reading, conv, tags=['vardag', 'äldre', 'familj'])

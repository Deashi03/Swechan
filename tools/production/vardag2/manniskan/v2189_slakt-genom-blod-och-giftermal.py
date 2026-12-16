import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

reading = ('Släktträffen i Värmland', [
 'Vart femte år har Saras släkt en stor släktträff i Värmland. Släkten härstammar från en liten by där, och många av Saras förfäder var bönder.',
 'I år tar Sara med sig sin man Kenji för första gången. – Får jag presentera min äkta make? säger hon på skoj till sin gamla moster. Kenji skrattar och tar i hand.',
 'Kenji träffar hela familjen. Saras bror Per är hans svåger, och Pers fru Lena är hans svägerska. Lena är också ingift i släkten, så hon förstår hur Kenji känner sig.',
 'En äldre farbror håller ett tal. Han tackar sin maka för femtio år tillsammans och berättar om släkten. Han säger att de kanske är ättlingar till en känd präst. – Men blodsband är inte allt, säger han. De som har gift sig in i släkten är lika mycket familj.',
 'På kvällen sitter Sara och hennes pappa och pratar. – Du tar efter din farmor, säger han. Hon skrattade också så högt.'],
 [ch('q1', 'detail', 'Varifrån härstammar släkten?', ['Från en liten by i Värmland', 'Från Stockholm', 'Från Japan', 'Från Norge'],
     'Släkten härstammar från en liten by där, och många av Saras förfäder var bönder.', '{一族|いちぞく}はヴェルムランドの{小|ちい}さな{村|むら}の{出身|しゅっしん}です。'),
  ch('q2', 'usage', 'Varför säger Sara ”min äkta make” på skoj?', ['Uttrycket låter gammaldags och högtidligt', 'Kenji är inte hennes man', 'Hon har glömt hans namn', 'Hennes moster hör dåligt'],
     '– Får jag presentera min äkta make? säger hon på skoj till sin gamla moster.', '「äkta make」は{古|ふる}めかしく{改|あらた}まった{言|い}い{方|かた}なので、{冗談|じょうだん}でよく{使|つか}われます。'),
  ch('q3', 'detail', 'Vem är Kenjis svägerska?', ['Lena', 'Sara', 'Saras moster', 'Saras farmor'],
     'Saras bror Per är hans svåger, och Pers fru Lena är hans svägerska.', 'サラの{兄弟|きょうだい}ペールの{妻|つま}レーナが、ケンジの{義理|ぎり}の{姉妹|しまい}です。'),
  tf('q4', 'inference', 'Lena förstår hur det är att komma in i en ny släkt.', True,
     'Lena är också ingift i släkten, så hon förstår hur Kenji känner sig.', 'レーナも{結婚|けっこん}してこの{一族|いちぞく}に{入|はい}ったので、ケンジの{気持|きも}ちがわかります。'),
  ch('q5', 'usage', 'Vad menar pappa med att Sara tar efter sin farmor?', ['Hon är lik sin farmor', 'Hon bor hos sin farmor', 'Hon har ärvt farmors hus', 'Hon heter som sin farmor'],
     '– Du tar efter din farmor, säger han.', 'サラがおばあさんに{似|に}ているという{意味|いみ}です。'),
 ])
conv = ('Ni pratar om släkt, både genom blod och genom äktenskap.',
 ['Har din släkt släktträffar? Hur ofta?', 'Varifrån härstammar din släkt?',
  'Vem i familjen tar du efter?', 'Hur är det att vara ingift i en ny familj?'])
v2(189, 'slakt-genom-blod-och-giftermal', 'Släkt genom blod och giftermål', '{血縁|けつえん}と{結婚|けっこん}による{親戚|しんせき}',
   'Lär dig prata om varifrån din släkt kommer och förklara hur du är släkt med någon, genom födsel eller genom äktenskap.',
   '{自分|じぶん}の{一族|いちぞく}がどこの{出身|しゅっしん}かを{話|はな}し、{生|う}まれや{結婚|けっこん}によって{誰|だれ}とどういう{親戚関係|しんせきかんけい}にあるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['familj', 'släkt'])

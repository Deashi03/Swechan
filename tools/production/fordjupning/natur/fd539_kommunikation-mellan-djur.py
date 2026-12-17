import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Språk utan ord', [
 'Djur har inget språk med ord, men de kommunicerar hela tiden. De använder ljud, rörelser, färger och lukter för att visa vad de vill och hur de mår. Mycket av det är instinkt, alltså sådant som djuret gör utan att ha lärt sig det. En valp som aldrig har träffat en annan hund vet ändå hur den ska visa att den vill leka.',
 'Hunden är ett bra exempel, eftersom den har ärvt mycket av sitt språk från vargen. En hund som viftar på svansen är ofta glad, men man måste se på hela kroppen. En hund som morrar och visar tänderna säger tydligt: kom inte närmare. Om hunden reser ragg, står håren på ryggen upp, och den ser större och farligare ut.',
 'Lika viktigt är att kunna visa underkastelse. En hund som lägger sig på rygg eller håller svansen mellan benen visar att den ger sig och inte vill slåss. På så sätt kan djur i en grupp lösa konflikter utan att någon blir skadad.',
 'Vargar ylar för att hålla kontakten med flocken, ibland över flera kilometer. När de ylar, visar de också andra vargar att området redan är upptaget. Både vargar och hundar markerar sitt revir med urin. Lukten berättar för andra vem som har varit där och när.',
 'Katten har sina egna signaler. När en katt spinner, är den oftast lugn och nöjd, till exempel när den ligger i någons knä. Men forskarna har sett att katter också kan spinna när de har ont eller är rädda. Kanske hjälper ljudet katten att lugna sig själv.'],
 [ch('q1', 'usage', 'Vad är en instinkt?', ['Något som ett djur gör utan att ha lärt sig det', 'Ett ljud som vargar gör', 'Ett sätt att markera revir', 'Något som ett djur lär sig av människor'],
     'Mycket av det är instinkt, alltså sådant som djuret gör utan att ha lärt sig det.', '{本能|ほんのう}とは、{動物|どうぶつ}が{習|なら}わなくてもすることです。'),
  tf('q2', 'detail', 'En hund som morrar och visar tänderna vill att man kommer närmare.', False,
     'En hund som morrar och visar tänderna säger tydligt: kom inte närmare.', 'うなって{歯|は}を{見|み}せる{犬|いぬ}は、「{近|ちか}づくな」とはっきり{言|い}っています。'),
  ch('q3', 'detail', 'Hur kan en hund visa underkastelse?', ['Den lägger sig på rygg', 'Den reser ragg', 'Den visar tänderna', 'Den morrar högt'],
     'En hund som lägger sig på rygg eller håller svansen mellan benen visar att den ger sig och inte vill slåss.', 'あおむけになったり、しっぽを{足|あし}の{間|あいだ}に{入|い}れたりする{犬|いぬ}は、{降参|こうさん}して{争|あらそ}いたくないことを{示|しめ}しています。'),
  tf('q4', 'detail', 'Vargar ylar bland annat för att hålla kontakten med flocken.', True,
     'Vargar ylar för att hålla kontakten med flocken, ibland över flera kilometer.', 'オオカミは、ときには{何|なん}キロメートルも{離|はな}れた{群|む}れの{仲間|なかま}と{連絡|れんらく}をとるために{遠吠|とおぼ}えをします。'),
  ch('q5', 'inference', 'Vad kan det betyda när en katt spinner?', ['Den kan vara nöjd, men också ha ont', 'Den vill alltid ha mat', 'Den är alltid arg', 'Den markerar sitt revir'],
     'Men forskarna har sett att katter också kan spinna när de har ont eller är rädda.', 'ネコは{痛|いた}いときや{怖|こわ}いときにも、のどを{鳴|な}らすことがあると{研究者|けんきゅうしゃ}は{気|き}づきました。')])
conv = ('Ni pratar om hur djur visar vad de känner och vill.',
 ['Har du haft ett husdjur? Hur visade det att det var glatt eller argt?', 'Vilka signaler från djur tycker du är lättast att förstå?',
  'Låter djur likadant på japanska och svenska? Vad säger en hund på japanska?', 'Tror du att människor har instinkter också? Ge ett exempel.'])
fd(539, 'kommunikation-mellan-djur', 'Kommunikation mellan djur', '{動物|どうぶつ}のコミュニケーション',
   'Lär dig beskriva hur djur kommunicerar med ljud, kroppsspråk och lukt, och tolka vanliga signaler från hundar, vargar och katter.',
   '{動物|どうぶつ}が{声|こえ}や{体|からだ}の{動|うご}き、においでどのようにコミュニケーションをとるかを{説明|せつめい}し、{犬|いぬ}やオオカミ、ネコのよくあるサインを{読|よ}み{取|と}れるようになります。',
   'B2', reading, conv, tags=['biologi', 'djur'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Nytt i badrummet', [
 'Per och Maria har flyttat till ett radhus i Lund. Badrummet är fint, men det saknas mycket. Deras gamla handdukar är tunna och har små hål. – Vi behöver nya saker till badrummet, säger Maria.',
 'På lördagen går de till en stor affär. Maria väljer fyra badhanddukar och fyra tvättlappar i samma färg. Alla är av tjock och mjuk frotté. Per vill också ha ett stort badlakan till sommaren, när de ska bada vid havet.',
 'På golvet framför badkaret ska det ligga en grå badrumsmatta. I badkaret lägger de en halkmatta. – Golvet i badkaret blir så halt när det är vått, säger Per. Jag vill inte ramla.',
 'Maria vill gärna ha en badrock att ta på sig när hon har badat, men de är dyra i affären. I stället går de till en butik i närheten som säljer saker secondhand. Där hittar hon en vit badrock som nästan ser ny ut.',
 'Per hittar en vintage morgonrock från sjuttiotalet, med stora bruna och orangea ränder. Maria skrattar. – Den är ful, säger hon. – Nej, den är snygg, svarar Per. Och den är varm att ha på sig på morgonen.'],
 [ch('q1', 'detail', 'Varför behöver Per och Maria nya handdukar?', ['De gamla är tunna och har hål.', 'De har inga handdukar alls.', 'De vill ha en annan färg.', 'De gamla är för stora.'],
     'Deras gamla handdukar är tunna och har små hål.', '{古|ふる}いタオルが{薄|うす}くて{小|ちい}さな{穴|あな}があいているからです。'),
  ch('q2', 'usage', 'Vad ska Per ha badlakanet till?', ['Till att bada vid havet', 'Till att tvätta ansiktet', 'Till att ha på golvet', 'Till att ha på sig på morgonen'],
     'Per vill också ha ett stort badlakan till sommaren, när de ska bada vid havet.', '「badlakan」はとても{大|おお}きなタオルで、{海|うみ}で{泳|およ}ぐときに{使|つか}います。'),
  tf('q3', 'inference', 'Halkmattan ska göra att Per inte ramlar i badkaret.', True,
     '– Golvet i badkaret blir så halt när det är vått, säger Per.', '{滑|すべ}り{止|ど}めマットは、ぬれた{浴槽|よくそう}で{滑|すべ}らないためのものです。'),
  tf('q4', 'detail', 'Maria köper en ny badrock i den stora affären.', False,
     'I stället går de till en butik i närheten som säljer saker secondhand.', 'お{店|みせ}のバスローブは{高|たか}かったので、{古着屋|ふるぎや}で{買|か}いました。'),
  ch('q5', 'usage', 'Vad menar texten med att morgonrocken är vintage?', ['Den är gammal men av god kvalitet.', 'Den är helt ny.', 'Den är mycket billig.', 'Den är trasig.'],
     'Per hittar en vintage morgonrock från sjuttiotalet, med stora bruna och orangea ränder.', '「vintage」は、{古|ふる}いけれど{質|しつ}がよく、{別|べつ}の{時代|じだい}のものという{意味|いみ}です。')])
conv = ('Ni pratar om handdukar och kläder hemma.',
 ['Vilka färger har dina handdukar?', 'Har du en badrock eller en morgonrock? När har du den på dig?',
  'Brukar du köpa saker secondhand?', 'Vad finns det i ett badrum i Japan som ofta saknas i Sverige?'])
v4(28, 'handdukar-och-badrumstextil', 'Handdukar och badrumstextil', 'タオルと{浴室|よくしつ}のファブリック',
   'Lär dig välja handdukar, mattor och rockar till badrummet och prata om att köpa saker secondhand.',
   '{浴室|よくしつ}のタオルやマット、ローブを{選|えら}び、{中古品|ちゅうこひん}を{買|か}うことについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'badrum', 'textil'])

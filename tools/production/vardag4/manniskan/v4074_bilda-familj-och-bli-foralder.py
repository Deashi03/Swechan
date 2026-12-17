import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Den långa vägen till Elsa', [
 'När Maja var tjugofem reste hon runt i världen och bytte jobb varje år. Hon hade ingen lust att stadga sig. Men när hon var trettio träffade hon Kenji på en kurs i Malmö. Efter ett år visste hon att han var hennes livskamrat.',
 'De flyttade ihop och började prata om att bilda familj. Båda ville skaffa barn. Men åren gick, och inget hände. Majas barnlängtan blev starkare för varje månad, och det gjorde ont när vänner berättade att de väntade barn.',
 'Till slut gick de till en läkare. – Barnlöshet är vanligare än många tror, sa läkaren. Ungefär vart tionde par har svårt att få barn. Hon föreslog provrörsbefruktning, och de fick hjälp av vården.',
 'Det tog två försök. Ett år senare föddes deras dotter Elsa. Den första tiden som nyblivna föräldrar var både underbar och svår. De sov lite och visste inte alltid vad de skulle göra när Elsa grät.',
 '– Ingen säger hur mycket arbete föräldraskap är, säger Kenji och skrattar. Nu är Elsa två år. Familjelivet är fullt av blöjor, sånger och tidiga morgnar. – Men jag skulle inte vilja ha det på något annat sätt, säger Maja.'],
 [ch('q1', 'detail', 'Var träffade Maja Kenji?', ['På en kurs i Malmö', 'På en resa', 'På jobbet', 'Hos en läkare'],
     'Men när hon var trettio träffade hon Kenji på en kurs i Malmö.', 'マヤはマルメの{講座|こうざ}でケンジと{出会|であ}いました。'),
  ch('q2', 'usage', 'Vad betyder det att Maja inte ville stadga sig när hon var tjugofem?', ['Hon ville inte leva ett lugnt liv med fast partner och jobb.', 'Hon ville inte resa.', 'Hon ville inte studera.', 'Hon ville inte bo i Sverige.'],
     'Hon hade ingen lust att stadga sig.', '「stadga sig」は、パートナー・{住|す}まい・{仕事|しごと}を{決|き}めて{落|お}ち{着|つ}いた{生活|せいかつ}を{始|はじ}めることです。'),
  tf('q3', 'detail', 'Maja och Kenji fick barn direkt när de ville.', False,
     'Men åren gick, och inget hände.', '{何年|なんねん}たっても{子|こ}どもはできませんでした。'),
  tf('q4', 'inference', 'Provrörsbefruktningen hjälpte Maja och Kenji.', True,
     'Ett år senare föddes deras dotter Elsa.', '{体外受精|たいがいじゅせい}のあと、{娘|むすめ}のエルサが{生|う}まれました。'),
  ch('q5', 'inference', 'Hur trivs Maja med familjelivet?', ['Hon tycker om det trots allt arbete.', 'Hon vill resa igen.', 'Hon tycker att det är tråkigt.', 'Hon vill inte ha fler barn.'],
     '– Men jag skulle inte vilja ha det på något annat sätt, säger Maja.', '{大変|たいへん}でも、ほかの{生活|せいかつ}はしたくないと{言|い}っているので、{満足|まんぞく}しています。')],
)
conv = ('Ni pratar om att bilda familj och om föräldraskap.',
 ['När tycker du att man är redo att stadga sig?', 'Vad tror du är svårast för nyblivna föräldrar?',
  'Varför tror du att många väntar längre med att skaffa barn i dag?', 'Hur ser familjelivet ut i Sverige jämfört med i Japan?'])
v4(74, 'bilda-familj-och-bli-foralder', 'Bilda familj', '{家庭|かてい}を{築|きず}く',
   'Lär dig prata om att träffa en partner, vilja ha barn och bli förälder, och förstå hur vården kan hjälpa par som har svårt att få barn.',
   'パートナーとの{出会|であ}い、{子|こ}どもがほしい{気持|きも}ち、{親|おや}になることについて{話|はな}し、{子|こ}どもができにくいカップルを{医療|いりょう}がどう{助|たす}けるかが{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'familj', 'relationer'],
   factSources=[('Ungefär vart tionde par i Sverige har svårt att få barn.', '1177: Ofrivillig barnlöshet', 'årligen')])

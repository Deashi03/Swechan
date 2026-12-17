import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *

fix('s.huvudspråk.1', explanation={
    'sv': 'Ett huvudspråk är det språk som alla kan använda i samhället, i skolan och hos myndigheterna. Andra språk kan finnas bredvid, som minoritetsspråk och de språk som människor har tagit med sig från andra länder. Ett modersmål är det första språk som en person lär sig; ett huvudspråk gäller ett helt land eller en hel grupp.',
    'ja': '{主要言語|しゅようげんご}とは、{社会|しゃかい}や{学校|がっこう}、{役所|やくしょ}で{誰|だれ}もが{使|つか}える{言語|げんご}です。そのそばに、{少数言語|しょうすうげんご}や、{人々|ひとびと}がほかの{国|くに}から{持|も}ってきた{言語|げんご}が{存在|そんざい}することもあります。「modersmål（{母語|ぼご}）」はその{人|ひと}が{最初|さいしょ}に{身|み}につけた{言語|げんご}ですが、{主要言語|しゅようげんご}は{国|くに}や{集団|しゅうだん}{全体|ぜんたい}にかかわるものです。'})

reading = ('Hen, nyord och multietnolekt', [
 'Kenji läser kultursidan i tidningen. Där finns en krönika om språkförändring. Skribenten menar att svenskan förändras snabbare än någonsin, bland annat på grund av sociala medier.',
 'Varje år publicerar Språkrådet och Språktidningen en nyordslista. Där finns nyord från politik, teknik och vardag. Nya ord kommer också från lagar. När olaga integritetsintrång blev ett brott 2018 lärde sig många ett nytt och långt ord, eftersom tidningarna skrev om det när någon hade spridit privata bilder på nätet. Vissa nyord är slang som bara unga använder, och de försvinner snart. Andra blir en del av standardsvenskan.',
 'Ett exempel är pronomenet hen. Det är könsneutralt och används om en person när man inte vet eller inte vill säga om det är en man eller en kvinna. Hen kom med i Svenska Akademiens ordlista 2015. I början var många kritiska, men i dag är ordet vanligt.',
 'I flerspråkiga förorter har ett nytt sätt att prata vuxit fram, som forskare kallar multietnolekt. Det har ord från flera andra språk. Enligt forskarna är det inte dålig svenska, utan en egen variant med egna regler.',
 'Vissa tycker att anglicismer och emojier leder till språkförfall. Andra menar att språkriktighet är viktigt men att förändring är naturlig. Språklagen från 2009 säger att svenska är huvudspråket i Sverige och att fem andra språk är nationella minoritetsspråk. Den som har ett minoritetsspråk som modersmål har rätt att lära sig och använda det. – Äldre klagar på ungdomarnas språk i Japan också, tänker Kenji, och skickar en emoji till en vän.',
 ], [
  ch('q1', 'detail', 'Vad handlar krönikan om?', ['Språkförändring', 'Svensk mat', 'Nya böcker', 'Väder och klimat'],
     'Där finns en krönika om språkförändring.', '{言語変化|げんごへんか}についてのコラムです。'),
  ch('q2', 'detail', 'Vad publicerar Språkrådet och Språktidningen varje år?', ['En nyordslista', 'En ny ordbok', 'En lista över dialekter', 'En stavningsreform'],
     'Varje år publicerar Språkrådet och Språktidningen en nyordslista.', '{毎年|まいとし}{新語|しんご}リストを{発表|はっぴょう}します。'),
  ch('q3', 'usage', 'Vad betyder det att hen är könsneutralt?', ['Ordet visar inte om personen är man eller kvinna', 'Ordet används bara om barn', 'Ordet är ett lånord från engelskan', 'Ordet är slang'],
     'Det är könsneutralt och används om en person när man inte vet eller inte vill säga om det är en man eller en kvinna.', '{男性|だんせい}か{女性|じょせい}かを{示|しめ}さないという{意味|いみ}です。'),
  tf('q4', 'detail', 'Enligt forskarna är multietnolekt dålig svenska.', False,
     'Enligt forskarna är det inte dålig svenska, utan en egen variant med egna regler.', '{研究者|けんきゅうしゃ}によると、{下手|へた}なスウェーデン{語|ご}ではありません。'),
  ch('q5', 'inference', 'Vad tänker Kenji troligen om klagomålen på språkförfall?', ['Att äldre klagar på ungas språk i många länder', 'Att svenskan håller på att försvinna', 'Att man inte ska använda emojier', 'Att japanskan aldrig förändras'],
     '– Äldre klagar på ungdomarnas språk i Japan också, tänker Kenji, och skickar en emoji till en vän.', '{日本|にほん}でも{年配|ねんぱい}の{人|ひと}は{若者|わかもの}の{言葉|ことば}に{文句|もんく}を{言|い}う、とケンジは{考|かんが}えています。つまり、どこの{国|くに}にもあることだと{思|おも}っているのでしょう。'),
 ])
conv = ('Ni pratar om hur språk förändras i dag.',
 ['Vilka nya ord har du lärt dig på svenska det senaste året?', 'Använder du hen? Finns det något liknande i japanskan?', 'Tycker du att anglicismer och emojier är ett problem?', 'Hur viktig är språkriktighet för dig när du skriver?'])

fd(66, 'spraklig-forandring-i-nutid', 'Språklig förändring i nutid', '{現代|げんだい}の{言語変化|げんごへんか}',
   'Hur svenskan förändras i dag genom nyord, sociala medier och nya sätt att prata, och hur man diskuterar språkriktighet, könsneutrala ord och språklagen.',
   'ソーシャルメディア、{新語|しんご}、{新|あたら}しい{話|はな}し{方|かた}によって、{今|いま}スウェーデン{語|ご}がどう{変|か}わっているか、そして{言葉|ことば}の{正|ただ}しさ、{性別|せいべつ}に{中立|ちゅうりつ}な{言葉|ことば}、{言語法|げんごほう}について{議論|ぎろん}する{方法|ほうほう}を{学|まな}びます。',
   'B2', reading, conv, tags=['språk', 'språkförändring'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Att flytta till Sverige', [
 'Människor flyttar mellan länder av många skäl. Några söker ett nytt arbete, andra vill studera eller bo nära sin familj. Några måste fly från krig eller förföljelse. I Sverige är det Migrationsverket som prövar de flesta ansökningar från personer som vill bo här.',
 'Den som har flytt kan söka asyl, alltså skydd i ett annat land. Medan personen väntar på svar kallas hen asylsökande. Under den tiden får hen stanna i landet. Om Migrationsverket bedömer att personen behöver skydd, får hen asyl och uppehållstillstånd.',
 'En annan väg är anhöriginvandring. Då flyttar man hit för att en make, maka, sambo eller förälder redan bor i Sverige. Man söker uppehållstillstånd på grund av anknytning till den personen. Ofta finns det ett försörjningskrav. Det betyder att personen i Sverige ska ha en inkomst och en bostad som räcker för familjen.',
 'Den som har fått ett jobb i Sverige kan i stället söka arbetstillstånd. Det gäller personer som inte är medborgare i ett land inom EU. Arbetsgivaren måste då erbjuda en lön och villkor som är lika bra som för andra i samma yrke.',
 'För alla ansökningar finns en handläggningstid, den tid det tar innan beslutet kommer. Den kan vara några veckor eller mer än ett år. Svaret kan också bli ett avslag. Ett avslag ska vara motiverat, och man kan överklaga det till domstol.',
 'Flytten går inte alltid åt ett håll. En del som har bott i Sverige länge väljer att återvandra till landet där de är födda. Under 1800-talet var det tvärtom: då flyttade många svenskar till Amerika, och en del av dem kom senare tillbaka.'],
 [ch('q1', 'detail', 'Vad kallas en person som väntar på svar på sin ansökan om asyl?', ['Asylsökande', 'Anhörig', 'Medborgare', 'Arbetsgivare'],
     'Medan personen väntar på svar kallas hen asylsökande.', '{返事|へんじ}を{待|ま}っている{間|あいだ}、その{人|ひと}は「asylsökande（{難民申請者|なんみんしんせいしゃ}）」と{呼|よ}ばれます。'),
  tf('q2', 'detail', 'Ett avslag går inte att överklaga.', False,
     'Ett avslag ska vara motiverat, och man kan överklaga det till domstol.', '{却下|きゃっか}には{理由|りゆう}が{必要|ひつよう}で、{裁判所|さいばんしょ}に{不服|ふふく}を{申|もう}し{立|た}てることができます。'),
  ch('q3', 'usage', 'Yuki vill flytta till sin man i Sverige. Vad söker hon uppehållstillstånd på grund av?', ['Anknytning', 'Asyl', 'Arbetstillstånd', 'Handläggningstid'],
     'Man söker uppehållstillstånd på grund av anknytning till den personen.', 'その{人|ひと}との{結|むす}びつき（anknytning）を{理由|りゆう}に{在留許可|ざいりゅうきょか}を{申請|しんせい}します。'),
  tf('q4', 'inference', 'En person i Sverige med låg inkomst och en liten bostad kan ha svårt att få hit sin familj.', True,
     'Det betyder att personen i Sverige ska ha en inkomst och en bostad som räcker för familjen.', 'スウェーデンにいる{人|ひと}には、{家族|かぞく}に{足|た}りる{収入|しゅうにゅう}と{住|す}まいが{必要|ひつよう}です。それが{足|た}りないと、{家族|かぞく}を{呼|よ}び{寄|よ}せるのは{難|むずか}しくなります。'),
  ch('q5', 'inference', 'Vad visar texten om 1800-talet?', ['Att svenskar själva flyttade ut i stort antal', 'Att få människor flyttade då', 'Att alla som flyttade stannade i Amerika', 'Att Sverige tog emot många asylsökande'],
     'Under 1800-talet var det tvärtom: då flyttade många svenskar till Amerika, och en del av dem kom senare tillbaka.', '1800{年代|ねんだい}には{逆|ぎゃく}に、{多|おお}くのスウェーデン{人|じん}がアメリカへ{移住|いじゅう}し、その{一部|いちぶ}はのちに{戻|もど}ってきました。')])
conv = ('Ni pratar om att flytta till ett annat land.',
 ['Vilka skäl att flytta till ett annat land tycker du är vanligast?', 'Hur fungerar det att få arbetstillstånd i Japan, jämfört med i Sverige?',
  'Är det rimligt med ett försörjningskrav vid anhöriginvandring? Varför eller varför inte?', 'Skulle du vilja återvandra en dag, eller bo kvar i ett nytt land?'])
fd(139, 'invandring-och-utvandring', 'Invandring och utvandring', '{移民|いみん}の{受|う}け{入|い}れと{国外移住|こくがいいじゅう}',
   'Lär dig förstå hur man kan få stanna i Sverige, vad som händer med en ansökan hos Migrationsverket och hur flyttar mellan länder har sett ut.',
   'スウェーデンに{滞在|たいざい}する{方法|ほうほう}、{移民庁|いみんちょう}での{申請|しんせい}の{流|なが}れ、そして{国|くに}と{国|くに}の{間|あいだ}の{移住|いじゅう}の{歴史|れきし}を{理解|りかい}できるようになります。',
   'B2', reading, conv, tags=['samhälle', 'migration'])

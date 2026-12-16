import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Från brännvin till rekordåren', [
 'I början av 1800-talet var brännvin en del av vardagen i Sverige. Bönderna fick göra sitt eget brännvin av säd och potatis. Denna husbehovsbränning gjorde att många drack mycket, och säd som kunde ha blivit mat gick till alkohol. År 1855 blev husbehovsbränningen förbjuden, och staten började styra försäljningen av brännvin hårdare.',
 'Politiken förändrades också. Riksdagen var fortfarande en ståndsriksdag med fyra stånd. Genom representationsreformen år 1866 försvann stånden, och Sverige fick en tvåkammarriksdag. Första kammaren valdes inte direkt av folket, och bara män med pengar eller egendom fick rösta till andra kammaren. Det dröjde ända till 1921 innan alla vuxna kvinnor och män fick rösta. Tvåkammarriksdagen fanns kvar till 1970.',
 'Under andra världskriget var Sverige neutralt, men grannländerna Danmark och Norge var ockuperade av Tyskland från 1940 till 1945. Ockupationen gjorde att människorna i Norge och Danmark förlorade sin frihet. Sverige klarade sig utan krig, och fabrikerna var hela när freden kom.',
 'Under efterkrigstiden byggde Sverige vidare på idén om folkhemmet. Ordet kommer från ett tal av Per Albin Hansson år 1928: samhället skulle vara som ett gott hem där alla hjälper varandra. Åren från ungefär 1950 till början av 1970-talet kallas rekordåren. Ekonomin växte snabbt, och nästan alla hade arbete.',
 'Fabrikerna behövde fler arbetare än det fanns i landet. Därför var arbetskraftsinvandringen stor, till exempel från Finland, Italien och Jugoslavien. De nordiska länderna började också samarbeta mer. Nordiska rådet bildades år 1952, och snart kunde man resa, bo och arbeta i ett annat nordiskt land utan pass eller arbetstillstånd.',
 ], [
  ch('q1', 'detail', 'Vad hände med husbehovsbränningen år 1855?', ['Den blev förbjuden', 'Den blev tillåten', 'Den flyttade till fabrikerna', 'Den började i städerna'],
     'År 1855 blev husbehovsbränningen förbjuden, och staten började styra försäljningen av brännvin hårdare.', '1855{年|ねん}に{自家用|じかよう}の{酒造|しゅぞう}は{禁止|きんし}されました。', correct=1),
  ch('q2', 'detail', 'Vad fick Sverige genom representationsreformen?', ['En tvåkammarriksdag', 'Rösträtt för alla', 'En ny kung', 'En ståndsriksdag'],
     'Genom representationsreformen år 1866 försvann stånden, och Sverige fick en tvåkammarriksdag.', '1866{年|ねん}の{議会改革|ぎかいかいかく}で、スウェーデンは{二院制|にいんせい}の{議会|ぎかい}になりました。', correct=3),
  tf('q3', 'inference', 'Efter representationsreformen fick alla vuxna i Sverige rösta.', False,
     'Det dröjde ända till 1921 innan alla vuxna kvinnor och män fick rösta.', 'すべての{大人|おとな}が{投票|とうひょう}できるようになったのは1921{年|ねん}でした。'),
  ch('q4', 'usage', 'Vad menade Per Albin Hansson med folkhemmet?', ['Ett samhälle där alla hjälper varandra', 'Ett hus för fattiga', 'En stor fabrik', 'En ny riksdag'],
     'Ordet kommer från ett tal av Per Albin Hansson år 1928: samhället skulle vara som ett gott hem där alla hjälper varandra.', '{社会|しゃかい}はみんなが{助|たす}け{合|あ}う、よい{家|いえ}のようであるべきだという{意味|いみ}です。', correct=0),
  tf('q5', 'inference', 'Under rekordåren fanns det mer arbete än arbetare i Sverige.', True,
     'Fabrikerna behövde fler arbetare än det fanns i landet.', '{工場|こうじょう}は{国内|こくない}にいるより{多|おお}くの{労働者|ろうどうしゃ}を{必要|ひつよう}としていました。'),
 ])
conv = ('Ni pratar om hur Sverige förändrades från 1800-talet till rekordåren.',
 ['Varför tror du att staten ville stoppa husbehovsbränningen?', 'Vilka fördelar och nackdelar har en riksdag med två kammare?', 'Finns det en tid i ditt lands historia som liknar rekordåren?', 'Vad tror du att arbetskraftsinvandrarna tyckte om livet i Sverige?'])
fd(168, 'fran-standsriksdag-till-folkhem', 'Från ståndsriksdag till folkhem', '{身分制議会|みぶんせいぎかい}から「{国民|こくみん}の{家|いえ}」へ',
   'Lär dig hur Sverige förändrades från 1800-talet till åren efter andra världskriget. Du kan förklara hur riksdagen fick nya former, varför staten ville minska drickandet och varför landet behövde arbetare från andra länder.',
   '1800{年代|ねんだい}から{第二次世界大戦|だいにじせかいたいせん}の{後|あと}まで、スウェーデンがどう{変|か}わったかを{学|まな}びます。{議会|ぎかい}が{新|あたら}しい{形|かたち}になったこと、{国|くに}がお{酒|さけ}を{減|へ}らそうとした{理由|りゆう}、そして{外国|がいこく}から{労働者|ろうどうしゃ}が{必要|ひつよう}だった{理由|りゆう}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['historia', 'Norden', 'politik'])

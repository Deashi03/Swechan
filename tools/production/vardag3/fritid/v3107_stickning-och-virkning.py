import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ull.1', examples=[{'sv': 'Mössan är av ull och värmer bra även när den är våt.', 'ja': 'この{帽子|ぼうし}はウールでできていて、ぬれていても{暖|あたた}かいです。'}])
fix('s.rundsticka.1', defSv='Två korta stickor som sitter ihop med en mjuk tråd av plast. Med den stickar man runt, till exempel en mössa.',
    defJa='{柔|やわ}らかいプラスチックのひもでつながった{二本|にほん}の{短|みじか}い{棒針|ぼうばり}。これを{使|つか}うと、たとえば{帽子|ぼうし}を{輪|わ}に{編|あ}めます。')

reading = ('Kenjis första halsduk', [
 'Kenji har börjat på en stickkurs hos ett studieförbund. Varje tisdag träffas åtta personer och stickar tillsammans. Kenji har köpt ett par stickor och två nystan garn av mjuk ull.',
 'Första kvällen visar läraren Ingrid hur man lägger upp maskor. Kenji gör en ögla på garnet och fortsätter tills han har trettio maskor på stickan. Sedan stickar han sitt första varv. Det går långsamt.',
 'Efter en vecka ser han ett hål mitt i stickningen. Han har tappat en maska. – Det gör ingenting, säger Ingrid. Repa upp två varv och sticka dem en gång till. Alla får repa upp ibland.',
 'Bredvid Kenji sitter Karin. Hon stickar inte, hon virkar. Med en virknål gör hon först en rad luftmaskor och sedan små mormorsrutor i många färger. – Det ska bli en filt, säger hon. Nästa termin vill Kenji prova en rundsticka och sticka en mössa.',
 'Kenjis mormor i Japan satt alltid med ett handarbete, men själv har han aldrig provat förut. Efter fem veckor är halsduken lång nog. Kenji maskar av och klipper av garnet. Halsduken är lite sned, men han har gjort den själv.',
 ], [
 ch('q1', 'detail', 'Vad lär sig Kenji första kvällen?', ['Att lägga upp maskor', 'Att virka en filt', 'Att sticka en mössa', 'Att maska av'],
    'Första kvällen visar läraren Ingrid hur man lägger upp maskor.', '{最初|さいしょ}の{夜|よる}、イングリッド{先生|せんせい}が{作|つく}り{目|め}のしかたを{見|み}せます。'),
 ch('q2', 'cause', 'Varför blir det ett hål i stickningen?', ['Kenji har tappat en maska', 'Garnet är för tunt', 'Stickorna är för korta', 'Karin har klippt i den'],
    'Han har tappat en maska.', 'ケンジが{編|あ}み{目|め}を{一|ひと}つ{落|お}としたからです。'),
 ch('q3', 'usage', 'Vad gör man när man repar upp?', ['Man drar i garnet så att maskorna försvinner', 'Man lägger upp nya maskor', 'Man syr ihop två delar', 'Man byter till tjockare stickor'],
    'Repa upp två varv och sticka dem en gång till.', '「repa upp」は、{毛糸|けいと}を{引|ひ}いて{編|あ}み{目|め}をほどくことです。'),
 tf('q4', 'detail', 'Karin använder en virknål.', True,
    'Med en virknål gör hon först en rad luftmaskor och sedan små mormorsrutor i många färger.', 'カリンはかぎ{針|ばり}で{編|あ}んでいます。'),
 tf('q5', 'inference', 'Kenji har stickat mycket tidigare i Japan.', False,
    'Kenjis mormor i Japan satt alltid med ett handarbete, men själv har han aldrig provat förut.', '{手芸|しゅげい}をしていたのは{祖母|そぼ}で、ケンジ{自身|じしん}は{初|はじ}めてです。'),
 ])
conv = ('Ni pratar om att sticka och virka.',
 ['Har du provat att sticka eller virka? Hur gick det?', 'Vad skulle du vilja sticka: en halsduk, en mössa eller ett par vantar?', 'Är handarbete vanligt bland unga i Japan?', 'Vad gör du när något blir fel: börjar du om eller fortsätter du?'])
v3(107, 'stickning-och-virkning', 'Stickning och virkning', '{棒針|ぼうばり}{編|あ}みとかぎ{針|ばり}{編|あ}み',
   'Du lär dig att tala om stickning och virkning som hobby: vilka redskap och vilket material man behöver, hur man börjar och avslutar ett arbete och vad man gör när något har blivit fel.',
   '{趣味|しゅみ}としての{棒針|ぼうばり}{編|あ}みとかぎ{針|ばり}{編|あ}みについて{話|はな}せるようになります。{必要|ひつよう}な{道具|どうぐ}と{材料|ざいりょう}、{編|あ}み{始|はじ}めと{編|あ}み{終|お}わりのしかた、{間違|まちが}えたときにどうするかを{学|まな}びます。',
   'B1', reading, conv, tags=['hobby', 'hantverk', 'textil'])

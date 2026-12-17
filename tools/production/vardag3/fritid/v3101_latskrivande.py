import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.ackordföljd.1', defSv='Den ordning som grupper av toner kommer i när man spelar en låt, till exempel på piano.',
    defJa='{曲|きょく}を{演奏|えんそう}するとき、いっしょに{鳴|な}らす{音|おと}のまとまり（コード）が{出|で}てくる{順番|じゅんばん}。たとえばピアノで。',
    explanation={'sv': 'I en ackordföljd spelar man flera toner samtidigt och byter sedan till nästa grupp, till exempel C, G, A och F. Med bara fyra sådana grupper i rätt ordning går det att spela hundratals kända låtar. Melodin är det man sjunger ovanpå.',
 'ja': 'コード{進行|しんこう}では、いくつかの{音|おと}を{同時|どうじ}に{鳴|な}らし、それから{次|つぎ}のまとまりに{移|うつ}ります。たとえばC、G、A、Fです。このような{四|よっ}つのまとまりを{正|ただ}しい{順番|じゅんばん}で{弾|ひ}くだけで、{何百|なんびゃく}もの{有名|ゆうめい}な{曲|きょく}が{弾|ひ}けます。メロディーはその{上|うえ}で{歌|うた}う{部分|ぶぶん}です。'})

reading = ('En låt för två', [
 'Yuki har alltid skrivit dikter. En dag frågar Kenji om hon vill skriva en låt med honom. Han komponerar musiken och hon blir textförfattare. – Vi blir låtskrivare, säger Kenji.',
 'Inspirationen kommer på en promenad vid havet. Kenji hör en enkel slinga i huvudet och spelar in den i mobilen. Hemma gör han ett intro med piano och hittar en ackordföljd som passar.',
 'Yuki skriver låttexten. Verserna handlar om att komma till ett nytt land, och refrängen handlar om havet. Hon vill att raderna ska rimma, men det är svårt på svenska. Hon skriver många utkast.',
 'Efter två veckor får hon skrivkramp. Inga ord kommer. Kenji föreslår att de tonsätter en av hennes gamla dikter i stället. Det fungerar. Dikten blir en ny vers, och nu har låten både rim och känsla.',
 'Varje vinter visar svensk tv en stor fest med nya låtar, och flera tusen låtskrivare skickar in bidrag. De bästa låtarna hamnar ofta högt på topplistan efteråt. Yuki och Kenji skickar också in sin låt. – Det spelar ingen roll om vi inte kommer med, säger Yuki. Vi har skrivit en låt tillsammans, och den är vår. Samma kväll lägger hon låten först på sin spellista.',
 ], [
 ch('q1', 'detail', 'Vad gör Yuki i samarbetet?', ['Hon skriver texten', 'Hon spelar piano', 'Hon producerar låten', 'Hon sjunger i en kör'],
    'Han komponerar musiken och hon blir textförfattare.', 'ユキは{歌詞|かし}を{書|か}きます。'),
 ch('q2', 'detail', 'Var får Kenji inspiration?', ['På en promenad vid havet', 'I replokalen', 'På en konsert', 'I skolan'],
    'Inspirationen kommer på en promenad vid havet.', '{海|うみ}のそばを{散歩|さんぽ}しているときです。'),
 ch('q3', 'usage', 'Vad betyder det att Yuki får skrivkramp?', ['Hon kan inte komma på några ord', 'Hon skriver mycket snabbt', 'Hon har ont i benet', 'Hon slutar tycka om musik'],
    'Efter två veckor får hon skrivkramp. Inga ord kommer.', '{言葉|ことば}が{何|なに}も{思|おも}いつかなくなるという{意味|いみ}です。'),
 tf('q4', 'detail', 'Kenji och Yuki tonsätter en av Yukis gamla dikter.', True,
    'Kenji föreslår att de tonsätter en av hennes gamla dikter i stället. Det fungerar.', 'ユキの{古|ふる}い{詩|し}に{曲|きょく}をつけました。'),
 tf('q5', 'inference', 'Yuki är bara glad om låten kommer med på tv.', False,
    '– Det spelar ingen roll om vi inte kommer med, säger Yuki.', '{選|えら}ばれなくてもかまわないと{言|い}っています。'),
 ])
conv = ('Ni pratar om att skriva låtar och om var idéer kommer ifrån.',
 ['Har du skrivit en låt, en dikt eller en text någon gång?', 'Var får du dina bästa idéer?', 'Vad är viktigast i en låt för dig: melodin eller texten?', 'Vad gör du när du inte kommer på något att skriva?'])
v3(101, 'latskrivande', 'Låtskrivande', '{曲作|きょくづく}り',
   'Hur man talar om att skriva låtar: vem som gör musiken och texten, var idéerna kommer ifrån, hur en låt byggs upp och vad man gör när orden inte kommer.',
   '{曲作|きょくづく}りについて{話|はな}す{言葉|ことば}：{誰|だれ}が{曲|きょく}と{歌詞|かし}を{作|つく}るか、アイデアがどこから{来|く}るか、{曲|きょく}がどのように{組|く}み{立|た}てられるか、{言葉|ことば}が{出|で}てこないときにどうするかを{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])

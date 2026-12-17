import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Orden hade inga okända ordformer längs vägen; bara texten skrivs om.

reading = ('En debatt i kammaren', [
 'Hiroshi är på besök i Stockholm och vill se hur riksdagen arbetar. Han sätter sig högst upp i kammaren, där alla får sitta och lyssna. I dag ska kammaren debattera ett förslag om nya regler för tåg och bussar.',
 'Talmannen öppnar mötet, och den första ledamoten går upp i talarstolen. Hon kommer från ett parti som inte sitter i regeringen, och hon kritiserar regeringens förslag. Hennes anförande är sakligt, och hon använder fakta och siffror. Talartiden är kort, så hon talar snabbt.',
 'Sedan vill en ledamot från ett regeringsparti svara. Han begär ordet för en replik och säger att förslaget kommer att hjälpa många. De två byter repliker några gånger. Hiroshi märker att de är artiga mot varandra, även när de inte håller med.',
 'Efter debatten är det votering. Ledamöterna röstar genom att trycka på knappar, och resultatet syns direkt på en stor skärm. Förslaget får stöd av mer än hälften av ledamöterna.',
 'På kvällen berättar Hiroshi för sin svenska vän Emma om dagen. Emma säger att det finns fler sorters debatter. Vid en interpellation svarar en minister på en fråga från en ledamot, och sedan debatterar de. Vid en frågestund ställer ledamöterna korta frågor till flera ministrar. – Men en partiledardebatt är mest spännande, säger hon. Där möts alla partiledare.'],
 [ch('q1', 'detail', 'Vad handlar debatten om?', ['Nya regler för tåg och bussar', 'Skatterna', 'Skolan', 'Vården'],
     'I dag ska kammaren debattera ett förslag om nya regler för tåg och bussar.', '{電車|でんしゃ}とバスの{新|あたら}しい{規則|きそく}についてです。'),
  ch('q2', 'usage', 'Vad gör ledamoten från regeringspartiet när han vill svara?', ['Han begär ordet för en replik', 'Han lämnar kammaren', 'Han ställer en interpellation', 'Han håller en partiledardebatt'],
     'Han begär ordet för en replik och säger att förslaget kommer att hjälpa många.', '{反論|はんろん}のために{発言|はつげん}を{求|もと}め、その{案|あん}は{多|おお}くの{人|ひと}の{役|やく}に{立|た}つと{言|い}います。'),
  tf('q3', 'detail', 'Ledamöterna röstar genom att räcka upp handen.', False,
     'Ledamöterna röstar genom att trycka på knappar, och resultatet syns direkt på en stor skärm.', 'ボタンを{押|お}して{投票|とうひょう}し、{結果|けっか}はすぐに{大|おお}きな{画面|がめん}に{表示|ひょうじ}されます。'),
  ch('q4', 'inference', 'Varför talar den första ledamoten snabbt?', ['Talartiden är kort', 'Hon är arg', 'Hon vill gå hem', 'Talmannen talar samtidigt'],
     'Talartiden är kort, så hon talar snabbt.', '{発言時間|はつげんじかん}が{短|みじか}いので、{速|はや}く{話|はな}します。'),
  tf('q5', 'inference', 'Hiroshi tycker att ledamöterna är otrevliga mot varandra.', False,
     'Hiroshi märker att de är artiga mot varandra, även när de inte håller med.', '{意見|いけん}が{違|ちが}っても、{二人|ふたり}がお{互|たが}いに{礼儀正|れいぎただ}しいことにヒロシは{気|き}づきます。')])
conv = ('Ni pratar om politiska debatter.',
 ['Har du sett en partiledardebatt eller en annan politisk debatt? Vad tyckte du?', 'Är det bra att talartiden är kort? Varför?',
  'Hur kritiserar man någon på ett sakligt sätt?', 'Vilken fråga skulle du vilja ställa till en minister?'])
gk(210, 'en-debatt-i-kammaren', 'En debatt i kammaren', '{本会議|ほんかいぎ}での{討論|とうろん}',
   'Lär dig beskriva hur en debatt i riksdagens kammare går till, från det första talet till omröstningen, och vilka sorters debatter som finns.',
   '{国会|こっかい}の{本会議|ほんかいぎ}で{討論|とうろん}が、{最初|さいしょ}の{演説|えんぜつ}から{採決|さいけつ}までどのように{進|すす}むのか、そしてどんな{種類|しゅるい}の{討論|とうろん}があるのかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['politik', 'riksdag', 'debatt'],
   factSources=[('I riksdagen röstar ledamöterna med knappar och resultatet visas på tavlor i kammaren.', 'Riksdagen: Så går en votering till (riksdagen.se)', 'årligen')])

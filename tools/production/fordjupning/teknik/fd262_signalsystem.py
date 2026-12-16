import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.balis.1', defSv='En liten låda mitt i spåret som skickar information till tåget när det kör förbi, till exempel om signaler och hastighet.',
 defJa='{線路|せんろ}の{真|ま}ん{中|なか}に{置|お}かれた{小|ちい}さな{箱|はこ}で、{列車|れっしゃ}が{上|うえ}を{通|とお}るときに{信号|しんごう}や{速度|そくど}などの{情報|じょうほう}を{送|おく}るもの。',
 examples=[
 {'sv': 'När tåget passerar balisen får ATC:n veta att nästa signal visar stopp.', 'ja': '{列車|れっしゃ}が{地上子|ちじょうし}の{上|うえ}を{通|とお}ると、ATCは{次|つぎ}の{信号|しんごう}が{停止|ていし}だと{知|し}ります。'},
 {'sv': 'Baliserna sitter ofta två och två mitt i spåret.', 'ja': '{地上子|ちじょうし}は、{線路|せんろ}の{真|ま}ん{中|なか}に2つずつ{並|なら}んでいることがよくあります。'}],
 explanation={'sv': 'En balis är en del av ATC. Den ligger mitt i spåret och behöver ingen egen ström: när tåget kör över den, skickar den ett meddelande till datorn i tåget. Skillnaden mot en signal är att föraren inte ser balisen, det är bara tåget som läser den.',
 'ja': '「balis」はATCの{一部|いちぶ}です。{線路|せんろ}の{真|ま}ん{中|なか}にあり、{自分|じぶん}の{電源|でんげん}は{要|い}りません。{列車|れっしゃ}が{上|うえ}を{通|とお}ると、{車内|しゃない}のコンピューターにメッセージを{送|おく}ります。「signal（{信号|しんごう}）」との{違|ちが}いは、{運転士|うんてんし}には{見|み}えず、{列車|れっしゃ}だけが{読|よ}み{取|と}るということです。'})
fix('s.tyfon.2', explanation={'sv': 'På ett tåg är tyfonen det starka hornet längst fram. Föraren använder den för att varna, till exempel före en plankorsning eller när någon går nära spåret. Ordet betyder också mycket hård vind och regn i Asien, men det hör man på sammanhanget.',
 'ja': '{列車|れっしゃ}の「tyfon」は、{先頭|せんとう}にある{大|おお}きな{音|おと}の{警笛|けいてき}です。{運転士|うんてんし}は、{踏切|ふみきり}の{前|まえ}や、だれかが{線路|せんろ}の{近|ちか}くを{歩|ある}いているときなどに、{注意|ちゅうい}を{促|うなが}すために{鳴|な}らします。この{言葉|ことば}にはアジアのとても{強|つよ}い{風|かぜ}と{雨|あめ}（{台風|たいふう}）という{意味|いみ}もありますが、{文脈|ぶんみゃく}でわかります。'})
reading = ('Hur tågen håller avstånd', [
 'Ett tåg kan inte stanna lika snabbt som en bil. Ett snabbt tåg kan behöva mer än en kilometer för att stanna helt. Därför räcker det inte att föraren tittar framåt. Järnvägen har ett eget signalsystem som håller tågen på säkert avstånd från varandra.',
 'Spåret är uppdelat i blocksträckor. På varje blocksträcka får det bara finnas ett tåg i taget. När ett tåg kör in på en blocksträcka visar signalen före den en stoppsignal för nästa tåg. Först när det första tåget har lämnat blocksträckan blir signalen grön igen.',
 'Eftersom bromssträckan är så lång står det en försignal en bit före huvudsignalen. Den visar i förväg vad nästa signal kommer att visa, så att föraren hinner bromsa i god tid.',
 'Människor kan ändå göra misstag. Därför har svenska tåg ATC, ett system som hela tiden övervakar hastigheten. Mitt i spåret ligger baliser, små lådor som skickar information till tåget när det kör förbi. Om föraren får en varning måste hon kvittera den med en knapp. Om hon inte gör det, eller om tåget kör för fort mot en stoppsignal, kommer ATC att tvångsbromsa tåget.',
 'Varje tåg har ett tågnummer, så att trafikledningen kan hålla ordning på alla tåg. Föraren kan också signalera till människor utanför tåget. Före en plankorsning eller när någon går nära spåret ger föraren en signal med tyfonen, tågets starka horn.'],
 [ch('q1', 'detail', 'Hur många tåg får vara på en blocksträcka samtidigt?', ['Ett', 'Två', 'Tre', 'Hur många som helst'],
     'På varje blocksträcka får det bara finnas ett tåg i taget.', 'それぞれの{閉塞区間|へいそくくかん}には、{一度|いちど}に1{本|ぽん}の{列車|れっしゃ}しか{入|はい}れません。'),
  tf('q2', 'detail', 'Föraren ska stanna vid försignalen.', False,
     'Den visar i förväg vad nästa signal kommer att visa, så att föraren hinner bromsa i god tid.', '{遠方信号機|えんぽうしんごうき}は{次|つぎ}の{信号|しんごう}が{何|なに}を{示|しめ}すかを{前|まえ}もって{知|し}らせるので、{運転士|うんてんし}は{早|はや}めにブレーキをかけられます。'),
  ch('q3', 'usage', 'Vad måste föraren göra när hon får en varning från ATC?', ['Kvittera den med en knapp', 'Ge signal med tyfonen', 'Byta tågnummer', 'Stanna vid försignalen'],
     'Om föraren får en varning måste hon kvittera den med en knapp.', '{運転士|うんてんし}は{警告|けいこく}を{受|う}けたら、ボタンで{確認|かくにん}しなければなりません。'),
  ch('q4', 'inference', 'Varför behövs ATC, fast det finns signaler?', ['Människor kan göra misstag', 'Signalerna syns aldrig', 'Baliserna behöver ström', 'Tågen har inga bromsar'],
     'Människor kan ändå göra misstag.', 'それでも、{人間|にんげん}は{間違|まちが}いをすることがあります。'),
  tf('q5', 'inference', 'Föraren kan se baliserna och läsa vad de säger.', False,
     'Mitt i spåret ligger baliser, små lådor som skickar information till tåget när det kör förbi.', '{線路|せんろ}の{真|ま}ん{中|なか}には{地上子|ちじょうし}があり、{列車|れっしゃ}が{通|とお}るときに{情報|じょうほう}を{列車|れっしゃ}に{送|おく}る{小|ちい}さな{箱|はこ}です。')])
conv = ('Ni pratar om säkerhet i trafiken och på järnvägen.',
 ['Känner du dig säker när du åker tåg? Varför?', 'Vad skulle du göra om du såg någon gå på spåret?',
  'Tycker du att tåg borde köra helt utan förare i framtiden?', 'Hur skiljer sig signalerna i trafiken i Sverige och i Japan?'])
fd(262, 'signalsystem', 'Signalsystem', '{鉄道|てつどう}の{信号|しんごう}システム',
   'Lär dig förklara hur signaler och automatiska system hindrar tåg från att krocka.',
   '{信号|しんごう}や{自動|じどう}システムが、{列車|れっしゃ}の{衝突|しょうとつ}をどのように{防|ふせ}いでいるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['teknik', 'järnväg'])

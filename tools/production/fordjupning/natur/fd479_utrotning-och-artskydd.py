import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.tjuvjakt.1', explanation={
    'sv': 'Tjuvjakt betyder olaglig jakt. Det kan vara att man skjuter ett djur som är skyddat enligt lag, jagar på fel plats eller vid fel tid på året. Tjuvjakt är ett brott och ett stort hot mot många sällsynta djur i hela världen.',
    'ja': '「tjuvjakt」は{違法|いほう}な{狩猟|しゅりょう}のことです。{法律|ほうりつ}で{保護|ほご}されている{動物|どうぶつ}を{撃|う}ったり、{禁止|きんし}された{場所|ばしょ}や{時期|じき}に{狩|か}りをしたりすることです。{密猟|みつりょう}は{犯罪|はんざい}で、{世界中|せかいじゅう}の{多|おお}くのめずらしい{動物|どうぶつ}にとって{大|おお}きな{脅威|きょうい}です。'})
reading = ('När arter försvinner och kommer tillbaka', [
 'En art dör ut när den sista individen dör. Det har hänt många gånger i jordens historia, men i dag går det mycket snabbare än förr, och orsaken är oftast människan. Vi förstör platser där djur och växter lever, vi jagar och fiskar för mycket, och vi sprider arter till nya länder.',
 'Förr försökte man utrota rovdjur som varg och björn, eftersom de tog husdjur. I början av 1900-talet fanns det nästan inga kvar i Sverige. I havet har överfiske gjort att vissa fiskar har blivit mycket få. Ålen är ett sorgligt exempel. Förr fanns det mycket ål i svenska sjöar och åar, men i dag är den akut hotad, både av fisket och av dammar som stoppar den.',
 'I många länder är tjuvjakt ett stort problem. Sällsynta djur dödas för sin päls eller för att man vill sälja delar av dem, fast det är förbjudet. Också i Sverige skjuter en del människor olagligt varg och lodjur. Därför behövs ett starkt artskydd: lagar som skyddar arterna och människor som ser till att lagarna följs.',
 'Artskyddet kan ge resultat. Fjällräven blev fridlyst i Sverige redan 1928, och havsörnen var nästan borta på 1970-talet på grund av gifter. När man slutade använda gifterna och fåglarna fick hjälp, började havsörnen återhämta sig. I dag finns det åter många havsörnar längs kusterna.',
 'Ett annat hot kommer från främmande arter, alltså arter som människor har fört med sig från andra delar av världen. De kan ta plats och mat från de inhemska arterna, som har levt i landet länge. Därför vill man stoppa nya främmande arter innan de sprider sig.'],
 [ch('q1', 'detail', 'Varför försökte man förr utrota varg och björn?', ['De tog husdjur', 'De åt upp ålen', 'De var främmande arter', 'De spred gifter'],
     'Förr försökte man utrota rovdjur som varg och björn, eftersom de tog husdjur.', '{昔|むかし}は、オオカミやクマが{家畜|かちく}を{襲|おそ}うので、{根絶|こんぜつ}しようとしました。'),
  tf('q2', 'detail', 'Ålen är hotad både av fisket och av dammar.', True,
     'Förr fanns det mycket ål i svenska sjöar och åar, men i dag är den akut hotad, både av fisket och av dammar som stoppar den.', 'ウナギは{漁|りょう}とダムの{両方|りょうほう}によって、{絶滅|ぜつめつ}の{危機|きき}にあります。'),
  ch('q3', 'usage', 'Vad är artskydd enligt texten?', ['Lagar som skyddar arterna och människor som ser till att de följs', 'Att man jagar rovdjur', 'Att man flyttar arter till nya länder', 'Att man fiskar mer'],
     'Därför behövs ett starkt artskydd: lagar som skyddar arterna och människor som ser till att lagarna följs.', '{種|しゅ}を{守|まも}る{法律|ほうりつ}と、その{法律|ほうりつ}が{守|まも}られるように{見|み}る{人|ひと}が{必要|ひつよう}です。'),
  ch('q4', 'inference', 'Varför kunde havsörnen återhämta sig?', ['Man slutade använda gifterna och fåglarna fick hjälp', 'Den blev en främmande art', 'Man började jaga den', 'Den flyttade till ett annat land'],
     'När man slutade använda gifterna och fåglarna fick hjälp, började havsörnen återhämta sig.', '{毒|どく}が{使|つか}われなくなり、{鳥|とり}が{助|たす}けられたので、オジロワシの{数|かず}は{回復|かいふく}しはじめました。'),
  tf('q5', 'detail', 'Inhemska arter är arter som människor nyss har fört till landet.', False,
     'De kan ta plats och mat från de inhemska arterna, som har levt i landet länge.', '{在来種|ざいらいしゅ}は、その{国|くに}に{長|なが}く{生|い}きてきた{種|しゅ}です。')])
conv = ('Ni pratar om jakt, fiske och skydd av djur.',
 ['Vilka djur har dött ut eller nästan dött ut i Japan?', 'Är det rätt att jaga rovdjur som varg? Varför eller varför inte?',
  'Äter man ål i Japan? Vad tycker du om det, när ålen är hotad?', 'Vilken främmande art känner du till i ditt land?'])
fd(479, 'utrotning-och-artskydd', 'Utrotning och artskydd', '{絶滅|ぜつめつ}と{種|しゅ}の{保護|ほご}',
   'Lär dig förklara varför arter dör ut, hur jakt och fiske hotar dem och hur lagar och skydd kan hjälpa dem att komma tillbaka.',
   '{種|しゅ}が{絶滅|ぜつめつ}する{理由|りゆう}、{狩猟|しゅりょう}や{漁業|ぎょぎょう}がどう{種|しゅ}を{脅|おびや}かすか、そして{法律|ほうりつ}や{保護|ほご}がどう{回復|かいふく}を{助|たす}けるかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['ekologi', 'naturvård'])

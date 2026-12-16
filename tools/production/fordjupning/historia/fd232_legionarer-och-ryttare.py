import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Livet i en romersk legion', [
 'En romersk legion bestod av omkring 5 000 soldater. Den var delad i tio kohorter, och varje kohort var delad i mindre grupper med omkring 80 man. Varje sådan grupp leddes av en centurion. Centurionerna var erfarna soldater som hade börjat längst ner och arbetat sig upp.',
 'Varje grupp hade sitt eget fälttecken, en stång med en symbol högst upp. I striden var fälttecknet viktigt, eftersom soldaterna kunde se var deras grupp var och samlas kring det. Legionens viktigaste fälttecken var en örn av metall, och att förlora den var en stor skam.',
 'Legionärens viktigaste vapen var ett kortsvärd. Det var gjort för att sticka på nära håll, bakom den stora skölden. Varje kväll när armén var på väg byggde soldaterna ett läger med tält och en mur av jord och trä runt omkring. Lägren såg nästan likadana ut överallt, så alla visste var de skulle sova.',
 'Legionären fick sold, alltså lön, av staten, men en del drogs av för mat och kläder. Efter omkring 25 år fick han sluta. Som veteran fick han pengar eller en bit jord, ofta långt från Rom. Många veteraner bosatte sig i de nya provinserna, och flera städer i Europa växte upp på det sättet.',
 'Romarna hade också kavalleri, men det var en mindre del av armén. Ofta var ryttarna från andra folk, som var bättre på att rida. De hade ingen stigbygel, för den kom till Europa först många hundra år senare. Utan stigbygel var det svårare att sitta kvar på hästen i en strid, och därför var infanteriet viktigast i den romerska armén.',
 ], [
  ch('q1', 'detail', 'Vem ledde en grupp på omkring 80 man?', ['En centurion', 'En veteran', 'En ryttare', 'En kejsare'],
     'Varje sådan grupp leddes av en centurion.', '{約|やく}80{人|にん}の{部隊|ぶたい}は、{百人隊長|ひゃくにんたいちょう}が{率|ひき}いていました。', correct=2),
  ch('q2', 'usage', 'Varför var fälttecknet viktigt i striden?', ['Soldaterna kunde se var gruppen var och samlas kring det', 'Det var ett vapen', 'Det skyddade mot pilar', 'Det visade vägen till Rom'],
     'I striden var fälttecknet viktigt, eftersom soldaterna kunde se var deras grupp var och samlas kring det.', '{兵士|へいし}は{軍旗|ぐんき}を{見|み}て、{自分|じぶん}の{部隊|ぶたい}がどこにいるかがわかり、そこに{集|あつ}まることができました。', correct=0),
  tf('q3', 'detail', 'Legionären fick behålla hela sin sold.', False,
     'Legionären fick sold, alltså lön, av staten, men en del drogs av för mat och kläder.', '{給料|きゅうりょう}の{一部|いちぶ}は、{食|た}べ{物|もの}や{服|ふく}の{代金|だいきん}として{引|ひ}かれました。'),
  ch('q4', 'inference', 'Hur kunde nya städer växa upp i provinserna?', ['Veteraner bosatte sig där', 'Ryttare byggde dem', 'Centurionerna flyttade dit med fälttecken', 'Lägren flyttades till Rom'],
     'Många veteraner bosatte sig i de nya provinserna, och flera städer i Europa växte upp på det sättet.', '{多|おお}くの{退役兵|たいえきへい}が{属州|ぞくしゅう}に{住|す}みつき、そこから{町|まち}ができました。', correct=1),
  tf('q5', 'inference', 'Romarnas ryttare hade stigbyglar.', False,
     'De hade ingen stigbygel, för den kom till Europa först många hundra år senare.', 'あぶみがヨーロッパに{伝|つた}わったのは、{何百年|なんびゃくねん}も{後|あと}のことでした。'),
 ])
conv = ('Ni pratar om hur det var att vara soldat i den romerska armén.',
 ['Skulle du ha velat vara legionär i 25 år? Varför eller varför inte?', 'Varför tror du att ett fälttecken kunde vara så viktigt för soldaterna?', 'Vilka spår av romarna finns i Europa i dag?', 'Hur tror du att stigbygeln förändrade krigen?'])
fd(232, 'legionarer-och-ryttare', 'Legionärer och ryttare', 'ローマ{軍団兵|ぐんだんへい}と{騎兵|きへい}',
   'Lär dig hur en romersk legion var uppbyggd och hur soldaterna levde, från lägret till livet som veteran. Du kan också förklara varför kavalleriet spelade en mindre roll än infanteriet i den romerska armén.',
   'ローマの{軍団|ぐんだん}がどのように{組織|そしき}され、{兵士|へいし}たちが{野営地|やえいち}から{退役後|たいえきご}までどう{暮|く}らしたかを{学|まな}びます。また、ローマ{軍|ぐん}で{騎兵|きへい}が{歩兵|ほへい}ほど{重要|じゅうよう}でなかった{理由|りゆう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'antiken', 'Rom'])

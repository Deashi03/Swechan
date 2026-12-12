import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
# Etapp 6: "kanal", "publiken", "basta", "avfall", "avlopp" och "utbrott" lärs inte ut före modulen; texterna säger samma sak med kända ord.
fix('s.akvedukt.1', defSv='En lång vattenväg av sten, ofta på en hög bro, som förde vatten från bergen till en stad.',
    defJa='{山|やま}から{町|まち}へ{水|みず}を{運|はこ}んだ、{石|いし}でできた{長|なが}い{水路|すいろ}。{高|たか}い{橋|はし}の{上|うえ}を{通|とお}ることが{多|おお}い。',
    explanation={'sv': 'En akvedukt var romarnas sätt att få rent vatten till städerna. Vattnet rann långsamt nedför i en väg av sten, ibland många mil. När vattnet måste gå över en dal byggde man en hög bro av sten. Flera akvedukter finns kvar än i dag, till exempel i Frankrike och Spanien.',
                 'ja': '「akvedukt」は、ローマ{人|じん}が{町|まち}にきれいな{水|みず}を{引|ひ}くための{方法|ほうほう}でした。{水|みず}は{石|いし}の{水路|すいろ}をゆっくりと{下|くだ}って{流|なが}れ、その{長|なが}さは{何十|なんじゅう}キロにもなることがありました。{水|みず}が{谷|たに}を{越|こ}えなければならないところでは、{石|いし}の{高|たか}い{橋|はし}を{造|つく}りました。フランスやスペインなどに、{今|いま}でもいくつか{残|のこ}っています。'})
fix('s.kloak.1', defSv='En gång eller ett rör under jorden, där smutsigt vatten från en stad rinner bort.',
    defJa='{町|まち}の{汚|よご}れた{水|みず}が{流|なが}れていく、{地下|ちか}の{水路|すいろ}や{管|かん}。',
    explanation={'sv': 'En kloak tar hand om smutsigt vatten från toaletter, kök och gator. Rom hade en mycket stor kloak som fortfarande finns kvar. I dag använder man ordet mest om de stora rören under en stad, inte om rören i ett hus.',
                 'ja': '「kloak」は、トイレや{台所|だいどころ}、{道|みち}から{出|で}る{汚|よご}れた{水|みず}を{流|なが}すところです。ローマには{今|いま}も{残|のこ}っているとても{大|おお}きな{下水道|げすいどう}がありました。{今|いま}では、{家|いえ}の{中|なか}の{管|かん}ではなく、{町|まち}の{地下|ちか}の{大|おお}きな{管|かん}について{使|つか}うことが{多|おお}いです。'})
fix('s.badhus.1', defSv='En byggnad dit alla kan gå för att bada, simma eller sitta i bastu.')
fix('s.amfiteater.1', defSv='En stor rund byggnad utan tak, där folk satt runt en öppen plats i mitten och tittade på spel och strider.')
fix('s.amfiteater.2', defSv='En plats utomhus där folk sitter på bänkar i en backe runt en scen.')
fix('s.gladiator.1', defSv='En man i det gamla Rom som slogs mot andra män eller mot djur för att roa folket.')
fix('s.vulkanutbrott.1', explanation={'sv': 'Ett vulkanutbrott händer i ett berg där het och mjuk sten kan komma upp från djupt nere i jorden. Då kommer het sten, aska och gas ut. När Vesuvius fick ett vulkanutbrott år 79 hamnade Pompeji under flera meter aska. Japan och Island har många berg av den sorten.',
    'ja': '{噴火|ふんか}は、{地中|ちちゅう}{深|ふか}くから{熱|あつ}く{溶|と}けた{岩|いわ}が{出|で}てくることのある{山|やま}で{起|お}こります。そのとき、{熱|あつ}い{岩|いわ}、{火山灰|かざんばい}、ガスが{出|で}てきます。79{年|ねん}にヴェスヴィオ{山|さん}が{噴火|ふんか}したとき、ポンペイは{何|なん}メートルもの{灰|はい}の{下|した}に{埋|う}もれました。{日本|にほん}とアイスランドには、そのような{山|やま}がたくさんあります。'})

reading = ('Bad, spel och filosofer i antiken', [
 'De romerska städerna var stora, och de behövde mycket rent vatten. Därför byggde romarna akvedukter. En akvedukt förde vatten från bergen till staden, ibland på en hög bro av sten. Under gatorna fanns en kloak som förde bort smutsigt vatten. Roms stora kloak finns kvar än i dag.',
 'Vattnet användes också i badhusen. Ett romerskt badhus var en plats där man inte bara tvättade sig. Där träffade man vänner, pratade om politik och gjorde affärer. Golven hade ofta vackra mosaiker av små bitar av sten och glas.',
 'I amfiteatern såg folket gladiatorer slåss mot varandra eller mot vilda djur. Den mest kända amfiteatern är Colosseum i Rom. Ledarna gav folket gratis mat och stora spel. En romersk författare kallade det för bröd och skådespel: folket fick mat och något roligt att titta på, så att de inte brydde sig om politiken.',
 'Mycket av det vi vet om vardagen i en romersk stad kommer från Pompeji. Vid ett vulkanutbrott år 79 hamnade staden under ett tjockt lager av aska. Askan skyddade hus, bilder och föremål, och i dag kan man gå på gatorna i den gamla staden.',
 'Antiken lämnade också tankar efter sig. I Aten levde filosofer som Sokrates och Platon. De frågade vad som är rätt och hur en människa ska leva. Deras filosofi läses fortfarande på universitet över hela världen.'],
 [ch('q1', 'detail', 'Vad gjorde en kloak i en romersk stad?', ['Den förde bort smutsigt vatten', 'Den förde vatten från bergen', 'Den var en plats för spel', 'Den var en bild av sten'],
     'Under gatorna fanns en kloak som förde bort smutsigt vatten.', '{道|みち}の{下|した}には、{汚|よご}れた{水|みず}を{流|なが}し{去|さ}る{下水道|げすいどう}がありました。'),
  tf('q2', 'detail', 'Romarna gick till badhuset bara för att tvätta sig.', False,
     'Ett romerskt badhus var en plats där man inte bara tvättade sig.', 'ローマの{公衆浴場|こうしゅうよくじょう}は、{体|からだ}を{洗|あら}うだけの{場所|ばしょ}ではなく、{友人|ゆうじん}に{会|あ}ったり、{政治|せいじ}の{話|はなし}や{商売|しょうばい}をしたりする{場所|ばしょ}でもありました。'),
  ch('q3', 'usage', 'Vilket ord passar? ”På golvet fanns en … med en hund av små stenar.”', ['mosaik', 'akvedukt', 'kloak', 'amfiteater'],
     'Golven hade ofta vackra mosaiker av små bitar av sten och glas.', '{小|ちい}さな{石|いし}やガラスのかけらで{作|つく}った{絵|え}は「mosaik（モザイク）」です。'),
  tf('q4', 'inference', 'Askan från vulkanutbrottet är en orsak till att mycket av Pompeji finns kvar.', True,
     'Askan skyddade hus, bilder och föremål, och i dag kan man gå på gatorna i den gamla staden.', '{火山灰|かざんばい}が{家|いえ}や{絵|え}や{物|もの}を{守|まも}ったので、{今|いま}でもその{古|ふる}い{町|まち}の{通|とお}りを{歩|ある}くことができます。'),
  ch('q5', 'inference', 'Varför gav ledarna folket mat och spel, enligt texten?', ['För att folket inte skulle bry sig om politiken', 'För att gladiatorerna skulle bli rika', 'För att filosoferna ville det', 'För att bygga fler akvedukter'],
     'En romersk författare kallade det för bröd och skådespel: folket fick mat och något roligt att titta på, så att de inte brydde sig om politiken.',
     'ローマのある{作家|さっか}はこれを「パンとサーカス」と{呼|よ}びました。{民衆|みんしゅう}は{食|た}べ{物|もの}と{楽|たの}しい{見世物|みせもの}をもらい、{政治|せいじ}に{関心|かんしん}を{持|も}たなくなりました。')])
conv = ('Ni pratar om vardagen i en romersk stad och om vad vi har kvar från antiken.',
 ['Vilken plats i en romersk stad skulle du helst besöka: badhuset, amfiteatern eller torget? Varför?',
  'Finns det något som liknar bröd och skådespel i dag?',
  'Varför tror du att romarna lade så mycket pengar på vatten och bad?',
  'Vilken fråga från filosofin tycker du är viktigast i dag?'])
gk(125, 'bad-spel-och-filosofer-i-antiken', 'Bad, spel och filosofer i antiken', '{古代|こだい}の{浴場|よくじょう}・{見世物|みせもの}・{哲学者|てつがくしゃ}',
   'Lär dig hur romarna fick rent vatten till sina städer, vad folk gjorde i badhus och amfiteatrar, vad Pompeji berättar om vardagen och vilka frågor antikens filosofer ställde.',
   'ローマ{人|じん}がどのように{町|まち}にきれいな{水|みず}を{引|ひ}いたか、{人々|ひとびと}が{浴場|よくじょう}や{円形闘技場|えんけいとうぎじょう}で{何|なに}をしていたか、ポンペイから{日常生活|にちじょうせいかつ}について{何|なに}がわかるか、そして{古代|こだい}の{哲学者|てつがくしゃ}がどんな{問|と}いを{立|た}てたかを{学|まな}びます。',
   'B2', reading, conv, tags=['historia', 'antiken', 'rom', 'filosofi'],
   factSources=[('Vesuvius utbrott år 79 begravde Pompeji under aska.', 'Nationalencyklopedin, ”Pompeji”', 'aldrig'),
                ('Uttrycket ”bröd och skådespel” (panem et circenses) kommer från den romerske författaren Juvenalis.', 'Nationalencyklopedin, ”bröd och skådespel”', 'aldrig'),
                ('Roms stora kloak, Cloaca Maxima, finns delvis kvar.', 'Nationalencyklopedin, ”Cloaca Maxima”', 'aldrig')])

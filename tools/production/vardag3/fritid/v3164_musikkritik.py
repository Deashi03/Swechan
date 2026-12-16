import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.höjdpunkt.1', usageNote={'sv': 'Man kan också tala om höjdpunkten i någons liv som artist eller idrottare, när personen är som bäst.',
    'ja': 'アーティストやスポーツ{選手|せんしゅ}としての「höjdpunkt」とは、その{人|ひと}が{最高|さいこう}の{状態|じょうたい}にある{時期|じき}のことです。'})
fix('s.medryckande.1', explanation={'sv': 'Medryckande musik drar med sig publiken, så att alla börjar röra på sig. Ordet används också om tal och böcker som är spännande och som man inte kan sluta lyssna på eller läsa. Skillnaden mot pampig är att medryckande handlar om att man vill vara med, medan pampig handlar om att något är stort och storslaget.',
    'ja': '「medryckande」な{音楽|おんがく}は{観客|かんきゃく}を{引|ひ}き{込|こ}み、みんなが{体|からだ}を{動|うご}かし{始|はじ}めます。わくわくして、{聞|き}くのや{読|よ}むのをやめられないスピーチや{本|ほん}にも{使|つか}います。「pampig」との{違|ちが}いは、medryckande が{参加|さんか}したくなること、pampig が{大|おお}きく{壮大|そうだい}なことを{表|あらわ}すことです。'})

reading = ('Två recensioner', [
 'En vecka efter släppet skriver två tidningar om bandets debut. Kenji läser recensionerna på kultursidorna i mobilen. Hans händer skakar lite.',
 'Den första recensenten hyllar skivan och ger den fyra av fem i betyg. ”Det här är en lysande debut”, skriver hon. ”Bandet blandar svensk pop med japansk melodi på ett nyskapande sätt. Låtarna är medryckande, och Maja levererar i varje refräng. Skivans höjdpunkt är den sista låten.”',
 'Den andra recensenten sågar skivan. Han ger den två av fem. ”Majas röst är fin, men låtarna är slätstrukna och förutsägbara. Jag har lyssnat tre gånger, men jag minns ingenting. Och vissa texter är lite pretentiösa.”',
 'På samma sida finns en recension av ett gammalt rockband som gör comeback efter femton år. Det får fem av fem. ”De har inte glömt någonting”, skriver recensenten. ”Men ta med öronproppar, för de spelar fortfarande mycket högt.”',
 '– Vem har rätt? frågar Kenji. Maja skrattar. – Båda, kanske. En recension är bara en persons åsikt. Det viktigaste är vad publiken tycker på konserten i kväll.',
 ], [
 ch('q1', 'detail', 'Vilket betyg ger den första recensenten?', ['Fyra av fem', 'Två av fem', 'Fem av fem', 'Ett av fem'],
    'Den första recensenten hyllar skivan och ger den fyra av fem i betyg.', '5{点満点|てんまんてん}で4{点|てん}をつけました。'),
 ch('q2', 'usage', 'Vad betyder det att den andra recensenten sågar skivan?', ['Han är mycket negativ', 'Han tycker mycket om den', 'Han har inte lyssnat på den', 'Han vill köpa den'],
    'Den andra recensenten sågar skivan. Han ger den två av fem.', 'とても{否定的|ひていてき}な{批評|ひひょう}をするという{意味|いみ}です。'),
 ch('q3', 'detail', 'Vad tycker den första recensenten är skivans höjdpunkt?', ['Den sista låten', 'Den första låten', 'Introt', 'Refrängen i den andra låten'],
    'Skivans höjdpunkt är den sista låten.', '{最後|さいご}の{曲|きょく}です。'),
 tf('q4', 'detail', 'Det gamla rockbandet gör comeback efter femton år.', True,
    '… ett gammalt rockband som gör comeback efter femton år.', '15{年|ねん}ぶりにカムバックしました。'),
 tf('q5', 'inference', 'Maja tycker att recensionerna är det viktigaste.', False,
    'En recension är bara en persons åsikt. Det viktigaste är vad publiken tycker på konserten i kväll.', 'マヤは、{観客|かんきゃく}の{反応|はんのう}のほうが{大切|たいせつ}だと{思|おも}っています。'),
 ])
conv = ('Ni pratar om recensioner av musik och konserter.',
 ['Läser du recensioner innan du lyssnar på en ny skiva eller går på konsert?', 'Har du någon gång tyckt helt annorlunda än en recensent?', 'Vilken skiva tycker du är nyskapande? Varför?', 'Vilket band skulle du vilja se göra comeback?'])
v3(164, 'musikkritik', 'Musikkritik', '{音楽批評|おんがくひひょう}',
   'Hur man förstår och skriver omdömen om musik: hur en recension av en skiva eller en konsert är uppbyggd, ord för beröm och kritik och hur man beskriver det som är nytt eller tråkigt.',
   '{音楽|おんがく}の{評価|ひょうか}を{理解|りかい}し、{書|か}くための{言葉|ことば}：アルバムやコンサートの{批評|ひひょう}の{組|く}み{立|た}て、ほめ{言葉|ことば}と{批判|ひはん}の{言葉|ことば}、{新|あたら}しいものやつまらないものの{表|あらわ}し{方|かた}を{学|まな}びます。',
   'B1', reading, conv, tags=['musik', 'kultur', 'fritid'])

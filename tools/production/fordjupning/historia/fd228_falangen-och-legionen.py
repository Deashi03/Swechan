import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Falangen och legionen', [
 'I det antika Grekland var en hoplit en tungt beväpnad fotsoldat. Han hade en stor rund sköld, en hjälm, ett långt spjut och ett kort svärd. Hopliterna var oftast inte soldater som yrke, utan bönder och hantverkare som köpte sina egna vapen.',
 'På slagfältet ställde hopliterna upp i en falang. De stod tätt ihop i många led, ofta åtta led djupt. Varje man skyddade med sin sköld också en del av mannen bredvid. På så sätt bildade den första raden en sköldmur. När falangen ryckte fram var den nästan omöjlig att stoppa framifrån.',
 'Men falangen hade svaga sidor. Den var svår att vända, och om fienden kom åt en flank kunde hela stridslinjen falla sönder. Därför var det viktigt att välja en bra slagordning före slaget. Ofta ställde man de bästa soldaterna längst till höger, eftersom den högra flanken var svårast att skydda.',
 'Romarna utvecklade senare ett annat system. Den romerska armén var delad i legioner med flera tusen soldater i varje. En legion var i sin tur delad i mindre grupper, som kunde röra sig var för sig. Därför kunde romarna lättare anpassa sig till terrängen och skydda sina flanker.',
 'En legionär var en soldat som hade valt armén som yrke. Han var med i armén i många år, tränade varje dag och fick lön av staten. Legionärerna byggde också vägar, broar och läger. När romarna mötte falanger i flera slag på 100-talet före vår tideräkning vann de ofta, eftersom de kunde anfalla från sidan när falangen inte längre stod i en rak linje.',
 ], [
  ch('q1', 'detail', 'Vem var hopliterna oftast?', ['Bönder och hantverkare som köpte sina egna vapen', 'Soldater som fick lön av staten', 'Legosoldater från andra länder', 'Rika män till häst'],
     'Hopliterna var oftast inte soldater som yrke, utan bönder och hantverkare som köpte sina egna vapen.', '{重装歩兵|じゅうそうほへい}の{多|おお}くは、{自分|じぶん}で{武器|ぶき}を{買|か}う{農民|のうみん}や{職人|しょくにん}でした。', correct=2),
  ch('q2', 'usage', 'Hur bildades en sköldmur?', ['Varje man skyddade med sin sköld också mannen bredvid', 'Man byggde en mur av sten', 'Soldaterna kastade sina sköldar', 'Man ställde sköldarna på marken'],
     'Varje man skyddade med sin sköld också en del av mannen bredvid.', '{一人|ひとり}ひとりが、{自分|じぶん}の{盾|たて}で{隣|となり}の{人|ひと}の{一部|いちぶ}も{守|まも}りました。', correct=0),
  tf('q3', 'detail', 'Falangen var lätt att vända åt olika håll.', False,
     'Den var svår att vända, och om fienden kom åt en flank kunde hela stridslinjen falla sönder.', 'ファランクスは{向|む}きを{変|か}えるのが{難|むずか}しかったのです。'),
  ch('q4', 'inference', 'Varför kunde romarna lättare skydda sina flanker?', ['Legionen var delad i mindre grupper som kunde röra sig var för sig', 'Romarna hade längre spjut', 'Romarna hade fler hästar', 'Legionärerna stod alltid i en rak linje'],
     'En legion var i sin tur delad i mindre grupper, som kunde röra sig var för sig.', '{軍団|ぐんだん}は{小|ちい}さな{部隊|ぶたい}に{分|わ}かれていて、それぞれが{別々|べつべつ}に{動|うご}けたからです。', correct=3),
  tf('q5', 'detail', 'En legionär fick lön av staten.', True,
     'Han var med i armén i många år, tränade varje dag och fick lön av staten.', '{軍団兵|ぐんだんへい}は{国|くに}から{給料|きゅうりょう}をもらっていました。'),
 ])
conv = ('Ni jämför hur grekerna och romarna ställde upp sina soldater.',
 ['Vad var falangens styrka och svaghet?', 'Varför tror du att en armé med soldater som yrke ofta vann?', 'Vad vet du om hur samurajer eller andra arméer i Asien ställde upp i strid?', 'Varför tror du att romerska legionärer också byggde vägar och broar?'])
fd(228, 'falangen-och-legionen', 'Falangen och legionen', 'ファランクスとローマ{軍団|ぐんだん}',
   'Lär dig hur grekiska och romerska soldater ställde upp och kämpade på slagfältet. Du kan jämföra falangen med legionen och förklara varför romarna ofta vann.',
   'ギリシャとローマの{兵士|へいし}が{戦場|せんじょう}でどのように{並|なら}び、{戦|たたか}ったかを{学|まな}びます。ファランクスとローマの{軍団|ぐんだん}を{比|くら}べ、ローマが{勝|か}つことが{多|おお}かった{理由|りゆう}を{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['historia', 'antiken', 'krig'])

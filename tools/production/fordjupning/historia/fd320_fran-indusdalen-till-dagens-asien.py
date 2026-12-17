import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Asiens städer förr och nu', [
 'För ungefär 4 500 år sedan växte en av världens första civilisationer fram kring floden Indus, i dagens Pakistan och norra Indien. Precis som Egypten vid Nilen var det en flodkultur. Floden gav vatten till åkrarna, och därför kunde bönderna odla mat till många människor.',
 'Städerna i Indusdalen var ovanligt välplanerade. Det fanns en tydlig stadsplan med raka gator som korsade varandra, och många hus hade egna brunnar och rör som förde bort smutsigt vatten. På en högre del av staden låg ett citadell med stora byggnader, kanske för dem som styrde.',
 'Arkeologerna har hittat tusentals små sigill av sten, med bilder av djur och några korta tecken. Tecknen är en skrift, men ingen har ännu lyckats dechiffrera den. Därför vet vi fortfarande mycket lite om vilket språk folket talade och hur samhället styrdes. För nästan 4 000 år sedan började städerna överges, och ingen vet säkert varför.',
 'I dag är Asien åter en del av världen med enorma städer och snabb utveckling. Det första höghastighetståget i världen började gå mellan Tokyo och Osaka år 1964. I Sydkorea och Taiwan styrde armén eller ett enda parti länge, men i slutet av 1980-talet började en demokratisering, med fria val och fria tidningar.',
 'Men inte alla gränser har öppnats. Mellan Nordkorea och Sydkorea finns en demilitariserad zon, ungefär fyra kilometer bred, där inga soldater får vara. Ändå står det många soldater på båda sidor om den. Gamla och nya Asien visar alltså både hur människor har byggt samhällen tillsammans och hur svårt det kan vara att leva sida vid sida.',
 ], [
  ch('q1', 'usage', 'Varför kallas Induskulturen en flodkultur?', ['Den växte fram kring en stor flod', 'Den låg vid havet', 'Folket reste mycket med båt', 'Den hade en flod mitt i varje stad'],
     'Precis som Egypten vid Nilen var det en flodkultur.', 'ナイル{川|がわ}のエジプトと{同|おな}じように、インダス{文明|ぶんめい}は{大|おお}きな{川|かわ}のそばに{生|う}まれた{大河文明|たいがぶんめい}でした。'),
  ch('q2', 'detail', 'Hur såg gatorna ut i Indusdalens städer?', ['De var raka och korsade varandra', 'De gick runt i ringar', 'De var smala och krokiga', 'Det fanns inga gator'],
     'Det fanns en tydlig stadsplan med raka gator som korsade varandra, och många hus hade egna brunnar och rör som förde bort smutsigt vatten.', '{通|とお}りはまっすぐで、{互|たが}いに{交差|こうさ}していました。'),
  tf('q3', 'detail', 'Forskarna kan läsa skriften på sigillen från Indus.', False,
     'Tecknen är en skrift, men ingen har ännu lyckats dechiffrera den.', 'その{記号|きごう}は{文字|もじ}ですが、まだ{誰|だれ}も{解読|かいどく}できていません。'),
  ch('q4', 'detail', 'Var började det första höghastighetståget i världen att gå?', ['Mellan Tokyo och Osaka', 'I Sydkorea', 'I Indien', 'I Taiwan'],
     'Det första höghastighetståget i världen började gå mellan Tokyo och Osaka år 1964.', '{世界初|せかいはつ}の{高速鉄道|こうそくてつどう}は、1964{年|ねん}に{東京|とうきょう}と{大阪|おおさか}の{間|あいだ}で{走|はし}り{始|はじ}めました。'),
  tf('q5', 'inference', 'Det finns inga soldater nära den demilitariserade zonen i Korea.', False,
     'Ändå står det många soldater på båda sidor om den.', 'それでも、その{両側|りょうがわ}には{多|おお}くの{兵士|へいし}がいます。'),
 ])
conv = ('Ni pratar om städer och samhällen i Asien förr och nu.',
 ['Vad tycker du är mest intressant med Induskulturen?', 'Varför tror du att det är så svårt att dechiffrera en okänd skrift?', 'Hur har höghastighetstågen förändrat livet i Japan?', 'Vad vet du om demokratiseringen i Sydkorea eller Taiwan?'])
fd(320, 'fran-indusdalen-till-dagens-asien', 'Från Indusdalen till dagens Asien', 'インダス{川|がわ}{流域|りゅういき}から{現代|げんだい}のアジアへ',
   'Lär dig berätta om Induskulturens städer och skrift och om några stora förändringar i Asien i modern tid. Du kan också förklara på svenska varför vi vet så lite om folket i Indusdalen.',
   'インダス{文明|ぶんめい}の{都市|とし}と{文字|もじ}、そして{現代|げんだい}のアジアのいくつかの{大|おお}きな{変化|へんか}について{説明|せつめい}できるようになります。また、インダス{川|がわ}{流域|りゅういき}の{人々|ひとびと}についてほとんどわかっていない{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'arkeologi', 'Asien'])

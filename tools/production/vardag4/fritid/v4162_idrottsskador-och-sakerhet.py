import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *

reading = ('Skadad på planen', [
 'Kenji spelar fotboll i en grupp för vuxna varje torsdag. Före varje match tejpar han fotleden, eftersom han stukade den förra året. Han har också alltid benskydd under strumporna.',
 'En kväll krockar två spelare, och den ena, Johan, blir liggande på planen. Tränaren Sara sprutar kylspray på hans knä, men det gör för ont för att gå. Två andra spelare bär ut honom på en bår. – En idrottsskada kan hända vem som helst, säger Sara.',
 'Kenjis vän Nils har ett annat problem. Han springer mycket och har fått en överbelastningsskada i knät. Den kom inte på en gång, utan lite i taget.',
 'Nils går till en tränare som filmar honom när han springer. Hon ser att hans löpteknik inte är bra: steglängden är för lång, och han landar långt framför kroppen. – Ta kortare steg och höj stegfrekvensen, säger hon. Då blir landningen mjukare.',
 'Nu gör både Kenji och Nils skadeförebyggande övningar varje vecka. – Det tar bara femton minuter, och det är bättre än att sitta hemma med ett skadat knä, säger Kenji.',
 ],
 [
  ch('q1', 'detail', 'Varför tejpar Kenji fotleden?', ['Han stukade den förra året', 'Det är en regel i laget', 'Han har ont i knät', 'Tränaren vill att alla gör det'],
     'Före varje match tejpar han fotleden, eftersom han stukade den förra året.', '{去年|きょねん}{足首|あしくび}をねんざしたので、{毎試合|まいしあい}の{前|まえ}にテーピングします。'),
  tf('q2', 'detail', 'Johan går själv av planen.', False,
     'Två andra spelare bär ut honom på en bår.', 'ほかの{選手|せんしゅ}{二人|ふたり}が、ヨハンを{担架|たんか}で{運|はこ}び{出|だ}します。'),
  ch('q3', 'usage', 'Vad är speciellt med en överbelastningsskada?', ['Den kommer lite i taget', 'Den kommer bara i matcher', 'Den kommer när två spelare krockar', 'Den går över på en dag'],
     'Den kom inte på en gång, utan lite i taget.', '{一度|いちど}にではなく、{少|すこ}しずつ{起|お}こります。'),
  ch('q4', 'detail', 'Vad säger tränaren åt Nils?', ['Att han ska ta kortare steg', 'Att han ska springa längre varje dag', 'Att han ska sluta springa', 'Att han ska ta längre steg'],
     '– Ta kortare steg och höj stegfrekvensen, säger hon.', '{歩幅|ほはば}を{小|ちい}さくして、ピッチを{上|あ}げるように{言|い}います。'),
  tf('q5', 'inference', 'Kenji tycker att övningarna är värda tiden.', True,
     '– Det tar bara femton minuter, och det är bättre än att sitta hemma med ett skadat knä, säger Kenji.', 'たった15{分|ふん}で、けがをして{家|いえ}にいるよりずっといいと{言|い}っています。'),
 ])
conv = ('Ni pratar om idrottsskador och om hur man kan träna säkert.',
 ['Har du någon gång fått en idrottsskada? Vad hände?', 'Vad gör du för att inte skada dig när du tränar?', 'Vilken skyddsutrustning använder man i olika sporter?', 'Har du tänkt på hur du springer? Tar du långa eller korta steg?'])
v4(162, 'idrottsskador-och-sakerhet', 'Idrottsskador och säkerhet', 'スポーツでのけがと{安全|あんぜん}',
   'Lär dig berätta vad som händer när någon skadar sig på träningen, vad man gör för att skydda kroppen och hur ett bättre sätt att springa kan minska risken för skador.',
   '{練習中|れんしゅうちゅう}に{誰|だれ}かがけがをしたときのことを{話|はな}し、{体|からだ}を{守|まも}るためにすること、そしてよりよい{走|はし}り{方|かた}でけがの{危険|きけん}を{減|へ}らせることについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['sport', 'hälsa', 'säkerhet'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Bilder i berget och text på sten', [
 'En hällristning är en bild som någon har huggit eller knackat in i en slät berghäll. De flesta hällristningar i Sverige är från bronsåldern, för ungefär 3 000 år sedan. De vanligaste är skålgropar, små runda gropar som är lika stora som en kopp. Ingen vet säkert vad de betydde, men kanske lade man offer i dem.',
 'På många hällar har man också avbildat skepp, djur, vapen och människor. En vanlig symbol är solhjulet, en ring med ett kors i. Det finns också bilder av män som plöjer en åker med hjälp av djur, och figurer som hoppar högt över ett skepp. Forskare kallar dem ibland för akrobater, eftersom de ser ut att göra svåra hopp.',
 'Många forskare tror att bilderna handlar om fruktbarhet. För bönderna var det en fråga om liv och död att jorden gav mat och att djuren fick ungar. Solen, åkern och paren av män och kvinnor kan alltså vara en bön om ett gott år.',
 'Runstenarna kommer mycket senare, från vikingatiden. Här är det texten som är det viktigaste. Ofta står det att någon lät resa stenen till minne av en far, en son eller en man. Runorna sitter ofta i en lång orm, och runt den finns djur som går in i varandra. Den här ornamentiken ändrades med tiden, så den hjälper forskarna att datera stenen.',
 'Från början färglade man runstenarna med starka färger, men färgen har försvunnit i regn och sol. När en ny runsten hittas kommer en runolog för att läsa och tolka inskriften. Det är inte alltid lätt, eftersom vissa runor kan saknas och samma runa kan stå för flera ljud.',
 ], [
  ch('q1', 'detail', 'Vilka hällristningar är vanligast i Sverige?', ['Skålgropar', 'Solhjul', 'Skepp', 'Akrobater'],
     'De vanligaste är skålgropar, små runda gropar som är lika stora som en kopp.', '{最|もっと}も{多|おお}いのはカップマークで、カップくらいの{大|おお}きさの{小|ちい}さな{丸|まる}いくぼみです。'),
  tf('q2', 'detail', 'Runstenarna är äldre än hällristningarna från bronsåldern.', False,
     'Runstenarna kommer mycket senare, från vikingatiden.', 'ルーン{石碑|せきひ}はずっと{後|あと}の、ヴァイキング{時代|じだい}のものです。'),
  ch('q3', 'usage', 'Vad gör en runolog när en ny runsten hittas?', ['Läser och tolkar inskriften', 'Färglägger stenen', 'Reser stenen igen', 'Plöjer runt stenen'],
     'När en ny runsten hittas kommer en runolog för att läsa och tolka inskriften.', '{新|あたら}しいルーン{石碑|せきひ}が{見|み}つかると、ルーン{学者|がくしゃ}が{碑文|ひぶん}を{読|よ}んで{解釈|かいしゃく}しに{来|き}ます。'),
  ch('q4', 'inference', 'Varför kan ornamentiken hjälpa forskarna?', ['Stilen ändrades med tiden', 'Den visar vem som ristade stenen', 'Den är alltid färglagd', 'Den finns bara på hällar'],
     'Den här ornamentiken ändrades med tiden, så den hjälper forskarna att datera stenen.', '{装飾|そうしょく}{文様|もんよう}の{様式|ようしき}は{時代|じだい}とともに{変|か}わったので、{石|いし}の{年代|ねんだい}を{決|き}める{手|て}がかりになります。'),
  tf('q5', 'inference', 'Bilderna av åkrar och solhjul kan ha varit en bön om god mat.', True,
     'Solen, åkern och paren av män och kvinnor kan alltså vara en bön om ett gott år.', '{太陽|たいよう}や{畑|はたけ}や{男女|だんじょ}の{組|くみ}は、よい{年|とし}を{願|ねが}う{祈|いの}りだったのかもしれません。'),
 ])
conv = ('Ni pratar om bilder och texter som människor har lämnat efter sig i sten.',
 ['Finns det hällristningar eller gamla stenar med text i Japan? Vad vet du om dem?', 'Varför tror du att människor ville rista bilder i berget?', 'Vad skulle du vilja skriva på en sten till minne av någon?', 'Ska man måla i gamla ristningar så att de syns bättre, eller ska man låta dem vara? Varför?'])
fd(240, 'hallristningar', 'Hällristningar', '{岩面|がんめん}{彫刻|ちょうこく}',
   'Lär dig berätta vad hällristningar och runstenar visar och hur forskare tolkar dem. Du kan också förklara på svenska varför bilderna kanske handlar om ett gott år för bönderna.',
   '{岩面|がんめん}{彫刻|ちょうこく}とルーン{石碑|せきひ}が{何|なに}を{表|あらわ}しているか、{研究者|けんきゅうしゃ}がそれをどう{解釈|かいしゃく}するかを{説明|せつめい}できるようになります。また、{絵|え}が{農民|のうみん}のよい{年|とし}への{願|ねが}いに{関係|かんけい}しているかもしれない{理由|りゆう}を、スウェーデン{語|ご}で{話|はな}せるようになります。',
   'C1', reading, conv, tags=['historia', 'bronsålder', 'runor'])

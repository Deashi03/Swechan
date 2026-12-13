import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.nämen.1', explanation={
    'sv': 'Man säger nämen när man blir förvånad, oftast på ett glatt sätt, till exempel när man möter en vän som man inte har sett på länge. Ordet är vardagligt och visar starka känslor.',
    'ja': '{驚|おどろ}いたとき、たいていはうれしい{驚|おどろ}きのときに「nämen」と{言|い}います。たとえば、{長|なが}い{間|あいだ}{会|あ}っていなかった{友達|ともだち}に{会|あ}ったときです。くだけた{言葉|ことば}で、{強|つよ}い{気持|きも}ちを{表|あらわ}します。'})
reading = ('En natt på ett hotell av is', [
 'Aiko har varit i Kiruna i en vecka. På måndagen berättar hon om resan för Sara och Johan. Sara är alltid nyfiken och intresserad av andra. Hon vill visa intresse och ställer många frågor.',
 '– Jaså? Du skulle ju sova på ett hotell av is. Hur gick det? frågar Sara. – Det var ungefär minus fem grader i rummet, säger Aiko. – På riktigt? Nämen, vad spännande!',
 'Aiko berättar att hon sov ganska bra. – Vad roligt att höra! säger Sara. Hon är engagerad och uppriktig: hon vill verkligen veta. Hon intresserar sig för allt som Aiko gör.',
 'Aiko berättar också att hennes telefon gick sönder i kylan. – Vad tråkigt att höra, säger Sara. Johan har sett ointresserad ut. Han har tittat på sin telefon och bara sagt mm. Han brukar låtsas lyssna.',
 'Men när Aiko berättar om en natt då hela himlen var grön, spetsar Johan öronen. Det låter fascinerande. Nu vill han också åka till Kiruna.'],
 [ch('q1', 'detail', 'Var sov Aiko i Kiruna?', ['På ett hotell av is', 'I ett tält', 'Hos en vän', 'På tåget'],
     'Du skulle ju sova på ett hotell av is.', '{氷|こおり}のホテルに{泊|と}まりました。'),
  ch('q2', 'usage', 'Varför säger Sara ”Vad tråkigt att höra”?', ['Aikos telefon gick sönder', 'Aiko sov dåligt', 'Johan var ointresserad', 'Resan var för kort'],
     'Aiko berättar också att hennes telefon gick sönder i kylan.', 'スマホが{壊|こわ}れたという{悪|わる}い{知|し}らせを{聞|き}いたからです。'),
  tf('q3', 'detail', 'Sara låtsas lyssna på Aiko.', False,
     'Hon är engagerad och uppriktig: hon vill verkligen veta.', 'サラは{本当|ほんとう}に{知|し}りたいと{思|おも}っています。{聞|き}くふりをするのはヨハンです。'),
  ch('q4', 'usage', 'Vad säger Sara när hon hör att det var minus fem grader i rummet?', ['På riktigt?', 'Vad tråkigt att höra', 'Mm', 'Hur gick det?'],
     '– På riktigt? Nämen, vad spännande!', '「{本当|ほんとう}に？まあ、わくわくするね！」と{言|い}います。'),
  tf('q5', 'inference', 'Till slut blir Johan intresserad av Kiruna.', True,
     'Nu vill han också åka till Kiruna.', 'ヨハンも{今|いま}はキルナに{行|い}きたいと{思|おも}っています。')])
conv = ('En vän berättar om en resa eller något nytt i sitt liv. Visa att du är intresserad.',
 ['Vad säger du när du hör något nytt och spännande?', 'Hur visar du med kroppen att du lyssnar?',
  'Vad intresserar du dig för? Hur blev du intresserad?', 'Är det lätt att höra om någon låtsas lyssna? Hur märker man det?'])
vd(99, 'visa-intresse', 'Visa intresse', '{興味|きょうみ}を{示|しめ}す',
   'Lär dig visa att du lyssnar och vill veta mer när någon berättar något, och reagera med korta ord när du blir förvånad eller glad.',
   '{誰|だれ}かが{話|はな}しているときに、{聞|き}いていてもっと{知|し}りたいことを{示|しめ}し、{驚|おどろ}いたときやうれしいときに{短|みじか}い{言葉|ことば}で{反応|はんのう}できるようになります。',
   'B1', reading, conv, tags=['samtal', 'lyssna', 'reaktioner'])

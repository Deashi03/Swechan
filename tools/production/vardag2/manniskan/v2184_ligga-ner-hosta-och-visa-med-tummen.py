import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.hosta.1', defSv='Plötsligt trycka ut luft ur bröstet med ett högt ljud.', defJa='{突然|とつぜん}、{大|おお}きな{音|おと}を{立|た}てて{胸|むね}から{空気|くうき}を{押|お}し{出|だ}す。')
fix('s.hicka.1', defSv='Små, korta ryck i kroppen med ett ljud i halsen, som man inte kan stoppa.', defJa='{止|と}められない、のどから{音|おと}が{出|で}る{体|からだ}の{小|ちい}さく{短|みじか}いけいれん。')
fix('s.tummen-upp.1', defSv='Ett tecken där man håller upp tummen för att visa att något är bra.', defJa='{何|なに}かがよいことを{示|しめ}すために{親指|おやゆび}を{立|た}てる{合図|あいず}。')

reading = ('Träning efter förkylningen', [
 'Elin har varit förkyld i en vecka. Hon hostar fortfarande lite, men i dag vill hon träna på gymmet igen.',
 'Ledaren Ingrid ber alla lägga sig ner på mattorna. Först ska de ligga på rygg och andas lugnt. Sedan ska de ligga på mage och lyfta armarna och benen.',
 'Det är kallt i rummet, och Elin är kall om händerna. Hon kryper ihop under en filt när de vilar i slutet.',
 'Mitt i vilan får mannen bredvid henne hicka. Alla försöker att inte skratta. Ingrid ger honom ett glas vatten, och efter en stund går hickan över.',
 'När Elin rullar ihop sin matta slår hon lilltån mot väggen. Ingrid frågar om det gick bra, och Elin visar tummen upp.',
 '– Jag ska på en jobbintervju i morgon, säger Elin. – Jag håller tummarna för dig! säger Ingrid.'],
 [ch('q1', 'detail', 'Varför hostar Elin?', ['Hon har varit förkyld', 'Det är kallt i rummet', 'Hon har sprungit', 'Hon har fått hicka'],
     'Elin har varit förkyld i en vecka.', 'エリンは1{週間|しゅうかん}{風邪|かぜ}をひいていたので、まだ{少|すこ}し{咳|せき}が{出|で}ます。'),
  ch('q2', 'usage', 'Vad betyder det att Elin är kall om händerna?', ['Hennes händer känns kalla', 'Hon är elak mot andra', 'Hon har tappat sina handskar', 'Hon tvättar händerna'],
     'Det är kallt i rummet, och Elin är kall om händerna.', '「kall om händerna」は{手|て}が{冷|つめ}たく{感|かん}じるという{意味|いみ}で、{性格|せいかく}のことではありません。'),
  tf('q3', 'detail', 'Först ska de ligga på mage.', False,
     'Först ska de ligga på rygg och andas lugnt.', '{最初|さいしょ}はあおむけに{寝|ね}て、{落|お}ち{着|つ}いて{呼吸|こきゅう}します。'),
  ch('q4', 'usage', 'Vad vill Elin säga när hon visar tummen upp?', ['Att det är bra', 'Att hon vill gå hem', 'Att hon har mycket ont', 'Att hon har en fråga'],
     'Ingrid frågar om det gick bra, och Elin visar tummen upp.', '{親指|おやゆび}を{立|た}てるのは「{大丈夫|だいじょうぶ}」という{合図|あいず}です。'),
  tf('q5', 'inference', 'Ingrid hoppas att Elins jobbintervju går bra.', True,
     '– Jag håller tummarna för dig! säger Ingrid.', '「hålla tummarna」は、うまくいくように{祈|いの}るという{意味|いみ}です。'),
 ])
conv = ('Ni pratar om kroppen, vila och gester.',
 ['Hur ligger du helst när du sover: på rygg, på mage eller på sidan?', 'Vad gör du när du får hicka?',
  'Vilken gest använder man i Japan när man önskar någon lycka?', 'Är du ofta kall om händerna på vintern?'])
v2(184, 'ligga-ner-hosta-och-visa-med-tummen', 'Ligga ner, hosta och visa med tummen', '{横|よこ}になる、{咳|せき}をする、{親指|おやゆび}で{示|しめ}す',
   'Lär dig säga hur man ligger och vilar, berätta om små saker som händer i kroppen och förstå vanliga gester med händerna.',
   'どんな{姿勢|しせい}で{横|よこ}になるかを{言|い}い、{体|からだ}に{起|お}こるちょっとしたことを{話|はな}し、{手|て}を{使|つか}ったよくあるジェスチャーがわかるようになります。',
   'A2', reading, conv, tags=['kroppen', 'träning', 'gester'])

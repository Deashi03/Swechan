import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En kväll på stan', [
 'Emma och hennes väninna Sofia ska gå på konsert på fredag. Sofia är mycket modemedveten. Hon läser om mode varje dag och vet vad som är nytt. Emma bryr sig mindre om mode, men den här gången vill hon klä upp sig lite.',
 'Hon tar på sig sitt favoritplagg, en gammal grön jacka som hon har haft i tio år. Men när hon ska dra upp dragkedjan fastnar den. Hon försöker dra ner den igen, men den sitter fast. Sofia hjälper henne, och till slut går det.',
 'Sofia har en lång svart kappa och ett brett pannband i rött runt huvudet, så att öronen inte blir kalla. – Det ser väldigt originellt ut, säger Emma. – Tack! Ingen annan i stan har ett sådant, svarar Sofia.',
 'Emma har också en gammal klocka från sin mormor. Den har inga siffror, bara två smala visare och små streck. – Den är snygg, säger Sofia. Den passar till allt.',
 'På vägen till konserten köper de mat och dryck till efteråt. De lägger allt i Emmas tygkasse, så att de inte behöver köpa en ny plastpåse. – Vi är snygga och tänker på miljön, skrattar Sofia.'],
 [ch('q1', 'usage', 'Vad betyder det att Sofia är modemedveten?', ['Hon vet mycket om mode och tycker att det är viktigt.', 'Hon syr sina egna kläder.', 'Hon köper bara billiga kläder.', 'Hon bryr sig inte om kläder.'],
     'Hon läser om mode varje dag och vet vad som är nytt.', '「modemedveten」は、ファッションのことをよく{知|し}っていて{大切|たいせつ}だと{思|おも}っている{人|ひと}です。'),
  tf('q2', 'detail', 'Emmas favoritplagg är en ny jacka.', False,
     'Hon tar på sig sitt favoritplagg, en gammal grön jacka som hon har haft i tio år.', 'お{気|き}に{入|い}りの{服|ふく}は、10{年|ねん}{着|き}ている{古|ふる}い{緑|みどり}のジャケットです。'),
  ch('q3', 'detail', 'Vad händer med dragkedjan?', ['Den fastnar.', 'Den går sönder helt.', 'Den är för lång.', 'Den saknas.'],
     'Men när hon ska dra upp dragkedjan fastnar den.', 'ファスナーを{上|あ}げようとすると、{引|ひ}っかかって{動|うご}かなくなります。'),
  ch('q4', 'inference', 'Varför tycker Emma att pannbandet är originellt?', ['Ingen annan har ett likadant.', 'Det är mycket gammalt.', 'Det är dyrt.', 'Det är svart.'],
     '– Tack! Ingen annan i stan har ett sådant, svarar Sofia.', '{町|まち}でほかに{誰|だれ}も{持|も}っていないような、{独特|どくとく}なものだからです。'),
  tf('q5', 'inference', 'De använder tygkassen för att inte behöva köpa en plastpåse.', True,
     'De lägger allt i Emmas tygkasse, så att de inte behöver köpa en ny plastpåse.', 'エコバッグを{使|つか}えば、{新|あたら}しいレジ{袋|ぶくろ}を{買|か}わなくてすみます。')])
conv = ('Ni pratar om kläder, mode och stil.',
 ['Vilket är ditt favoritplagg? Varför?', 'När brukar du klä upp dig?',
  'Är du modemedveten? Var läser du om mode?', 'Vilka saker har du alltid med dig när du går ut?'])
v4(68, 'kla-upp-sig-och-hitta-sin-stil', 'Klä upp sig och hitta sin stil', 'おしゃれをして{自分|じぶん}のスタイルを{見|み}つける',
   'Lär dig prata om din stil, dina favoritkläder och saker du har med dig när du klär upp dig.',
   '{自分|じぶん}のスタイルやお{気|き}に{入|い}りの{服|ふく}、おしゃれをするときに{持|も}っていくものについて{話|はな}せるようになります。',
   'B1', reading, conv, tags=['vardag', 'kläder', 'stil'])

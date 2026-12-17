import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
fix('s.klinga-verb.1', examples=[
    {'sv': 'Klockorna i kyrkan klingar över staden.', 'ja': '{教会|きょうかい}の{鐘|かね}が{町|まち}に{鳴|な}り{響|ひび}いています。'},
    {'sv': 'Glasen klingade när de skålade.', 'ja': '{乾杯|かんぱい}すると、グラスが{澄|す}んだ{音|おと}を{立|た}てました。'}])

reading = ('En dag full av ljud', [
 'Det är en lördag i augusti. Karin vaknar tidigt i sommarstugan vid havet och tittar ut genom fönstret. På fågelbordet sitter tre små fåglar och äter. När hon öppnar dörren flyger de iväg.',
 'Efter frukosten går hon och Johan en promenad. I gräset bakom stugan står en häxring av små bruna svampar. – Den var mindre förra sommaren, säger Johan. Vid vägen växer höga blommor, och en insekt kryper in i en av dem. – Den letar efter nektargömmet längst in, säger Karin. Blomman är så tung att det tunna blomskaftet böjer sig.',
 'Nere i hamnen kommer en fiskebåt in. Fiskarna drar upp trålen, och den är full av fisk. En gammal högtalare på kajen skräller när någon ropar att det finns färsk fisk att köpa.',
 'På kvällen går de på konsert i den gamla kyrkan. När ljuset blir svagare tystnar alla. En kvinna sjunger, och hon artikulerar varje ord så tydligt att Karin förstår allt. Efter den sista sången klingar en liten klocka, och den klara tonen tonar bort.',
 'De går hem i mörkret. – Det var en dag full av ljud, säger Johan. – Ja, och nu är det äntligen tyst, säger Karin.',
 ],
 [
  ch('q1', 'detail', 'Vad står i gräset bakom stugan?', ['En häxring av små bruna svampar', 'Ett fågelbord', 'En gammal högtalare', 'En fiskebåt'],
     'I gräset bakom stugan står en häxring av små bruna svampar.', '{小屋|こや}の{裏|うら}の{草|くさ}の{中|なか}に、{茶色|ちゃいろ}の{小|ちい}さなきのこが{輪|わ}になって{生|は}えています。'),
  ch('q2', 'usage', 'Vad är blomskaftet i texten?', ['Den tunna delen som blomman sitter på', 'Den söta delen längst in i blomman', 'En sorts svamp i gräset', 'Ett bord där fåglar äter'],
     'Blomman är så tung att det tunna blomskaftet böjer sig.', 'blomskaft は{花|はな}がついている{細|ほそ}い{部分|ぶぶん}です。{花|はな}が{重|おも}いので{曲|ま}がっています。'),
  tf('q3', 'detail', 'Trålen är tom när fiskarna drar upp den.', False,
     'Fiskarna drar upp trålen, och den är full av fisk.', 'トロール{網|あみ}は{魚|さかな}でいっぱいです。'),
  ch('q4', 'inference', 'Varför förstår Karin allt som kvinnan sjunger?', ['Kvinnan uttalar orden tydligt', 'Kvinnan sjunger mycket högt', 'Karin har läst texten förut', 'Högtalaren i kyrkan är ny'],
     'En kvinna sjunger, och hon artikulerar varje ord så tydligt att Karin förstår allt.', '{女性|じょせい}が{一語一語|いちごいちご}をとてもはっきり{発音|はつおん}するので、カーリンには{全部|ぜんぶ}わかります。'),
  tf('q5', 'inference', 'Det blir tyst i kyrkan när konserten ska börja.', True,
     'När ljuset blir svagare tystnar alla.', '{照明|しょうめい}が{暗|くら}くなると、みんな{静|しず}かになります。'),
 ])
conv = ('Ni pratar om ljud ni tycker om och ljud som stör er, i staden och i naturen.',
 ['Vilket ljud tycker du mest om? Vilket ljud tycker du inte om?', 'Har du varit på en konsert där en telefon började låta?', 'Har du sett ett fågelbord i Japan eller i Sverige?', 'Var är det tystast där du bor?'])
v4(131, 'ljud-pa-konsert-och-i-naturen', 'Ljud på konsert och i naturen', 'コンサートと{自然|しぜん}の{中|なか}の{音|おと}',
   'Lär dig beskriva hur något låter – om ett ljud är klart och vackert, för högt eller långsamt försvinner – och berätta om små saker du ser i naturen en sommardag.',
   '{音|おと}が{澄|す}んできれいか、うるさすぎるか、ゆっくり{消|き}えていくかなど、{音|おと}の{様子|ようす}を{表|あらわ}し、{夏|なつ}の{日|ひ}に{自然|しぜん}の{中|なか}で{見|み}る{小|ちい}さなものについて{話|はな}せるようになります。',
   'B2', reading, conv, tags=['musik', 'natur', 'fritid'])

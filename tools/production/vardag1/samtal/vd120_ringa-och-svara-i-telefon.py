import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.utropstecken.1', defSv='Ett tecken som man sätter efter en mening för att visa en stark känsla, till exempel att man är glad eller arg.',
    defJa='うれしい{気持|きも}ちや{怒|おこ}っている{気持|きも}ちなど、{強|つよ}い{気持|きも}ちを{示|しめ}すために{文|ぶん}の{後|あと}につける{記号|きごう}。')
reading = ('Mormor ringer på födelsedagen', [
 'I dag fyller Simon trettio år. Hans mormor Ingrid vill gratulera honom. Hon tar fram sin gamla telefonbok, slår ett nummer och väntar. Efter tre ringsignaler svarar en man.',
 '– Hej, vem talar jag med? frågar Ingrid. – Det här är Lars, säger mannen. – Oj, förlåt! Jag har visst ringt fel. Ingrid ser i boken igen. Hon hade tryckt på en sjua i stället för en etta.',
 'Hon ringer det rätta numret. – Det är upptaget, säger hon för sig själv. Simon pratar redan med någon annan. Ingrid väntar en stund och försöker igen. Nu hörs bara en röst som säger att hon kan lämna ett meddelande. – Ring upp mig när du kan, säger hon.',
 'Simon är på jobbet och sitter mitt i ett möte. Plötsligt hörs hans ringsignal, en rolig liten sång. Alla tittar på honom. Han ser att det är mormor och säger: – Förlåt, jag måste ta ett samtal. Han går ut ur rummet och svarar i telefon.',
 '– Grattis, min vän! säger Ingrid. Telefonsamtalet blir kort, men Simon blir glad. På kvällen skickar han ett sms till sin mormor: ”Tack för att du ringde, mormor!!!” Ingrid skrattar åt de tre utropstecknen.'],
 [ch('q1', 'detail', 'Varför svarar Lars i telefon?', ['Ingrid har ringt fel', 'Lars är Simons vän', 'Simon har ett nytt nummer', 'Lars arbetar med Simon'],
     '– Oj, förlåt! Jag har visst ringt fel.', 'イングリッドは{番号|ばんごう}を{押|お}し{間違|まちが}えて、ラーシュに{電話|でんわ}してしまいました。'),
  tf('q2', 'usage', '”Det är upptaget” betyder här att Simon redan pratar i telefon.', True,
     'Simon pratar redan med någon annan.', '「{話|はな}し{中|ちゅう}」とは、シモンがすでにほかの{人|ひと}と{電話|でんわ}で{話|はな}しているということです。'),
  ch('q3', 'detail', 'Var är Simon när mormor ringer?', ['I ett möte på jobbet', 'Hemma i köket', 'På en buss', 'Hos Lars'],
     'Simon är på jobbet och sitter mitt i ett möte.', 'シモンは{職場|しょくば}で{会議|かいぎ}の{最中|さいちゅう}です。'),
  ch('q4', 'usage', 'Varför säger Simon ”jag måste ta ett samtal”?', ['Han är mitt i något annat', 'Han har ringt fel', 'Han vill inte prata med mormor', 'Telefonen är upptagen'],
     '– Förlåt, jag måste ta ett samtal.', '「ta ett samtal」は、ほかのことをしている{途中|とちゅう}で{電話|でんわ}に{出|で}るときに{使|つか}います。'),
  tf('q5', 'inference', 'Simon blir glad för att mormor ringde.', True,
     '”Tack för att du ringde, mormor!!!”', 'ビックリマークを3つつけて「{電話|でんわ}してくれてありがとう」と{書|か}いているので、うれしかったことがわかります。')])
conv = ('Du ska ringa till en vän, ett företag eller en släkting. Ni pratar om hur ett telefonsamtal går till.',
 ['Vad säger du först när du svarar i telefon?', 'Har du någon gång ringt fel? Vad hände?',
  'Vilken ringsignal har du på din mobil?', 'När skickar du hellre ett sms än ringer? Använder du utropstecken?'])
vd(120, 'ringa-och-svara-i-telefon', 'Ringa och svara i telefon', '{電話|でんわ}をかける・{電話|でんわ}に{出|で}る',
   'Lär dig ringa ett samtal, fråga vem du pratar med, säga att du har ringt fel och be någon ringa tillbaka.',
   '{電話|でんわ}をかけ、{相手|あいて}が{誰|だれ}かをたずね、{間違|まちが}い{電話|でんわ}だったと{伝|つた}え、かけ{直|なお}してもらうよう{頼|たの}めるようになります。',
   'A2', reading, conv, tags=['samtal', 'telefon'])

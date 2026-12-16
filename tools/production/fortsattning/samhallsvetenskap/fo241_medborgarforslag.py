import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
reading = ('Ett förslag om ett farthinder', [
 'Den kommunala självstyrelsen betyder att kommunen själv bestämmer över många lokala frågor. Hur kommunen ska vara ordnad står i kommunallagen. Där står också att kommunfullmäktige kan låta invånarna lämna egna förslag.',
 'En kvinna bor vid en gata där bilarna kör fort, och hon är orolig för barnen som går till skolan. Hon vill att kommunen bygger ett farthinder. Därför skriver hon ett e-förslag på kommunens webbplats. Hon skriver en kort motivering: många barn går över gatan varje morgon.',
 'Under fyra veckor kan andra invånare stödja förslaget på internet. Hennes granne samlar också in en underskrift från varje familj i huset. Efter en månad har förslaget fått stöd av över hundra personer.',
 'Innan politikerna bestämmer sig ordnar kommunen en medborgardialog. Tjänstemän och politiker går längs gatan tillsammans med dem som bor där och lyssnar på vad de tycker.',
 'Till slut får förslagsställaren ett besked i ett brev. Nämnden har valt att bifalla förslaget, och farthindret ska byggas till hösten. Kvinnan är glad att hennes idé har blivit verklighet.'],
 [ch('q1', 'detail', 'Var står det hur kommunen ska vara ordnad?', ['I kommunallagen', 'I ett e-förslag', 'I ett brev från nämnden', 'På kommunens webbplats'],
     'Hur kommunen ska vara ordnad står i kommunallagen.', '{自治体|じちたい}の{組織|そしき}のしかたは{地方自治法|ちほうじちほう}に{書|か}かれています。'),
  ch('q2', 'detail', 'Vad skriver kvinnan i sin motivering?', ['Att många barn går över gatan varje morgon', 'Att hon vill flytta', 'Att bilarna är för dyra', 'Att grannen har samlat underskrifter'],
     'Hon skriver en kort motivering: många barn går över gatan varje morgon.', '{理由|りゆう}は、{毎朝|まいあさ}たくさんの{子|こ}どもが{道|みち}を{渡|わた}ることです。'),
  tf('q3', 'detail', 'Politikerna lyssnar på invånarna innan de bestämmer sig.', True,
     'Innan politikerna bestämmer sig ordnar kommunen en medborgardialog.', '{政治家|せいじか}は{決|き}める{前|まえ}に{住民対話|じゅうみんたいわ}を{開|ひら}きます。'),
  ch('q4', 'usage', 'Vad betyder det att nämnden väljer att bifalla förslaget?', ['Nämnden säger ja till förslaget', 'Nämnden säger nej till förslaget', 'Nämnden skjuter upp förslaget', 'Nämnden skickar förslaget till domstolen'],
     'Nämnden har valt att bifalla förslaget, och farthindret ska byggas till hösten.', '「bifalla」は{提案|ていあん}に「はい」と{言|い}うことなので、{減速帯|げんそくたい}が{作|つく}られます。'),
  tf('q5', 'inference', 'Kvinnan får aldrig veta vad som händer med förslaget.', False,
     'Till slut får förslagsställaren ett besked i ett brev.', '{最後|さいご}に、{提案者|ていあんしゃ}は{手紙|てがみ}で{知|し}らせを{受|う}け{取|と}ります。')])
conv = ('Du vill att kommunen ska göra något i ditt område, och du pratar med en granne om att lämna ett förslag.',
 ['Vad skulle du vilja föreslå för ditt område?', 'Hur skulle du motivera förslaget?',
  'Skulle du hellre skriva ett e-förslag eller samla underskrifter? Varför?', 'Tycker du att invånarna har tillräckligt inflytande i kommunen?'])
fo(241, 'medborgarforslag', 'Medborgarförslag', '{住民提案|じゅうみんていあん}',
   'Lär dig berätta hur ett medborgarförslag går till, från motivering och underskrifter till besked från kommunen.',
   '{住民提案|じゅうみんていあん}が、{理由|りゆう}の{説明|せつめい}や{署名|しょめい}から{自治体|じちたい}の{返事|へんじ}まで、どのように{進|すす}むかを{話|はな}せるようになります。',
   'C1', reading, conv, tags=['politik', 'kommun'])

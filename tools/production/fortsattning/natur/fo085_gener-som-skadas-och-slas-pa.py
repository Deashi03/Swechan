import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.hudcancer.1', explanation={
 'sv': 'Hudcancer kan uppstå när UV-strålning skadar DNA:t i hudens celler. Den farligaste formen syns ofta som en mörk fläck på huden som växer eller ändrar färg och form. Därför är det bra att skydda sig mot solen och att visa en läkare om en fläck förändras.',
 'ja': '{皮膚|ひふ}がんは、{紫外線|しがいせん}が{皮膚|ひふ}の{細胞|さいぼう}のDNAを{傷|きず}つけることで{起|お}こることがあります。もっとも{危険|きけん}な{種類|しゅるい}は、{大|おお}きくなったり{色|いろ}や{形|かたち}が{変|か}わったりする{肌|はだ}の{黒|くろ}いしみとして{現|あらわ}れることがよくあります。だから、{日光|にっこう}から{肌|はだ}を{守|まも}り、しみが{変化|へんか}したら{医師|いし}に{見|み}せることが{大切|たいせつ}です。'})
fix('s.cancerframkallande.1', explanation={
 'sv': 'Ett ämne som är cancerframkallande kan göra att man får cancer, ofta efter många år. Exempel är tobaksrök och vissa kemikalier. På förpackningar med cancerframkallande kemikalier finns en särskild varningssymbol.',
 'ja': '{発|はつ}がん{性|せい}の{物質|ぶっしつ}は、{多|おお}くの{場合|ばあい}{何年|なんねん}もたってから、がんの{原因|げんいん}になることがあります。タバコの{煙|けむり}や{一部|いちぶ}の{化学薬品|かがくやくひん}がその{例|れい}です。{発|はつ}がん{性|せい}のある{化学薬品|かがくやくひん}の{容器|ようき}には、{特別|とくべつ}な{警告|けいこく}マークがついています。'})
fix('s.miljögift.1', examples=[
 {'sv': 'Miljögifter i havet gjorde fåglarna sjuka.', 'ja': '{海|うみ}の{有害化学物質|ゆうがいかがくぶっしつ}のせいで、{鳥|とり}たちが{病気|びょうき}になりました。'},
 {'sv': 'Forskarna mäter hur mycket miljögifter det finns i fisken.', 'ja': '{研究者|けんきゅうしゃ}たちは、{魚|さかな}の{中|なか}にどのくらい{有害化学物質|ゆうがいかがくぶっしつ}があるかを{測|はか}っています。'}],
 explanation={
 'sv': 'Ett miljögift är ett farligt ämne från till exempel jordbruk eller fabriker som hamnar i naturen och stannar kvar där länge. Kända exempel är DDT och PCB. Gifterna samlas i djuren, särskilt i djur som äter andra djur, till exempel stora fåglar som äter fisk.',
 'ja': '「miljögift」は、{農業|のうぎょう}や{工場|こうじょう}などから{自然|しぜん}の{中|なか}に{出|で}て、{長|なが}い{間|あいだ}{残|のこ}る{危険|きけん}な{物質|ぶっしつ}です。DDTやPCBがよく{知|し}られた{例|れい}です。こうした{物質|ぶっしつ}は{動物|どうぶつ}の{体|からだ}にたまり、{特|とく}に{魚|さかな}を{食|た}べる{大|おお}きな{鳥|とり}のように、ほかの{動物|どうぶつ}を{食|た}べる{動物|どうぶつ}に{多|おお}く{集|あつ}まります。'})
fix('s.röntgen.1', defSv='En undersökning där man tar bilder av skelettet eller andra delar inne i kroppen.',
 defJa='{放射線|ほうしゃせん}で{骨|ほね}や{体|からだ}の{中|なか}の{写真|しゃしん}を{撮|と}る{検査|けんさ}。')
fix('s.albino.1', defSv='Ett djur eller en människa som på grund av en ärftlig förändring inte kan bilda pigment, så att hud och hår blir mycket ljusa.')
fix('s.genuttryck.1', examples=[
 {'sv': 'Mat och ålder kan påverka genuttrycket.', 'ja': '{食|た}べ{物|もの}や{年齢|ねんれい}は、{遺伝子発現|いでんしはつげん}に{影響|えいきょう}することがあります。'},
 {'sv': 'Genuttrycket är olika i olika sorters celler.', 'ja': '{遺伝子発現|いでんしはつげん}は、{細胞|さいぼう}の{種類|しゅるい}によって{違|ちが}います。'}])
fix('s.bukspottkörtel.1', examples=[
 {'sv': 'Bukspottkörteln ligger bakom magsäcken.', 'ja': '{膵臓|すいぞう}は{胃|い}の{後|うし}ろにあります。'},
 {'sv': 'Om bukspottkörteln inte gör tillräckligt med insulin blir blodsockret för högt.', 'ja': '{膵臓|すいぞう}が{十分|じゅうぶん}なインスリンをつくらないと、{血糖値|けっとうち}が{高|たか}くなりすぎます。'}])
reading = ('Gener som skadas och gener som slås på', [
 'Våra gener kan påverkas på två sätt. De kan skadas, så att det blir en mutation. Men en frisk gen kan också vara på eller av. I den här texten ska vi titta på båda.',
 'Många saker kan skada DNA:t. UV-strålning från solen är ett exempel, och för mycket sol ökar risken för hudcancer. Ämnen som är cancerframkallande, till exempel tobaksrök och vissa miljögifter, kan också skada generna. Även röntgen ger en liten risk, men den är mycket liten om man bara tar några bilder.',
 'En mutation kan också göra att en gen inte fungerar alls. En albino har en sådan mutation i en gen som behövs för att bilda pigment. Därför blir hud och hår mycket ljusa.',
 'Alla celler i kroppen har samma DNA, men de använder olika gener. Det kallas genuttryck. Celler i bukspottkörteln har till exempel slagit på genen för insulin, men det har inte cellerna i huden. Kroppen kan reglera vilka gener som är aktiva, ofta med hjälp av hormoner.',
 'Ett tydligt exempel är puberteten. Då ökar mängden av vissa hormoner, och de slår på gener som får kroppen att växa och förändras.'],
 [ch('q1', 'detail', 'Vad ökar risken för hudcancer, enligt texten?', ['För mycket sol', 'För mycket insulin', 'Puberteten', 'Pigment'],
     'UV-strålning från solen är ett exempel, och för mycket sol ökar risken för hudcancer.', '{日光|にっこう}を{浴|あ}びすぎると、{皮膚|ひふ}がんのリスクが{高|たか}くなります。'),
  tf('q2', 'detail', 'Röntgen ger en mycket stor risk för cancer.', False,
     'Även röntgen ger en liten risk, men den är mycket liten om man bara tar några bilder.', '{何枚|なんまい}か{撮|と}るだけなら、レントゲンのリスクはとても{小|ちい}さいです。'),
  ch('q3', 'inference', 'Varför har en albino mycket ljus hud och ljust hår?', ['En gen för pigment fungerar inte', 'Den har fått för mycket sol', 'Den har för mycket insulin', 'Den är i puberteten'],
     'En albino har en sådan mutation i en gen som behövs för att bilda pigment.', '{色素|しきそ}をつくるのに{必要|ひつよう}な{遺伝子|いでんし}がはたらかないからです。'),
  ch('q4', 'usage', 'Vad betyder genuttryck?', ['Vilka gener cellen använder', 'Att en gen skadas', 'Att man ärver en gen', 'Att DNA:t kopieras'],
     'Alla celler i kroppen har samma DNA, men de använder olika gener. Det kallas genuttryck.', '{遺伝子発現|いでんしはつげん}とは、{細胞|さいぼう}がどの{遺伝子|いでんし}を{使|つか}っているかということです。'),
  tf('q5', 'inference', 'Hormoner kan påverka vilka gener som är aktiva.', True,
     'Kroppen kan reglera vilka gener som är aktiva, ofta med hjälp av hormoner.', 'ホルモンは、どの{遺伝子|いでんし}がはたらくかを{調節|ちょうせつ}することがあります。')])
conv = ('Ni pratar om vad som kan påverka våra gener.',
 ['Vad gör du för att undvika för mycket sol?', 'Vilka miljögifter har du hört talas om i Japan eller i Sverige?',
  'Hur mycket tror du att våra gener bestämmer över vår hälsa?', 'Vad minns du av hur din kropp förändrades i puberteten?'])
fo(85, 'gener-som-skadas-och-slas-pa', 'Gener som skadas och slås på', '{傷|きず}つく{遺伝子|いでんし}とはたらき{始|はじ}める{遺伝子|いでんし}',
   'Lär dig förklara vad som kan skada generna och orsaka cancer, och hur kroppen reglerar vilka gener som är aktiva i olika celler.',
   '{何|なに}が{遺伝子|いでんし}を{傷|きず}つけてがんの{原因|げんいん}になるか、そして{体|からだ}がそれぞれの{細胞|さいぼう}でどの{遺伝子|いでんし}をはたらかせるかをどのように{調節|ちょうせつ}しているかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['natur', 'biologi', 'genetik'])

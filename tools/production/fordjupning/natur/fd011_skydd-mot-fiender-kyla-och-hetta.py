import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.mimikry.1', examples=[
 {'sv': 'När en ofarlig insekt har samma varningsfärg som en farlig insekt kallas det mimikry.', 'ja': '{害|がい}のない{虫|むし}が、{危険|きけん}な{虫|むし}と{同|おな}じ{警告色|けいこくしょく}をしていることを{擬態|ぎたい}と{言|い}います。'},
 {'sv': 'Många ofarliga flugor skyddar sig genom mimikry.', 'ja': '{害|がい}のない{多|おお}くのハエは、{擬態|ぎたい}によって{身|み}を{守|まも}っています。'}],
 explanation={'sv': 'Mimikry betyder att en art härmar en annan art. Vissa flugor är ofarliga, men de har samma färger som en geting. Fåglar som har lärt sig att getingar är farliga låter därför också flugorna vara.',
  'ja': '「mimikry」は、ある{種|しゅ}が{別|べつ}の{種|しゅ}をまねることです。{害|がい}のないハエの{中|なか}には、スズメバチの{仲間|なかま}と{同|おな}じ{色|いろ}をしているものがいます。そのため、ハチが{危険|きけん}だと{学|まな}んだ{鳥|とり}は、そのハエにも{手|て}を{出|だ}しません。'})
fix('s.vinterpäls.1', defSv='Det tjocka hår som många djur får på hösten och har under vintern.')
fix('s.torktålig.1', examples=[
 {'sv': 'Bönderna provar nya torktåliga sorter av vete.', 'ja': '{農家|のうか}は{乾燥|かんそう}に{強|つよ}い{新|あたら}しい{小麦|こむぎ}の{品種|ひんしゅ}を{試|ため}しています。'},
 {'sv': 'Olivträd är torktåliga och behöver lite vatten.', 'ja': 'オリーブの{木|き}は{乾燥|かんそう}に{強|つよ}く、{水|みず}をあまり{必要|ひつよう}としません。'}])
reading = ('Att överleva där man lever', [
 'Alla arter är anpassade till miljön där de lever. Det betyder att de har egenskaper som hjälper dem att överleva just där. En del anpassningar skyddar mot fiender, andra mot kyla eller hetta.',
 'Vissa djur gömmer sig, men andra vill synas. En geting har gula och svarta ränder. Det är en varningsfärg som säger till fåglar: ”Ät inte mig, jag kan sticka!” En fågel som en gång har blivit stucken lär sig att låta getingar vara.',
 'Blomflugan har nästan samma färger som en geting, men den är en ofarlig fluga och kan inte sticka. Ändå låter många fåglar den vara, eftersom de tror att den är farlig. Det kallas mimikry: en ofarlig art härmar en farlig art och får därför vara i fred.',
 'I norr är kylan det stora problemet. Fjällräven får en tjock och vit vinterpäls på hösten. Den håller värmen och gör att räven inte syns i snön. Björnen äter mycket på hösten och får ett tjockt fettlager, som den lever på under vintern. Vargen sover inte på vintern. Den jagar i grupp, och tack vare sin tjocka vinterpäls klarar den mycket kalla nätter.',
 'I öknen är det tvärtom. Där kan sanden bli kokhet mitt på dagen, och det kan gå månader utan regn. Därför är många växter torktåliga. En kaktus har inga vanliga blad utan taggar, och den sparar vatten i sin tjocka stam. Många djur i öknen är ute på natten, när det är svalare.'],
 [ch('q1', 'detail', 'Vad säger getingens gula och svarta ränder till fåglar?', ['Att den är farlig att äta', 'Att den är ofarlig', 'Att den letar efter blommor', 'Att den är sjuk'],
     'Det är en varningsfärg som säger till fåglar: ”Ät inte mig, jag kan sticka!”', 'スズメバチのしま{模様|もよう}は、{鳥|とり}に「{刺|さ}すから{食|た}べないで」と{知|し}らせる{警告色|けいこくしょく}です。'),
  tf('q2', 'detail', 'Blomflugan kan sticka precis som en geting.', False,
     'Blomflugan har nästan samma färger som en geting, men den är en ofarlig fluga och kan inte sticka.', 'ハナアブはスズメバチに{似|に}た{色|いろ}をしていますが、{害|がい}のないハエで、{刺|さ}すことはできません。'),
  ch('q3', 'usage', 'Vilket ord beskriver en växt som klarar långa perioder utan regn?', ['Torktålig', 'Kokhet', 'Ofarlig', 'Tjock'],
     'Därför är många växter torktåliga.', '{雨|あめ}がなくても{長|なが}く{生|い}きられる{植物|しょくぶつ}は「torktålig（{乾燥|かんそう}に{強|つよ}い）」と{言|い}います。'),
  ch('q4', 'inference', 'Hur hjälper den vita färgen fjällräven på vintern?', ['Räven syns inte i snön', 'Fåglarna ser räven bättre', 'Räven blir varmare i solen', 'Räven liknar en varg'],
     'Den håller värmen och gör att räven inte syns i snön.', '{白|しろ}い{冬毛|ふゆげ}は{体|からだ}を{温|あたた}かく{保|たも}ち、{雪|ゆき}の{中|なか}でキツネを{目立|めだ}たなくします。'),
  tf('q5', 'inference', 'Många djur i öknen undviker hettan mitt på dagen.', True,
     'Många djur i öknen är ute på natten, när det är svalare.', '{砂漠|さばく}の{多|おお}くの{動物|どうぶつ}は、{涼|すず}しい{夜|よる}に{活動|かつどう}します。')])
conv = ('Ni pratar om hur djur och växter klarar sig i olika miljöer.',
 ['Vilka djur med varningsfärg känner du till?', 'Hur klarar sig djuren i Japan på vintern?',
  'Har du sett vargar eller björnar i naturen? Var?', 'Vilka växter skulle klara sig bra i en mycket torr trädgård?'])
fd(11, 'skydd-mot-fiender-kyla-och-hetta', 'Skydd mot fiender, kyla och hetta', '{敵|てき}・{寒|さむ}さ・{暑|あつ}さから{身|み}を{守|まも}る',
   'Lär dig förklara hur djur och växter skyddar sig mot fiender, kyla och torka, och vad som skiljer en varningsfärg från att härma en annan art.',
   '{動物|どうぶつ}や{植物|しょくぶつ}が{敵|てき}や{寒|さむ}さ、{乾燥|かんそう}からどのように{身|み}を{守|まも}るか、また{警告色|けいこくしょく}とほかの{種|しゅ}をまねることの{違|ちが}いを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'evolution', 'anpassning'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.yrkande.2', explanation={
    'sv': 'I en rättegång säger varje part vad den vill att domstolen ska besluta. Det kallas yrkande. Åklagaren kan till exempel yrka att den tilltalade ska dömas till ett hårt straff, och försvaret kan yrka att personen ska frias. I ett brottmål får domstolen bara döma för det som åklagaren har tagit upp.',
    'ja': '{裁判|さいばん}では、それぞれの{当事者|とうじしゃ}が、{裁判所|さいばんしょ}に{何|なに}を{決|き}めてほしいかを{述|の}べます。これを「yrkande」と{言|い}います。たとえば{検察官|けんさつかん}は{被告人|ひこくにん}を{重|おも}い{刑|けい}にするよう{求|もと}め、{弁護側|べんごがわ}は{無罪|むざい}を{求|もと}めます。{刑事事件|けいじじけん}では、{裁判所|さいばんしょ}は{検察官|けんさつかん}が{取|と}り{上|あ}げた{行為|こうい}についてだけ{判決|はんけつ}を{下|くだ}せます。'})
fix('s.tilltalad.1', defSv='Som en åklagare har fört till domstol, eftersom personen är misstänkt för ett brott. Oftast: den tilltalade.')
reading = ('Två personer i samma rättssal', [
 'Lina blev slagen på en buss i höstas och är alltså ett brottsoffer. Nu ska mannen som är misstänkt för det ställas inför rätta. I rättegången är Lina målsägande och mannen den tilltalade. Hon är fortfarande rädd för att träffa honom igen.',
 'Lina har fått ett målsägandebiträde, en advokat som ska företräda henne. – Du behöver inte betala något, säger advokaten. Jag kan också begära ersättning för det du har varit med om. Linas mamma följer med som stödperson.',
 'Innan rättegången börjar visar ett vittnesstöd Lina rättssalen. – Om du inte vill sitta i samma rum som den tilltalade kan du sitta i ett annat rum och synas på en skärm, säger hon. Lina bestämmer sig för att sitta i rättssalen ändå.',
 'Den tilltalade har inställt sig, men han erkänner inte. Han nekar till att ha slagit Lina och förnekar att han ens var på bussen. Hans advokat påminner om oskuldspresumtionen: han är oskyldig tills domstolen har bestämt något annat.',
 'Åklagaren yrkar att mannen ska dömas, och Linas advokat lägger fram hennes yrkande om ersättning. Men ett av vittnena har inte kommit, så domaren bestämmer att rättegången ska fortsätta nästa vecka. – Jag hade hoppats att det skulle vara över i dag, säger Lina. Men nu har jag i alla fall berättat vad som hände.'],
 [ch('q1', 'detail', 'Vem följer med Lina som stödperson?', ['Hennes mamma', 'Hennes advokat', 'Ett vittne', 'Domaren'],
     'Linas mamma följer med som stödperson.', 'リナのお{母|かあ}さんです。'),
  ch('q2', 'usage', 'Vad gör den tilltalade när han förnekar det Lina säger?', ['Han säger att han inte ens var på bussen', 'Han erkänner allt', 'Han kommer inte till rättegången', 'Han ber om ursäkt'],
     'Han nekar till att ha slagit Lina och förnekar att han ens var på bussen.', '{否認|ひにん}して、バスに{乗|の}っていたことさえ{否定|ひてい}しています。'),
  ch('q3', 'inference', 'Varför ska rättegången fortsätta nästa vecka?', ['Ett vittne har inte kommit', 'Lina är sjuk', 'Den tilltalade har erkänt', 'Advokaten har inte tid'],
     'Men ett av vittnena har inte kommit, så domaren bestämmer att rättegången ska fortsätta nästa vecka.', '{証人|しょうにん}の{一人|ひとり}が{来|こ}なかったからです。'),
  tf('q4', 'detail', 'Lina måste betala sitt målsägandebiträde själv.', False,
     'Du behöver inte betala något, säger advokaten.', '{被害者代理人|ひがいしゃだいりにん}の{費用|ひよう}を{払|はら}う{必要|ひつよう}はありません。'),
  tf('q5', 'inference', 'Lina valde att sitta i samma rum som den tilltalade.', True,
     'Lina bestämmer sig för att sitta i rättssalen ändå.', '{結局|けっきょく}、リナは{法廷|ほうてい}に{座|すわ}ることにしました。')])
conv = ('Ni pratar om hur det är att vara målsägande eller tilltalad i en rättegång.',
 ['Vad tror du är svårast för en målsägande i en rättegång?', 'Är det bra att man kan sitta i ett annat rum under rättegången? Varför?',
  'Varför är oskuldspresumtionen viktig, också för tidningar och sociala medier?', 'Vilket stöd tycker du att brottsoffer borde få?'])
fd(127, 'malsagande-och-tilltalad', 'Målsägande och tilltalad', '{被害者|ひがいしゃ}と{被告人|ひこくにん}',
   'Lär dig förklara vilka roller målsäganden och den tilltalade har i en rättegång, vilket stöd ett brottsoffer kan få och vad oskuldspresumtionen betyder.',
   '{裁判|さいばん}で{被害者|ひがいしゃ}と{被告人|ひこくにん}がどんな{役割|やくわり}を{持|も}つか、{犯罪被害者|はんざいひがいしゃ}が{受|う}けられる{支援|しえん}、そして{推定無罪|すいていむざい}の{原則|げんそく}の{意味|いみ}を{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['juridik', 'domstol'])

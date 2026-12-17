import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Nilen och människorna längs floden', [
 'Nilen är en av världens längsta floder. Den består av två stora floder: Vita Nilen, som kommer från Victoriasjön, och Blå Nilen, som kommer från höglandet i Etiopien. Vid sammanflödet i Khartoum i Sudan möts de och fortsätter som en enda flod norrut genom öknen till Medelhavet.',
 'Mellan Khartoum och Assuan i Egypten finns sex katarakter, ställen där vattnet rinner snabbt över stenar och klippor. Där kunde båtarna inte åka förbi, och därför blev katarakterna ofta gränser mellan olika riken.',
 'Förr steg Nilen varje sommar och lämnade ett lager av svart och bördigt slam på marken. Floddalen är på många ställen bara några kilometer bred, och på båda sidor finns öken. Därför bodde nästan alla människor nära vattnet, där man kunde odla. År 1970 blev Assuandammen klar. Bakom den bildades Nassersjön, en av världens största konstgjorda sjöar. Dammen ger el och stoppar översvämningarna, men nu kommer slammet inte längre ut på åkrarna.',
 'Sahara har inte alltid varit en öken. På klippor mitt i öknen finns hällmålningar som visar kor, människor och djur som behöver vatten. De målades för flera tusen år sedan, när det regnade mer och det fanns gräs där.',
 'I dag har den afrikanska kontinenten den snabbaste befolkningstillväxten i världen, eftersom många familjer får flera barn. Det mest folkrika landet är Nigeria, ett kustland i Västafrika. Egypten är också mycket folkrikt, och där bor nästan alla fortfarande i floddalen och vid kusten.'],
 [ch('q1', 'detail', 'Var möts Vita och Blå Nilen?', ['I Khartoum', 'I Assuan', 'Vid Victoriasjön', 'Vid Medelhavet'],
     'Vid sammanflödet i Khartoum i Sudan möts de och fortsätter som en enda flod norrut genom öknen till Medelhavet.', '{白|しろ}ナイルと{青|あお}ナイルはスーダンのハルツームで{合流|ごうりゅう}します。'),
  ch('q2', 'inference', 'Varför blev katarakterna ofta gränser mellan riken?', ['Båtarna kunde inte åka förbi dem', 'Där fanns mycket slam', 'Där bodde inga människor', 'Där började öknen'],
     'Där kunde båtarna inte åka förbi, och därför blev katarakterna ofta gränser mellan olika riken.', '{船|ふね}が{通|とお}れなかったので、{急流|きゅうりゅう}が{国|くに}と{国|くに}の{境界|きょうかい}になりました。'),
  tf('q3', 'detail', 'Efter Assuandammen kommer slammet fortfarande ut på åkrarna.', False,
     'Dammen ger el och stoppar översvämningarna, men nu kommer slammet inte längre ut på åkrarna.', 'ダムができてから、{泥|どろ}は{畑|はたけ}に{届|とど}かなくなりました。'),
  ch('q4', 'usage', 'Vad kallas en sjö som har bildats bakom en damm?', ['En konstgjord sjö', 'En floddal', 'Ett sammanflöde', 'En katarakt'],
     'Bakom den bildades Nassersjön, en av världens största konstgjorda sjöar.', 'ダムの{後|うし}ろにできた{湖|みずうみ}は「konstgjord sjö（{人造湖|じんぞうこ}）」です。'),
  tf('q5', 'inference', 'Hällmålningarna visar att det har funnits mer vatten i Sahara.', True,
     'De målades för flera tusen år sedan, när det regnade mer och det fanns gräs där.', '{岩絵|いわえ}は、{雨|あめ}が{多|おお}く{草|くさ}があった{数千年前|すうせんねんまえ}に{描|か}かれました。')])
conv = ('Ni pratar om floder, dammar och människor i Afrika.',
 ['Vilken stor flod i världen skulle du vilja resa längs? Varför?', 'Vad är bra och dåligt med att bygga stora dammar?',
  'Finns det någon stad i Japan som ligger vid ett sammanflöde?', 'Vad tror du att den snabba befolkningstillväxten betyder för Afrikas städer?'])
F = [('Vita och Blå Nilen flyter samman vid Khartoum. Mellan Khartoum och Assuan finns sex katarakter.', 'Encyclopaedia Britannica, ”Nile River”', 'aldrig'),
     ('Assuandammen (Höga dammen) blev klar 1970 och bildade Nassersjön; dammen stoppade de årliga översvämningarna och slammet stannar i sjön.', 'Encyclopaedia Britannica, ”Aswan High Dam”', 'aldrig'),
     ('Hällmålningar i Sahara (till exempel i Tassili n’Ajjer) visar boskap och djur från en tid då klimatet var fuktigare.', 'UNESCO, ”Tassili n’Ajjer”', 'aldrig'),
     ('Afrika har den snabbaste befolkningstillväxten bland världsdelarna, och Nigeria är Afrikas folkrikaste land.', 'FN, World Population Prospects', 'årligen')]
fd(451, 'floder-sjoar-och-manniskor-i-afrika', 'Floder, sjöar och människor i Afrika', 'アフリカの{川|かわ}と{湖|みずうみ}と{人々|ひとびと}',
   'Lär dig beskriva hur Nilen och andra vatten har format livet för människorna i Afrika, förr och i dag.',
   'ナイル{川|がわ}などの{水|みず}が、{昔|むかし}と{今|いま}のアフリカの{人々|ひとびと}の{暮|く}らしをどのように{形|かたち}づくってきたかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['geografi', 'afrika'], factSources=F)

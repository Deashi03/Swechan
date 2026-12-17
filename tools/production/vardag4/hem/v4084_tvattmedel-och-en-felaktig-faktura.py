import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('Paketet som aldrig kom', [
 'Ida har känslig hud, så hon köper bara parfymfritt tvättmedel. I mars beställer hon flera saker från en butik på nätet: en stor flaska tvättmedel med mätlock, en ask tvättkapslar och en bit gallsåpa för fläckar.',
 'Paketet kommer inte. Efter två veckor får Ida i stället en faktura. Hon ringer butiken. Det visar sig att adressetiketten på paketet hade fel husnummer, så paketet kom till fel person.',
 'En månad senare kommer ett brev. Om hon inte betalar fakturan går ärendet till inkasso. Ida blir arg. Hon skriver till butiken och förklarar allt igen. Hon skickar också en bild på adressen i sin beställning.',
 'Efter några dagar svarar butiken. Ida får rätt: felet var deras, och hon behöver inte betala. De skickar ett nytt paket och en liten flaska mjukgörande sköljmedel som en present.',
 'När paketet kommer läser Ida noga på flaskan. Där står det hur man ska dosera tvättmedlet: ett mätlock för en vanlig tvätt. – Om man överdoserar blir kläderna inte renare, säger hennes mamma i telefon. De blir bara stela, och huden kan börja klia.'],
 [ch('q1', 'detail', 'Varför köper Ida parfymfritt tvättmedel?', ['Hon har känslig hud.', 'Det är billigare.', 'Hon tycker om lukten.', 'Mamma säger att hon ska göra det.'],
     'Ida har känslig hud, så hon köper bara parfymfritt tvättmedel.', '{肌|はだ}が{敏感|びんかん}なので、{無香料|むこうりょう}の{洗剤|せんざい}だけを{買|か}います。'),
  ch('q2', 'detail', 'Varför kom paketet inte fram?', ['Adressetiketten hade fel husnummer.', 'Butiken glömde skicka det.', 'Ida var inte hemma.', 'Paketet var för stort.'],
     'Det visar sig att adressetiketten på paketet hade fel husnummer, så paketet kom till fel person.', '{宛名|あてな}ラベルの{番地|ばんち}が{間違|まちが}っていたので、{別|べつ}の{人|ひと}に{届|とど}きました。'),
  ch('q3', 'usage', 'Vad betyder det att ärendet går till inkasso?', ['Ett annat företag försöker få in pengarna.', 'Butiken skickar ett nytt paket.', 'Ida får pengarna tillbaka.', 'Polisen tar hand om det.'],
     'Om hon inte betalar fakturan går ärendet till inkasso.', '「inkasso」は、{払|はら}われていないお{金|かね}を{専門|せんもん}の{会社|かいしゃ}が{回収|かいしゅう}しようとすることです。'),
  tf('q4', 'detail', 'Ida måste till slut betala fakturan.', False,
     'Ida får rätt: felet var deras, och hon behöver inte betala.', '{店|みせ}の{間違|まちが}いだと{認|みと}められたので、{払|はら}わなくていいです。'),
  tf('q5', 'inference', 'Mer tvättmedel än det står på flaskan gör inte kläderna renare.', True,
     '– Om man överdoserar blir kläderna inte renare, säger hennes mamma i telefon.', '{入|い}れすぎても{服|ふく}はきれいにならず、かたくなるだけです。')])
conv = ('Ni pratar om tvättmedel och om problem med beställningar.',
 ['Vilket tvättmedel använder du? Varför?', 'Har ett paket till dig någon gång kommit fel?',
  'Vad gör du om du får en faktura som du tycker är fel?', 'Hur mycket tvättmedel brukar du ta?'])
v4(84, 'tvattmedel-och-en-felaktig-faktura', 'Tvättmedel och en felaktig faktura', '{洗剤|せんざい}と{間違|まちが}った{請求書|せいきゅうしょ}',
   'Lär dig välja och dosera tvättmedel och förklara för ett företag att en faktura är fel.',
   '{洗剤|せんざい}を{選|えら}んで{量|りょう}を{計|はか}り、{請求書|せいきゅうしょ}が{間違|まちが}っていることを{会社|かいしゃ}に{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['vardag', 'tvätt', 'ekonomi'])

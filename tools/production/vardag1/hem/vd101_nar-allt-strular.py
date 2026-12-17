import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Tåget till Göteborg', [
 'Oskar ska åka tåg till Göteborg för att äta middag med sin mamma. Hon fyller sextio år. Tåget går klockan tre, och allt går enligt plan – tills han ska gå hemifrån.',
 'Först strular det med dörren. Nyckeln fastnar, och han kan inte låsa. Sedan kommer grannen och vill prata om vädret. – Jag ska inte uppehålla dig, säger hon, men pratar i tio minuter till.',
 'Till slut kan Oskar komma i väg. När han kommer fram till tåget ser han att tåget är försenat. – Vilken tur, tänker han. Men förseningen blir längre och längre: först tjugo minuter, sedan en timme.',
 'Han smsar sin mamma: ”Jag blir sen. Det har varit mycket strul i dag.” Hon svarar: ”Ingen fara. Vi väntar med maten.”',
 'Oskar kommer för sent till middagen, men alla är glada när han kommer. – Vilken otur du hade med tåget! säger mamma och skrattar. – Ja, men nu är jag här, säger Oskar.'],
 [ch('q1', 'detail', 'Varför åker Oskar till Göteborg?', ['Hans mamma fyller år.', 'Han ska börja ett nytt jobb.', 'Han ska hälsa på en vän.', 'Han ska flytta dit.'],
     'Hon fyller sextio år.', 'お{母|かあ}さんが60{歳|さい}の{誕生日|たんじょうび}を{迎|むか}えるからです。'),
  ch('q2', 'usage', 'Grannen säger: ”Jag ska inte uppehålla dig.” Vad menar hon?', ['Hon vill inte att Oskar ska bli sen.', 'Hon vill följa med Oskar.', 'Hon vill att Oskar stannar kvar.', 'Hon vill låna Oskars nyckel.'],
     '– Jag ska inte uppehålla dig, säger hon, men pratar i tio minuter till.', '「これ{以上|いじょう}{引|ひ}き{止|と}めない」という{意味|いみ}の{決|き}まり{文句|もんく}ですが、{隣人|りんじん}はさらに10{分|ぷん}{話|はな}し{続|つづ}けます。'),
  tf('q3', 'inference', 'Oskar är först glad när han ser att tåget är försenat.', True,
     '– Vilken tur, tänker han.', '{自分|じぶん}も{遅|おく}れていたので、{電車|でんしゃ}が{遅|おく}れていて{運|うん}がいいと{思|おも}いました。'),
  tf('q4', 'detail', 'Mamma vill att de börjar äta utan Oskar.', False,
     'Vi väntar med maten.', 'お{母|かあ}さんは、オスカルが{来|く}るまで{食事|しょくじ}を{待|ま}つと{言|い}っています。'),
  ch('q5', 'detail', 'Vad strular först?', ['Dörren', 'Tåget', 'Telefonen', 'Bussen'],
     'Först strular det med dörren.', '{最初|さいしょ}にドアの{鍵|かぎ}がうまくかかりませんでした。')])
conv = ('Ni pratar om när ni har blivit sena och vad ni säger när ni kommer för sent.',
 ['När kom du för sent senast? Vad hände?', 'Vad säger du i ett sms när du blir sen?',
  'Är tågen ofta försenade där du bor?', 'Hur avslutar du artigt ett samtal när du måste komma i väg?'])
vd(101, 'nar-allt-strular', 'När allt strular och man blir sen', 'トラブル{続|つづ}きで{遅|おく}れるとき',
   'Lär dig berätta att du blir sen, förklara vad som har strulat och avsluta ett samtal artigt när du måste gå.',
   '{遅|おく}れることを{伝|つた}え、{何|なに}がうまくいかなかったかを{説明|せつめい}し、{出|で}かけなければならないときに{会話|かいわ}をていねいに{終|お}えられるようになります。',
   'B1', reading, conv, tags=['vardag', 'tid', 'problem'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
fix('s.resekudde.1', examples=[{'sv': 'Med en resekudde kan jag sova på tåget i natt.', 'ja': 'ネックピローがあれば、{今夜|こんや}の{列車|れっしゃ}で{眠|ねむ}れます。'}])

reading = ('Vad ska med?', [
 'Kvällen före resan skriver Sara en packningslista. Hon och Kenji vill resa lätt, så de tar bara med var sin liten resväska som handbagage. Då slipper de betala för incheckat bagage på flyget hem.',
 'Det blir en rundresa i Europa. Resrutten går med tåg från Stockholm till Berlin och Wien, och sedan flyger de hem med en mellanlandning i Helsingfors. Kenji har planerat en tidsmarginal på två timmar vid varje byte, ifall det blir stopp någonstans.',
 'På listan står kläder för två veckor och extra kläder i ryggsäcken. Sara packar en baddräkt, eftersom de vill bada i en sjö utanför Wien. Kenji packar en resekudde och öronproppar till tåget och till rummen där de ska sova.',
 'Sara lägger toalettartiklarna i en necessär. – Kom ihåg att det finns regler för vätskor i handbagaget, säger Kenji. Reglerna kan skilja sig mellan flygplatser och länder, så det är bäst att kolla innan.',
 'Kenji lägger ner laddaren. Sedan väger de väskorna. Flygbolaget bestämmer hur stort och tungt handbagaget får vara, och de vill inte gå över viktgränsen.',
 'Till sist går Sara igenom listan och bockar av sak för sak. – Nu kan vi inte glömma något, säger hon glatt. Men nästa morgon, när de redan står i tunnelbanan, ser Kenji att han har glömt kvar resekudden i sängen.',
 ], [
 ch('q1', 'cause', 'Varför tar de bara med handbagage?', ['De vill slippa betala för incheckat bagage', 'De har inga stora väskor', 'Tåget har inget bagageutrymme', 'Sara vill köpa nya kläder på resan'],
    'Då slipper de betala för incheckat bagage på flyget hem.', '{預|あず}け{入|い}れ{荷物|にもつ}の{料金|りょうきん}を{払|はら}わなくて{済|す}むからです。'),
 ch('q2', 'cause', 'Varför packar Sara en baddräkt?', ['De vill bada i en sjö utanför Wien', 'Hotellet har en bastu', 'Hon ska simma på en kurs', 'Hon ska bada i havet'],
    'Sara packar en baddräkt, eftersom de vill bada i en sjö utanför Wien.', 'ウィーン{郊外|こうがい}の{湖|みずうみ}で{泳|およ}ぎたいからです。'),
 ch('q3', 'usage', 'Varför har Kenji planerat en tidsmarginal vid varje byte?', ['Så att de hinner med nästa resa även om något blir försenat', 'Så att de kan äta lunch i lugn och ro', 'Så att biljetterna blir billigare', 'Så att de kan sova längre på morgonen'],
    'Kenji har planerat en tidsmarginal på två timmar vid varje byte, ifall det blir stopp någonstans.', '{何|なに}かで{遅|おく}れても{次|つぎ}に{間|ま}に{合|あ}うように、{乗|の}り{換|か}えのたびに2{時間|じかん}の{余裕|よゆう}をとっています。'),
 tf('q4', 'detail', 'Reglerna för vätskor i handbagaget är likadana på alla flygplatser.', False,
    'Reglerna kan skilja sig mellan flygplatser och länder, så det är bäst att kolla innan.', '{液体|えきたい}のルールは{空港|くうこう}や{国|くに}によって{違|ちが}うことがあります。'),
 tf('q5', 'inference', 'Kenji glömmer något hemma trots listan.', True,
    'ser Kenji att han har glömt kvar resekudden i sängen.', 'ケンジはネックピローをベッドに{置|お}き{忘|わす}れました。'),
 ])
conv = ('Ni skriver en packningslista tillsammans inför en resa.',
 ['Brukar du skriva en packningslista innan du reser?', 'Reser du hellre lätt med bara handbagage, eller vill du ha med mycket?', 'Har du någon gång glömt kvar något viktigt på en resa?', 'Vilka tre saker packar du alltid?'])
v3(180, 'packningslista', 'Packningslista', '{持|も}ち{物|もの}リスト',
   'Hur man planerar vad som ska med på en resa och packar smart. Du lär dig skriva och följa en packningslista, tala om bagage och regler på flyget, och berätta vad du har glömt.',
   '{旅行|りょこう}に{何|なに}を{持|も}っていくかを{計画|けいかく}し、{上手|じょうず}に{荷造|にづく}りするための{言葉|ことば}を{学|まな}びます。{持|も}ち{物|もの}リストを{作|つく}って{使|つか}い、{荷物|にもつ}や{飛行機|ひこうき}のルールについて{話|はな}し、{忘|わす}れ{物|もの}について{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['resor', 'planering', 'bagage'])

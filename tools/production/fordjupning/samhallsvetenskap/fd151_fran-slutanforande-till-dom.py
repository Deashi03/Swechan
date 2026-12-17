import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Hur en dom blir till', [
 'I rättssalen sitter domaren i mitten, oftast med tre nämndemän. Bredvid sitter en protokollförare. Hon eller han skriver ner vem som är där, vad som händer och vilka beslut som fattas. Förhören spelas dessutom in.',
 'Under rättegången får båda parter yttra sig. Den tilltalade har rätt att låta bli att svara på frågor, och det får inte räknas som ett bevis mot honom eller henne. När alla förhör är klara håller först åklagaren och sedan försvaret sina slutanföranden. De går igenom bevisen och förklarar varför domstolen ska döma eller fria den tilltalade.',
 'Sedan går rätten till överläggning. Ingen annan får vara i rummet, och det som sägs där är hemligt. Domaren och nämndemännen går igenom bevisen och röstar. Den som förlorar omröstningen är skiljaktig, och det skrivs in i domen. Om rösterna blir lika i ett brottmål gäller den mening som är bäst för den tilltalade.',
 'En dom har två viktiga delar. I domslutet står kort vad domstolen har bestämt, till exempel att rätten fäller mannen för stöld och att han ska betala böter. I domskälen förklarar domstolen varför: vilka bevis den har trott på och hur lagen ska användas.',
 'Om bevisen inte räcker frikänner domstolen den tilltalade. I nyheter skriver man ofta att någon friades. Det betyder inte alltid att domstolen tror att personen är oskyldig, bara att det inte är visat att hen är skyldig. Den som inte är nöjd med domen kan överklaga den till hovrätten. Då är domskälen viktiga, eftersom man där ser hur domstolen har tänkt.'],
 [ch('q1', 'detail', 'Vad gör protokollföraren?', ['Skriver ner vad som händer i rättssalen', 'Röstar om domen', 'Ställer frågor till vittnen', 'Försvarar den tilltalade'],
     'Hon eller han skriver ner vem som är där, vad som händer och vilka beslut som fattas.', '{書記官|しょきかん}は、{誰|だれ}がいるか、{何|なに}が{起|お}きたか、どんな{決定|けってい}がされたかを{書|か}き{留|と}めます。'),
  tf('q2', 'detail', 'Allmänheten får lyssna när rätten har överläggning.', False,
     'Ingen annan får vara i rummet, och det som sägs där är hemligt.', '{評議|ひょうぎ}の{部屋|へや}にはほかの{人|ひと}は{入|はい}れず、{話|はな}された{内容|ないよう}は{秘密|ひみつ}です。'),
  ch('q3', 'usage', 'I vilken del av domen står det varför domstolen har bestämt som den har gjort?', ['Domskälen', 'Domslutet', 'Slutanförandet', 'Protokollet'],
     'I domskälen förklarar domstolen varför: vilka bevis den har trott på och hur lagen ska användas.', '{判決理由|はんけつりゆう}（domskäl）で、{裁判所|さいばんしょ}は{理由|りゆう}を{説明|せつめい}します。'),
  tf('q4', 'inference', 'Den som blir friad har inte alltid visats vara oskyldig.', True,
     'Det betyder inte alltid att domstolen tror att personen är oskyldig, bara att det inte är visat att hen är skyldig.', '{無罪|むざい}は、{裁判所|さいばんしょ}がその{人|ひと}を{潔白|けっぱく}だと{考|かんが}えているという{意味|いみ}とは{限|かぎ}りません。{有罪|ゆうざい}が{証明|しょうめい}されなかったということです。'),
  ch('q5', 'inference', 'Två röstar för att döma och två för att fria i ett brottmål. Vad blir resultatet?', ['Den tilltalade frias', 'Den tilltalade fälls', 'Rättegången börjar om', 'Domaren bestämmer ensam'],
     'Om rösterna blir lika i ett brottmål gäller den mening som är bäst för den tilltalade.', '{刑事事件|けいじじけん}で{票|ひょう}が{同数|どうすう}になると、{被告人|ひこくにん}にとっていちばん{有利|ゆうり}な{意見|いけん}が{採|と}られます。')])
conv = ('Ni pratar om hur domstolar bestämmer en dom.',
 ['Är det bra att nämndemän, som inte är jurister, är med och dömer? Varför?', 'Varför tror du att det som sägs under överläggningen är hemligt?',
  'Vad är skillnaden mellan att bli frikänd och att vara oskyldig?', 'Hur bestäms en dom i Japan, jämfört med i Sverige?'])
fd(151, 'fran-slutanforande-till-dom', 'Från slutanförande till dom', '{最終弁論|さいしゅうべんろん}から{判決|はんけつ}まで',
   'Lär dig förstå hur domstolen kommer fram till en dom och hur en dom är uppbyggd, och tala om vad det betyder att någon fälls eller frias.',
   '{裁判所|さいばんしょ}がどのように{判決|はんけつ}にたどり{着|つ}くか、{判決|はんけつ}がどう{組|く}み{立|た}てられているかを{理解|りかい}し、{有罪|ゆうざい}や{無罪|むざい}が{何|なに}を{意味|いみ}するかを{話|はな}せるようになります。',
   'C1', reading, conv, tags=['samhälle', 'rättsväsende'])

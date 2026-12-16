import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Tåg i tid och ljus på gatan', [
 'Bakom varje tågresa finns trafikledningen. Där följer personalen hela järnvägen på datorer och bestämmer vilka tåg som ska köra först, så att det blir säkert och tågen kommer fram i tid. När flera företag trafikerar samma linje med många tåg, blir det ett svårt arbete.',
 'Ett mått på hur bra det fungerar är punktligheten, alltså hur ofta tågen kommer i tid. I Sverige räknas ett tåg som i tid om det kommer fram högst fem minuter sent. Ett problem är följdförseningar. Om ett tåg är sent måste andra tåg ofta vänta på det, och då blir också de sena. Ett enda fel kan på så sätt ge förseningar för hundratals tåg.',
 'Ibland stannar tågen för att det finns människor i spårområdet, där bara personal med lov får vara. Nya tunnelbanor har därför ofta plattformsdörrar, en vägg med dörrar längs perrongen som bara öppnas när tåget står still. Då kan ingen ramla ner på spåret. Plattformsdörrar gör det också möjligt att låta tågen vara förarlösa, alltså köra utan förare, med hjälp av datorer. Sådana tunnelbanor finns till exempel i Danmark och i flera städer i Japan.',
 'Även på gatorna behövs teknik för att människor ska kunna ta sig fram säkert. När det blir mörkt tänds lamporna i lyktstolparna. Högst upp på stolpen sitter armaturen, den del som håller lampan och riktar ljuset ner mot gatan.',
 'Många kommuner byter nu ut gamla armaturer mot nya med LED. De drar mindre el och lyser bara ner mot marken, inte upp mot himlen. Lamporna kan också kopplas till ett system som visar om de fungerar. Om en lampa slocknar får kommunen veta det direkt och kan skicka någon som lagar den.'],
 [ch('q1', 'detail', 'När räknas ett tåg som i tid i Sverige?', ['Om det är högst fem minuter sent', 'Om det är högst en timme sent', 'Bara om det kommer exakt i tid', 'Om det är högst femton minuter sent'],
     'I Sverige räknas ett tåg som i tid om det kommer fram högst fem minuter sent.', 'スウェーデンでは、5{分|ふん}{以内|いない}の{遅|おく}れなら{定刻|ていこく}とみなされます。'),
  ch('q2', 'usage', 'Vad är en följdförsening?', ['En försening som kommer av att ett annat tåg är sent', 'En försening som beror på snö', 'Ett tåg som kommer för tidigt', 'Ett tåg som är förarlöst'],
     'Om ett tåg är sent måste andra tåg ofta vänta på det, och då blir också de sena.', 'ほかの{列車|れっしゃ}の{遅|おく}れを{待|ま}つために{起|お}きる{遅|おく}れのことです。'),
  tf('q3', 'inference', 'Plattformsdörrar gör det lättare att ha förarlösa tåg.', True,
     'Plattformsdörrar gör det också möjligt att låta tågen vara förarlösa, alltså köra utan förare, med hjälp av datorer.', 'ホームドアがあると、{無人運転|むじんうんてん}の{列車|れっしゃ}を{走|はし}らせることができます。'),
  ch('q4', 'detail', 'Var sitter armaturen på en lyktstolpe?', ['Högst upp', 'Längst ner', 'I marken', 'Mitt på stolpen'],
     'Högst upp på stolpen sitter armaturen, den del som håller lampan och riktar ljuset ner mot gatan.', '{照明器具|しょうめいきぐ}は{柱|はしら}のいちばん{上|うえ}にあります。'),
  tf('q5', 'inference', 'Med de nya systemen måste kommunen vänta på att någon ringer när en lampa slocknar.', False,
     'Om en lampa slocknar får kommunen veta det direkt och kan skicka någon som lagar den.', '{明|あか}かりが{消|き}えると、{市|し}はすぐにそれを{知|し}ることができます。')])
conv = ('Ni pratar om kollektivtrafik och om att röra sig i staden.',
 ['Brukar dina tåg och bussar komma i tid? Hur känns det när de är sena?', 'Skulle du känna dig trygg på ett förarlöst tåg? Varför eller varför inte?',
  'Vad tycker du om plattformsdörrar? Borde alla stationer ha dem?', 'Är gatorna där du bor tillräckligt ljusa på kvällen?'])
fd(384, 'trafikledning-och-gatubelysning', 'Trafikledning och gatubelysning', '{運行管理|うんこうかんり}と{街灯|がいとう}',
   'Lär dig förklara hur tågtrafiken styrs, varför förseningar sprider sig och hur ny teknik gör stationer och gator säkrare.',
   '{列車|れっしゃ}の{運行|うんこう}がどう{管理|かんり}されているか、なぜ{遅|おく}れが{広|ひろ}がるのか、そして{新|あたら}しい{技術|ぎじゅつ}が{駅|えき}や{通|とお}りをどう{安全|あんぜん}にしているかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['järnväg', 'trafik', 'belysning'])

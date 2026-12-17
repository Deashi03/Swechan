import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v4 import *
reading = ('En lång dag på stationen', [
 'Kenji ska åka från Västerås till Göteborg och hälsa på en vän. Han tar bussen till resecentrum, där både tåg och bussar stannar. Den gamla stationsbyggnaden av rött tegel står kvar bredvid, men i dag finns det ett kafé i den.',
 'Tåget går till Stockholm först, där Kenji ska byta. På centralstationen tittar han på den stora tavlan. Hans tåg till Göteborg ska gå från spår 14. Han går ner till plattformen och väntar.',
 'Men tio minuter före avgång hör han i högtalaren: – Det är spårändring för tåget till Göteborg. Tåget avgår nu från spår 11. Kenji och många andra resenärer skyndar sig till det andra spåret.',
 'Där kommer nästa meddelande: – Tåget är försenat på grund av spårspring söder om Stockholm. Det är alltså människor som går på spåren, och då måste alla tåg stå still.',
 'Kenji går upp till väntsalen. Där är det varmt, och han köper en kaffe. På skärmen ser han alla ankommande tåg. Efter fyrtio minuter kommer hans tåg. – En vanlig dag på en svensk järnvägsstation, skrattar en kvinna bredvid honom.'],
 [ch('q1', 'detail', 'Vad finns i den gamla stationsbyggnaden i dag?', ['Ett kafé', 'En väntsal', 'En biljettautomat', 'Ett hotell'],
     'Den gamla stationsbyggnaden av rött tegel står kvar bredvid, men i dag finns det ett kafé i den.', '{古|ふる}い{駅舎|えきしゃ}には、{今|いま}はカフェが{入|はい}っています。'),
  ch('q2', 'usage', 'Vad är ett resecentrum?', ['En plats där tåg och bussar möts', 'Ett rum där man väntar', 'En butik för biljetter', 'Ett spår för snabba tåg'],
     'Han tar bussen till resecentrum, där både tåg och bussar stannar.', '「resecentrum」は{電車|でんしゃ}やバスが{集|あつ}まり、{乗|の}り{換|か}えやすい{場所|ばしょ}です。'),
  tf('q3', 'detail', 'Kenjis tåg går till sist från spår 14.', False,
     'Tåget avgår nu från spår 11.', '{番線|ばんせん}{変更|へんこう}があって、11{番線|ばんせん}から{出発|しゅっぱつ}します。'),
  ch('q4', 'inference', 'Varför står tågen still?', ['Människor går på spåren.', 'Det snöar mycket.', 'Föraren är sjuk.', 'Det är spårändring.'],
     'Det är alltså människor som går på spåren, och då måste alla tåg stå still.', '{線路|せんろ}に{人|ひと}が{立|た}ち{入|い}ったので、すべての{電車|でんしゃ}が{止|と}まっています。'),
  tf('q5', 'inference', 'Kvinnan menar att förseningar är vanliga på svenska stationer.', True,
     '– En vanlig dag på en svensk järnvägsstation, skrattar en kvinna bredvid honom.', '「スウェーデンの{駅|えき}のよくある{一日|いちにち}」と{言|い}って、{遅|おく}れはよくあることだと{笑|わら}っています。')])
conv = ('Ni pratar om att resa med tåg.',
 ['Hur ofta åker du tåg? Vart brukar du åka?', 'Vad gör du när tåget är försenat?',
  'Hur ser järnvägsstationen ut i staden där du bor?', 'Vad är skillnaden mellan tåg i Japan och i Sverige?'])
v4(48, 'tagstationer-och-perronger', 'Tågstationer och perronger', '{駅|えき}とホーム',
   'Lär dig hitta rätt på en järnvägsstation och förstå meddelanden om spår och förseningar.',
   '{駅|えき}で{迷|まよ}わずに{移動|いどう}し、{番線|ばんせん}や{遅|おく}れについての{案内|あんない}が{分|わ}かるようになります。',
   'B1', reading, conv, tags=['vardag', 'resa', 'tåg'])

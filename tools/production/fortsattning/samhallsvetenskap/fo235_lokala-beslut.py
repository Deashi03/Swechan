import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.räddningstjänst.1', usageNote={'sv': 'Ordet räddningstjänsten används både om arbetet och om dem som gör det: Räddningstjänsten kom efter fem minuter.',
    'ja': '「räddningstjänsten」は、{仕事|しごと}そのものにも、それをする{人|ひと}たちにも{使|つか}います（Räddningstjänsten kom efter fem minuter ＝ {消防|しょうぼう}・{救助隊|きゅうじょたい}は5{分後|ふんご}に{来|き}た）。'})
reading = ('Ett beslut i kommunen', [
 'Kommunen ansvarar för mycket av det som finns nära oss, till exempel socialtjänsten, räddningstjänsten och biblioteket. Därför påverkar kommunens beslut vardagen för många människor.',
 'Ofta börjar ett ärende med att någon tar upp en fråga. I många kommuner kan alla invånare lämna ett medborgarförslag, även barn och personer som inte är svenska medborgare. Politikerna behandlar sedan förslaget och säger till slut ja eller nej.',
 'Alla beslut är inte populära. Om kommunen vill lägga ned en skola eller ett bibliotek blir de berörda ofta arga. Innan ett stort beslut fattas brukar kommunen därför lyssna på dem som bor i området.',
 'Efter ett möte i kommunfullmäktige läser två ledamöter protokollet och justerar det, alltså skriver under på att det är rätt. Sedan meddelar kommunen på sin webbplats att protokollet är justerat. Därefter har alla som bor i kommunen tre veckor på sig att begära laglighetsprövning.',
 'Vid en laglighetsprövning granskar förvaltningsrätten om beslutet följer lagen. Domstolen bedömer inte om beslutet är klokt, bara om det har fattats på rätt sätt. Beslutet vinner laga kraft om ingen överklagar inom tre veckor, och då gäller det.'],
 [ch('q1', 'detail', 'Vem kan lämna ett medborgarförslag i många kommuner?', ['Alla invånare, även barn', 'Bara politiker', 'Bara svenska medborgare', 'Bara de som betalar skatt'],
     'I många kommuner kan alla invånare lämna ett medborgarförslag, även barn och personer som inte är svenska medborgare.', '{多|おお}くの{自治体|じちたい}では、{子|こ}どもも{含|ふく}めてすべての{住民|じゅうみん}が{住民提案|じゅうみんていあん}を{出|だ}せます。'),
  ch('q2', 'usage', 'Vad betyder det att justera ett protokoll?', ['Läsa det och skriva under på att det är rätt', 'Skriva ett nytt protokoll', 'Överklaga protokollet', 'Lägga ned mötet'],
     'Efter ett möte i kommunfullmäktige läser två ledamöter protokollet och justerar det, alltså skriver under på att det är rätt.', '{議事録|ぎじろく}を「justera」するとは、{読|よ}んで{正|ただ}しいと{署名|しょめい}することです。'),
  tf('q3', 'detail', 'Vid en laglighetsprövning bedömer domstolen om beslutet är klokt.', False,
     'Domstolen bedömer inte om beslutet är klokt, bara om det har fattats på rätt sätt.', '{裁判所|さいばんしょ}は、{決定|けってい}が{賢明|けんめい}かどうかではなく、{法律|ほうりつ}に{従|したが}っているかだけを{審査|しんさ}します。'),
  tf('q4', 'inference', 'Ett beslut som ingen överklagar gäller efter tre veckor.', True,
     'Beslutet vinner laga kraft om ingen överklagar inom tre veckor, och då gäller det.', '3{週間|しゅうかん}{以内|いない}にだれも{不服|ふふく}を{申|もう}し{立|た}てなければ、{決定|けってい}は{確定|かくてい}します。'),
  ch('q5', 'inference', 'Varför lyssnar kommunen på dem som bor i ett område innan ett stort beslut?', ['De berörda blir ofta arga', 'Domstolen kräver det alltid', 'De bestämmer över beslutet', 'Biblioteket måste vara öppet'],
     'Om kommunen vill lägga ned en skola eller ett bibliotek blir de berörda ofta arga.', '{関係|かんけい}する{住民|じゅうみん}が{怒|おこ}ることが{多|おお}いので、{事前|じぜん}に{意見|いけん}を{聞|き}きます。')])
conv = ('Kommunen vill lägga ned biblioteket i ert område, och ni funderar på vad ni kan göra.',
 ['Hur skulle du påverka beslutet?', 'Skulle du skriva ett medborgarförslag? Om vad?',
  'Är det bra att alla som bor i kommunen kan begära laglighetsprövning?', 'Vilken del av kommunens arbete är viktigast för dig?'])
fo(235, 'lokala-beslut', 'Lokala beslut', '{地方|ちほう}の{決定|けってい}',
   'Lär dig följa ett beslut i kommunen från förslag till laga kraft och förklara hur invånarna kan påverka och överklaga.',
   '{自治体|じちたい}の{決定|けってい}が{提案|ていあん}から{確定|かくてい}まで{進|すす}む{流|なが}れを{理解|りかい}し、{住民|じゅうみん}がどう{影響|えいきょう}を{与|あた}え、{不服|ふふく}を{申|もう}し{立|た}てられるかを{説明|せつめい}できるようになります。',
   'C1', reading, conv, tags=['politik', 'kommun', 'juridik'])

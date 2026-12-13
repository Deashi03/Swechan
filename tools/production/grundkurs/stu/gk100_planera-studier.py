import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.dela-upp.1', examples=[{'sv': 'Vi delar upp arbetet mellan oss.', 'ja': '{私|わたし}たちは{仕事|しごと}を{分担|ぶんたん}します。'}])
fix('s.tidskrävande.1', explanation={
 'sv': 'Något tidskrävande tar så mycket tid att man kanske inte hinner annat. När man ska välja mellan två saker är det ofta ett skäl att välja något annat.',
 'ja': '{時間|じかん}のかかることは、ほかのことをする{時間|じかん}がなくなるほど{時間|じかん}をとります。{二|ふた}つのものから{選|えら}ぶとき、{別|べつ}のものを{選|えら}ぶ{理由|りゆう}になることがよくあります。'})
reading = ('En plan för veckan', [
 'På universitetet bestämmer studenterna mycket själva. Därför är det viktigt att planera sina studier. Många gör en studieplan för hela kursen, där det står vad de ska läsa och när.',
 'Det finns olika sätt att lägga upp arbetet. Ett vanligt sätt är att göra en veckoplanering på söndagen. Då skriver man vad man ska göra varje dag. Det är klokt att avsätta tid för att läsa varje dag, även när det inte finns någon lektion.',
 'Ett långt arbete kan kännas för stort. Då hjälper det att dela upp det i mindre delar. Många läser i korta studiepass, till exempel fyrtiofem minuter, och tar en kort paus efter varje pass.',
 'Ibland finns det för mycket att göra. Då måste man prioritera, alltså bestämma vad som är viktigast och göra det först. En uppgift som är tidskrävande, till exempel en lång uppsats, behöver man börja med i god tid.',
 'Kenji har lärt sig det på det svåra sättet. – Förra terminen började jag skriva kvällen före. Nu planerar jag i stället, säger han.'],
 [ch('q1', 'detail', 'När gör många sin veckoplanering?', ['På söndagen', 'På fredagen', 'Efter varje studiepass', 'Kvällen före en tenta'],
     'Ett vanligt sätt är att göra en veckoplanering på söndagen.', '{多|おお}くの{人|ひと}は{日曜日|にちようび}に{一週間|いっしゅうかん}の{計画|けいかく}を{立|た}てます。'),
  ch('q2', 'usage', 'Vad betyder ”prioritera”?', ['Bestämma vad som är viktigast och göra det först', 'Göra allt på samma gång', 'Ta en kort paus', 'Dela upp arbetet mellan personer'],
     'Då måste man prioritera, alltså bestämma vad som är viktigast och göra det först.', '「prioritera」は、いちばん{大事|だいじ}なことを{決|き}めて{先|さき}にすることです。'),
  tf('q3', 'detail', 'Ett studiepass är ofta flera timmar långt.', False,
     'Många läser i korta studiepass, till exempel fyrtiofem minuter, och tar en kort paus efter varje pass.', '「studiepass」は45{分|ふん}くらいの{短|みじか}い{時間|じかん}です。'),
  tf('q4', 'inference', 'Kenji började för sent med sitt arbete förra terminen.', True,
     'Förra terminen började jag skriva kvällen före.', '{前|まえ}の{日|ひ}の{夜|よる}に{書|か}き{始|はじ}めたので、{遅|おそ}すぎました。'),
  ch('q5', 'usage', 'Vilket ord passar? ”Uppsatsen är …, så jag börjar i god tid.”', ['tidskrävande', 'valfri', 'muntlig', 'godkänd'],
     'En uppgift som är tidskrävande, till exempel en lång uppsats, behöver man börja med i god tid.', '{時間|じかん}がかかる（tidskrävande）{課題|かだい}は、{余裕|よゆう}をもって{始|はじ}めます。')])
conv = ('Ni pratar om hur ni planerar era studier.',
 ['Gör du en veckoplanering? Hur ser den ut?', 'Hur långa studiepass fungerar bäst för dig?',
  'Vad prioriterar du när du har för mycket att göra?', 'Har du någon gång börjat med något för sent? Vad hände?'])
gk(100, 'planera-studier', 'Planera studier', '{勉強|べんきょう}の{計画|けいかく}を{立|た}てる',
   'Lär dig hur man kan planera sina studier på universitetet: göra en plan för veckan, dela upp stora uppgifter och bestämma vad som är viktigast.',
   '{大学|だいがく}での{勉強|べんきょう}の{計画|けいかく}の{立|た}て{方|かた}を{学|まな}びます。{一週間|いっしゅうかん}の{計画|けいかく}を{作|つく}り、{大|おお}きな{課題|かだい}を{分|わ}け、{何|なに}がいちばん{大切|たいせつ}かを{決|き}める{方法|ほうほう}がわかります。',
   'B1', reading, conv, tags=['utbildning', 'studieteknik', 'planering'])

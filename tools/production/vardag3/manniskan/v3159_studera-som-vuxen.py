import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v3 import *
reading = ('Tre vuxenstuderande', [
 'I Sverige är det vanligt att man börjar studera igen som vuxen. Kommunen erbjuder vuxenutbildning, och den är gratis. Här berättar tre vuxenstuderande om sina studier.',
 'Naoko kom till Sverige för två år sedan. Hon började på sfi efter en månad. – Först läste jag på heltid. Nu jobbar jag på ett kafé och läser svenska på deltid. Jag har träffat människor från hela världen.',
 'Per har jobbat i butik i femton år. Nu vill han omskola sig till undersköterska. – Jag läser på komvux. Jag behöver några kurser från gymnasiet först, så jag går en kvällskurs i matte två gånger i veckan.',
 'Ingrid är studieledig från sitt jobb i ett år. Hon har jobbat på samma ställe länge och har rätt att komma tillbaka efteråt. Hon läser ett år på en folkhögskola, där hon bor under veckorna. – Jag har alltid velat lära mig mer om foto, och nu gör jag det.',
 'Alla tre säger samma sak: det är inte lätt att studera när man har jobb och familj. Men det är aldrig för sent att lära sig något nytt.',
 ], [
  ch('q1', 'detail', 'Hur läser Naoko svenska nu?', ['På deltid', 'På heltid', 'På en folkhögskola', 'Bara på helgerna'],
     'Nu jobbar jag på ett kafé och läser svenska på deltid.', '{今|いま}はカフェで{働|はたら}きながら、パートタイムでスウェーデン{語|ご}を{勉強|べんきょう}しています。'),
  ch('q2', 'usage', 'Vad betyder det att Per vill omskola sig?', ['Han vill gå en utbildning för att få ett nytt yrke.', 'Han vill byta butik.', 'Han vill sluta jobba.', 'Han vill lära sig ett nytt språk.'],
     'Nu vill han omskola sig till undersköterska.', '「omskola sig」は、{新|あたら}しい{職業|しょくぎょう}のために{学|まな}び{直|なお}すことです。'),
  tf('q3', 'detail', 'Per går en kvällskurs i matte.', True,
     'Jag behöver några kurser från gymnasiet först, så jag går en kvällskurs i matte två gånger i veckan.', 'ペールは{週|しゅう}2{回|かい}、{数学|すうがく}の{夜間講座|やかんこうざ}に{通|かよ}っています。'),
  tf('q4', 'inference', 'Ingrid har slutat på sitt jobb för alltid.', False,
     'Hon har jobbat på samma ställe länge och har rätt att komma tillbaka efteråt.', 'イングリッドは{勉強|べんきょう}のために{休職|きゅうしょく}しているだけで、あとで{職場|しょくば}に{戻|もど}れます。'),
  ch('q5', 'detail', 'Var bor Ingrid under veckorna?', ['På folkhögskolan', 'Hemma hos Per', 'Hos sin familj', 'På kaféet'],
     'Hon läser ett år på en folkhögskola, där hon bor under veckorna.', '{平日|へいじつ}はフォルクハイスコーラに{住|す}んでいます。'),
 ])
conv = ('Ni pratar om att studera som vuxen.',
 ['Har du studerat något som vuxen? Vad?', 'Vad skulle du vilja lära dig om du fick ett år ledigt?', 'Är det bättre att studera på heltid eller på deltid? Varför?', 'Hur vanligt är det att vuxna studerar i Japan?'])
v3(159, 'studera-som-vuxen', 'Studera som vuxen', '{大人|おとな}になってから{学|まな}ぶ',
   'Lär dig förstå hur vuxna kan studera i Sverige, till exempel på komvux, sfi och folkhögskola, och berätta om dina egna planer för studier.',
   'コムヴクス、SFI、フォルクハイスコーラなど、スウェーデンで{大人|おとな}が{学|まな}ぶ{方法|ほうほう}を{理解|りかい}し、{自分|じぶん}の{勉強|べんきょう}の{計画|けいかく}について{話|はな}せるようになります。',
   'B1', reading, conv, tags=['utbildning', 'vuxenliv', 'samhälle'])

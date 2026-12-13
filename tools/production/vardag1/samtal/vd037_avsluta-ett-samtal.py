import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
reading = ('Fredag för Omar', [
 'Det är fredag, och svenskkursen är snart slut för veckan. Läraren Lena tittar på klockan. – Tack för i dag, säger hon. Trevlig helg! – Tack, detsamma! svarar Omar och de andra.',
 'Saki har ett viktigt möte om ett nytt jobb på måndag. Hon är lite orolig. – Lycka till! säger Omar när de går ut. Du kommer att klara det.',
 'På vägen hem går Omar förbi sin gamla granne Elsa. Hon är nittio år och har varit sjuk. De har en lång pratstund i köket med kaffe. Efter en timme börjar Omar runda av: – Jag måste nog gå nu. Det var trevligt att ses!',
 '– Hälsa till din fru! säger Elsa. – Det ska jag göra. Ta hand om dig nu, säger Omar. Ha det bra! Elsa står i fönstret och vinkar när han går.',
 'På lördag äter Omar och hans fru middag hos några vänner. De pratar och skrattar, och det blir sent. De tackar för sig vid midnatt: – Tack för maten och för en fin kväll!'],
 [ch('q1', 'detail', 'Vad säger Lena när lektionen är slut?', ['Tack för i dag', 'Lycka till', 'Ta hand om dig', 'Hälsa till din fru'],
     '– Tack för i dag, säger hon.', 'レーナは「{今日|きょう}はありがとう」と{言|い}います。'),
  ch('q2', 'usage', 'Varför säger Omar ”Lycka till” till Saki?', ['Hon har ett viktigt möte om ett jobb', 'Hon ska flytta', 'Hon är sjuk', 'Hon fyller år'],
     'Saki har ett viktigt möte om ett nytt jobb på måndag.', 'サキは{月曜日|げつようび}に{新|あたら}しい{仕事|しごと}についての{大事|だいじ}な{面談|めんだん}があるからです。'),
  tf('q3', 'inference', 'Omar och Elsa har känt varandra länge.', True,
     'På vägen hem går Omar förbi sin gamla granne Elsa.', 'エルサはオマルの{昔|むかし}の{隣人|りんじん}です。だからオマルは「{会|あ}えてよかった」と{言|い}います。'),
  ch('q4', 'usage', 'Hur visar Omar hos Elsa att han snart vill gå?', ['Han rundar av och säger att han måste gå', 'Han ringer sin fru', 'Han tar mer kaffe', 'Han säger trevlig helg'],
     'Efter en timme börjar Omar runda av: – Jag måste nog gå nu.', '1{時間|じかん}{後|ご}、オマルは「そろそろ{行|い}かなくちゃ」と{言|い}って{話|はなし}をしめくくります。'),
  tf('q5', 'detail', 'Omar och hans fru går hem från middagen före tio.', False,
     'De tackar för sig vid midnatt: – Tack för maten och för en fin kväll!', '{二人|ふたり}は{夜|よる}の12{時|じ}にお{礼|れい}を{言|い}って{帰|かえ}ります。')])
conv = ('Du ska gå hem efter en kväll hos vänner, eller avsluta ett samtal med en granne.',
 ['Hur säger man på ett trevligt sätt att man vill gå?', 'Vad säger du till en vän som ska göra något svårt?',
  'Vad säger man i Japan när man går från en middag?', 'Vem skulle du vilja hälsa till i dag?'])
vd(37, 'avsluta-ett-samtal', 'Avsluta ett samtal', '{会話|かいわ}の{終|お}わり{方|かた}',
   'Lär dig avsluta ett samtal eller en träff på ett trevligt sätt och önska någon något gott när ni skiljs.',
   '{会話|かいわ}や{集|あつ}まりを{感|かん}じよく{終|お}わらせ、{別|わか}れるときに{相手|あいて}によいことを{願|ねが}う{言葉|ことば}を{言|い}えるようになります。',
   'A2', reading, conv, tags=['samtal', 'kommunikation'])

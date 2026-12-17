import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2 import *

fix('s.bidra-till.1', examples=[{'sv': 'Promenader bidrar till att man sover bättre.', 'ja': '{散歩|さんぽ}はよく{眠|ねむ}れることに{役立|やくだ}ちます。'}])

reading = ('En middag med mycket prat', [
 'På söndagen äter Aiko middag hos Saras familj. Alla pratar mycket, och Saras bror Jonas pratar mest. I dag handlar det om kortare arbetsdagar.',
 '– Jag är för sex timmars arbete om dagen, säger Jonas. Jag läste på nätet att man gör lika mycket på sex timmar som på åtta. – Den sidan låter tvivelaktig, säger Saras pappa. Vem ligger bakom den?',
 'Saras mamma säger: – Om du frågar mig är det en bra idé. Kortare dagar kan bidra till att folk mår bättre. Men det kostar mycket pengar.',
 'Plötsligt ringer det på dörren, och alla blir tysta en stund. Efteråt har Aiko tappat tråden. – Var var vi? frågar hon. – Som jag sa, säger Jonas och tar upp tråden igen. Saras pappa säger att de kan återkomma till frågan efter maten.',
 'Till efterrätten berättar Jonas att man blir tio år yngre av choklad. Aiko tror honom först, men sedan ser hon att han skrattar. – Jag gick på det! säger hon, och alla skrattar.',
 ], [
  ch('q1', 'detail', 'Vad tycker Jonas om kortare arbetsdagar?', ['Han är för dem.', 'Han är emot dem.', 'Han vet inte.', 'Han vill arbeta mer.'],
     '– Jag är för sex timmars arbete om dagen, säger Jonas.', 'ヨナスは、{一日|いちにち}6{時間|じかん}{働|はたら}くことに{賛成|さんせい}です。'),
  ch('q2', 'usage', 'Varför frågar Saras pappa vem som ligger bakom sidan?', ['Han tror inte helt på det som står där.', 'Han vill själv skriva där.', 'Han känner personen.', 'Han vill köpa något.'],
     '– Den sidan låter tvivelaktig, säger Saras pappa.', 'サラのお{父|とう}さんは、そのサイトは{当|あ}てにならないと{思|おも}っています。'),
  ch('q3', 'usage', 'Vad gör Jonas när han tar upp tråden?', ['Han börjar prata om samma sak igen.', 'Han går och öppnar dörren.', 'Han byter till ett nytt ämne.', 'Han slutar prata.'],
     '– Som jag sa, säger Jonas och tar upp tråden igen.', 'ヨナスは「さっき{言|い}ったように」と{言|い}って、{話|はなし}の{続|つづ}きを{始|はじ}めます。'),
  tf('q4', 'detail', 'Saras mamma tycker att kortare dagar inte kostar något.', False,
     'Men det kostar mycket pengar.', 'サラのお{母|かあ}さんは、お{金|かね}がたくさんかかると{言|い}っています。'),
  tf('q5', 'inference', 'Det Jonas säger om choklad är ett skämt.', True,
     'Aiko tror honom först, men sedan ser hon att han skrattar.', 'ヨナスが{笑|わら}っているので、{冗談|じょうだん}だとわかります。'),
 ])
conv = ('Ni pratar om hur man diskuterar och säger sin åsikt vid middagsbordet.',
 ['Är du för eller emot kortare arbetsdagar? Varför?', 'Hur vet du om en sida på nätet är tvivelaktig?',
  'Vad säger du när du har tappat tråden?', 'Har du någon gång gått på ett skämt? Vad hände?'])
v2(105, 'asikter-och-orsaker-i-ett-samtal', 'Åsikter och orsaker i ett samtal', '{会話|かいわ}の{中|なか}の{意見|いけん}と{理由|りゆう}',
   'Lär dig säga vad du tycker, fråga vad som ligger bakom något och hitta tillbaka i ett samtal efter ett avbrott.',
   '{自分|じぶん}の{意見|いけん}を{言|い}い、{何|なに}が{原因|げんいん}かをたずね、{話|はなし}が{途切|とぎ}れたあとに{会話|かいわ}に{戻|もど}れるようになります。',
   'B2', reading, conv, tags=['samtal', 'kommunikation', 'åsikter'])

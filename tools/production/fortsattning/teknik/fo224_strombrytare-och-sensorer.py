import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.powerbank.1', usageNote={'sv': 'På flyget får man bara ha powerbanks i handbagaget, eftersom de kan börja brinna.',
 'ja': '{飛行機|ひこうき}では、モバイルバッテリーは{機内|きない}{持|も}ち{込|こ}み{手荷物|てにもつ}にしか{入|い}れられません。{燃|も}え{出|だ}すことがあるからです。'})
fix('s.batteriholk.1', defSv='En behållare där man lämnar gamla batterier, så att metallen i dem kan användas igen.',
 defJa='{古|ふる}い{電池|でんち}の{金属|きんぞく}をもう{一度|いちど}{使|つか}えるように、{電池|でんち}を{入|い}れる{回収用|かいしゅうよう}の{箱|はこ}。')
fix('s.viloläge.1', defSv='Ett läge där man inte har stängt av en apparat helt, men där den använder mycket lite ström.')
fix('s.rörelsesensor.1', defSv='En liten apparat som märker när en människa eller ett djur är i närheten, och som då till exempel tänder en lampa.',
 defJa='{人|ひと}や{動物|どうぶつ}が{近|ちか}くにいると{反応|はんのう}して、たとえば{電気|でんき}をつける{小|ちい}さな{装置|そうち}。')
fix('s.känna-av.3', defSv='Om en apparat: märka och mäta något, till exempel rörelse, värme eller vatten.',
 defJa='{機器|きき}が、{動|うご}き、{熱|ねつ}、{水|みず}などに{気|き}づいて{測|はか}る。',
 examples=[{'sv': 'Mätaren känner av om det finns vatten på golvet.', 'ja': '{測定器|そくていき}が、{床|ゆか}に{水|みず}があるかどうかを{感知|かんち}します。'},
  {'sv': 'Brandvarnaren kände av röken från ugnen och började pipa.', 'ja': '{火災報知器|かさいほうちき}がオーブンの{煙|けむり}を{感知|かんち}して、{鳴|な}り{始|はじ}めました。'}],
 explanation={
 'sv': 'När en lampa tänds av sig själv i trappan beror det på att en rörelsesensor känner av att någon går där. Man använder uttrycket om apparater som reagerar på rörelse, ljus, värme, vatten eller rök. En rörelsesensor är själva saken, medan känna av beskriver vad den gör.',
 'ja': '{階段|かいだん}の{電気|でんき}が{勝手|かって}につくのは、{人感|じんかん}センサーが{人|ひと}の{動|うご}きを{感知|かんち}するからです。{動|うご}き、{光|ひかり}、{熱|ねつ}、{水|みず}、{煙|けむり}などに{反応|はんのう}する{機器|きき}について{使|つか}います。「rörelsesensor（{人感|じんかん}センサー）」は{物|もの}そのものの{名前|なまえ}で、「känna av」はそれがする{働|はたら}きを{表|あらわ}します。'},
 frame={'subject': 'Mätaren', 'complement': 'vatten'})
reading = ('Knappar som tänker själva', [
 'Förr hade de flesta apparater bara en knapp: man satte på dem och stängde av dem. I dag finns det många andra sätt att styra el i ett hem, och en del av dem gör man inte ens själv.',
 'De flesta apparater har en strömknapp. Men många datorer och tv stängs inte av helt när man trycker på den. De går i viloläge, där de använder mycket lite ström. För att stänga av datorn helt kan man behöva hålla in strömknappen i några sekunder.',
 'I vardagsrummet kan en dimmer göra ljuset starkare eller svagare. På spisen finns ofta beröringskänsliga knappar, som reagerar när man bara rör vid dem med fingret. Många spisar har också en timer som säger till när maten är klar.',
 'En del apparater styr sig själva. En rörelsesensor i trappan känner av när någon går där och tänder lampan. En lampa på gatan har ofta en fotocell, som tänder den när det blir mörkt. Automatiska dörrar fungerar på liknande sätt.',
 'Nästan allt detta behöver el, och mycket av det har batterier. En powerbank kan ladda mobilen när man inte är hemma. När batterier är slut ska man inte slänga dem i soporna, utan lämna dem i en batteriholk.'],
 [ch('q1', 'detail', 'Vad händer ofta med en dator när man trycker på strömknappen?', ['Den går i viloläge', 'Den går sönder', 'Den laddas', 'Ljuset blir svagare'],
     'De går i viloläge, där de använder mycket lite ström.', 'パソコンは{完全|かんぜん}には{切|き}れず、スリープモードになることが{多|おお}いです。'),
  tf('q2', 'detail', 'En beröringskänslig knapp måste man trycka hårt på.', False,
     'På spisen finns ofta beröringskänsliga knappar, som reagerar när man bara rör vid dem med fingret.', 'タッチ{式|しき}のボタンは{指|ゆび}で{触|ふ}れるだけで{反応|はんのう}します。'),
  ch('q3', 'usage', 'Vad tänder en lampa på gatan när det blir mörkt?', ['En fotocell', 'En dimmer', 'En timer', 'En strömknapp'],
     'En lampa på gatan har ofta en fotocell, som tänder den när det blir mörkt.', '{街灯|がいとう}は{光電|こうでん}センサーで、{暗|くら}くなるとつきます。'),
  tf('q4', 'inference', 'Lampan i trappan kan tändas utan att någon trycker på en knapp.', True,
     'En rörelsesensor i trappan känner av när någon går där och tänder lampan.', '{人感|じんかん}センサーが{人|ひと}を{感知|かんち}して{電気|でんき}をつけるので、ボタンを{押|お}す{必要|ひつよう}はありません。'),
  ch('q5', 'inference', 'Var ska man lämna batterier som är slut?', ['I en batteriholk', 'I soporna', 'I en powerbank', 'På spisen'],
     'När batterier är slut ska man inte slänga dem i soporna, utan lämna dem i en batteriholk.', '{使|つか}い{終|お}わった{電池|でんち}は{回収|かいしゅう}ボックスに{入|い}れます。')])
conv = ('Ni pratar om knappar, lampor och apparater hemma.',
 ['Stänger du av datorn helt, eller låter du den gå i viloläge?', 'Har du en dimmer eller en rörelsesensor hemma?',
  'Vilka apparater i ditt hem styr sig själva?', 'Är beröringskänsliga knappar bättre eller sämre än vanliga knappar, tycker du?'])
fo(224, 'strombrytare-och-sensorer', 'Strömbrytare och sensorer', 'スイッチとセンサー',
   'Lär dig beskriva olika sätt att sätta på, stänga av och styra apparater och lampor, både med handen och automatiskt.',
   '{手|て}で、または{自動|じどう}で、{機器|きき}や{照明|しょうめい}をつけたり{切|き}ったり{操作|そうさ}したりするいろいろな{方法|ほうほう}を{説明|せつめい}できるようになります。',
   'B1', reading, conv, tags=['teknik', 'el'])

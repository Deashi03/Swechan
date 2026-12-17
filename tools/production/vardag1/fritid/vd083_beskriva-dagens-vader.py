import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from vd import *
fix('s.risk-för.1', explanation={
    'sv': 'Risk för används om något dåligt som kanske händer, och står ofta i väderprognoser: risk för regn, risk för snö. Om något bra kanske händer säger man i stället till exempel chans till.',
    'ja': '「risk för」は、{悪|わる}いことが{起|お}こるかもしれないときに{使|つか}い、{天気予報|てんきよほう}によく{出|で}てきます：「risk för regn（{雨|あめ}のおそれ）」「risk för snö（{雪|ゆき}のおそれ）」。よいことが{起|お}こるかもしれないときは、「chans till」などを{使|つか}います。'})
fix('s.uppehållsväder.1', examples=[
    {'sv': 'Efter flera dagar med regn blir det äntligen uppehållsväder.', 'ja': '{雨|あめ}の{日|ひ}が{何日|なんにち}も{続|つづ}いた{後|あと}、ようやく{雨|あめ}の{降|ふ}らない{天気|てんき}になります。'},
    {'sv': 'Väderprognosen lovar mest uppehållsväder i helgen.', 'ja': '{天気予報|てんきよほう}によると、{週末|しゅうまつ}はほとんど{雨|あめ}が{降|ふ}らないそうです。'}],
    explanation={
    'sv': 'Uppehållsväder betyder att det inte regnar eller snöar. Det behöver inte vara soligt; himlen kan vara grå av moln. Ordet är vanligt i väderprognoser: Under dagen blir det uppehållsväder.',
    'ja': '「uppehållsväder」は{雨|あめ}や{雪|ゆき}が{降|ふ}らない{天気|てんき}のことです。{晴|は}れているとは{限|かぎ}らず、{空|そら}が{雲|くも}で{灰色|はいいろ}のこともあります。{天気予報|てんきよほう}でよく{使|つか}われます：「Under dagen blir det uppehållsväder（{日中|にっちゅう}は{雨|あめ}が{降|ふ}らないでしょう）」。'})
reading = ('Vad är det för väder i dag?', [
 'Varje morgon klockan sju ringer Takeshi till sin mormor Eva i Norrköping. Han bor i Göteborg. De börjar alltid med samma fråga: – Vad är det för väder hos dig i dag?',
 'I dag har Takeshi redan tittat i väderappen. Den visar elva grader och växlande molnighet. – Det ser ut att bli en fin dag här, säger han. Men det finns risk för regn i kväll.',
 'Mormor Eva läser väderprognosen från SMHI varje dag. SMHI är en myndighet som gör väderprognoser för hela Sverige. Där arbetar meteorologer som räknar på vind, temperatur och nederbörd. – Här i Norrköping ska det bli uppehållsväder hela dagen, säger hon. Och i eftermiddag ska det klarna upp.',
 '– Vädret är så ombytligt i Göteborg, säger Takeshi. I går var det sol på morgonen, men vid lunch slog vädret om. Det blev ruskväder med regn och blåst.',
 '– Så är det i Sverige, skrattar mormor. Man får alltid prata om vädret! Men nästa vecka ska det bli riktigt sommarväder. Kom och hälsa på, så sitter vi i trädgården.'],
 [ch('q1', 'detail', 'Vilken fråga ställer Takeshi och mormor alltid först?', ['Vad är det för väder hos dig?', 'Har du ätit frukost?', 'Hur mår du?', 'När kommer du hit?'],
     '– Vad är det för väder hos dig i dag?', '「そちらは{今日|きょう}どんな{天気|てんき}？」と{聞|き}きます。'),
  ch('q2', 'detail', 'Vad visar Takeshis väderapp?', ['Elva grader och växlande molnighet', 'Tjugo grader och sol', 'Regn och blåst', 'Snö och minusgrader'],
     'Den visar elva grader och växlande molnighet.', '11{度|ど}で、{晴|は}れたり{曇|くも}ったりです。'),
  ch('q3', 'usage', 'Vad betyder uppehållsväder?', ['Att det inte regnar eller snöar', 'Att det är mycket varmt', 'Att det blåser mycket', 'Att solen skiner hela dagen'],
     '– Här i Norrköping ska det bli uppehållsväder hela dagen, säger hon.', '「uppehållsväder」は{雨|あめ}も{雪|ゆき}も{降|ふ}らない{天気|てんき}のことです。'),
  tf('q4', 'detail', 'På SMHI arbetar meteorologer som gör väderprognoser.', True,
     'Där arbetar meteorologer som räknar på vind, temperatur och nederbörd.', 'SMHIでは{気象予報士|きしょうよほうし}が{風|かぜ}や{気温|きおん}、{降水量|こうすいりょう}を{計算|けいさん}して{天気予報|てんきよほう}を{作|つく}っています。'),
  tf('q5', 'inference', 'I går var det sol i Göteborg hela dagen.', False,
     'I går var det sol på morgonen, men vid lunch slog vädret om.', '{昼|ひる}ごろに{天気|てんき}が{急変|きゅうへん}して、ひどい{天気|てんき}になりました。')])
conv = ('Ni beskriver dagens väder och pratar om väderprognoser.',
 ['Vad är det för väder i dag där du är?', 'Var brukar du läsa eller höra väderprognosen?', 'Hur ser vädret ut att bli i morgon?', 'Varför pratar svenskar så mycket om vädret, tror du?'])
vd(83, 'beskriva-dagens-vader', 'Beskriva dagens väder', '{今日|きょう}の{天気|てんき}を{話|はな}す',
   'Lär dig att fråga och berätta om dagens väder, förstå en väderprognos och använda uttryck för hur vädret ser ut att bli.',
   '{今日|きょう}の{天気|てんき}について{聞|き}いたり{話|はな}したりする{言|い}い{方|かた}、{天気予報|てんきよほう}の{読|よ}み{方|かた}、これからの{天気|てんき}の{見通|みとお}しを{表|あらわ}す{表現|ひょうげん}を{学|まな}びます。',
   'B1', reading, conv, tags=['natur', 'väder'])

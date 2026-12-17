import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.brottsförebyggande.1', examples=[
    {'sv': 'Kommunen lägger mycket pengar på brottsförebyggande arbete i skolorna.', 'ja': '{市|し}は{学校|がっこう}での{犯罪予防|はんざいよぼう}の{取|と}り{組|く}みに{多|おお}くのお{金|かね}をかけています。'},
    {'sv': 'Bättre belysning i parken kan vara brottsförebyggande.', 'ja': '{公園|こうえん}の{照明|しょうめい}を{明|あか}るくすることは、{犯罪予防|はんざいよぼう}になりえます。'}])
reading = ('Vad ska straffen vara till för?', [
 'Varför har samhället straff? I en rättsstat är det bara staten som får straffa, och straffet ska passa brottet. Men vad ska straffet leda till? I dag talar man ofta om två mål.',
 'Det första målet är allmänprevention. Straffen ska avskräcka alla människor från att begå brott, och de ska sända en signal om vad samhället tycker är fel. Tanken är att de flesta följer lagen för att de vet att ett brott får följder.',
 'Det andra målet är individualprevention. Här handlar det om den person som redan har begått ett brott. Straffet ska få just den personen att inte göra det igen. Därför är återanpassning viktig. På anstalten kan fångarna studera, arbeta och gå i behandling, så att de kan leva ett liv utan brott när de har kommit ut.',
 'I kriminalpolitiken diskuterar partierna ofta straffskärpningar. Många tror att hårdare straff har en avskräckande effekt. Men många forskare menar att risken att bli tagen av polisen betyder mer än hur långt straffet är.',
 'Därför lägger samhället också pengar på brottsförebyggande arbete, till exempel bättre belysning på gatorna och mer stöd till unga. Målet är att förebygga brott innan de händer, så att alla kan känna sig trygga.'],
 [ch('q1', 'detail', 'Vad är allmänprevention?', ['Att straffen ska avskräcka alla från att begå brott', 'Att bara den som har begått brott ska påverkas', 'Att fångarna ska studera', 'Att polisen ska ha mer pengar'],
     'Straffen ska avskräcka alla människor från att begå brott, och de ska sända en signal om vad samhället tycker är fel.', '{一般予防|いっぱんよぼう}とは、{刑罰|けいばつ}によってすべての{人|ひと}に{犯罪|はんざい}を{思|おも}いとどまらせることです。'),
  tf('q2', 'detail', 'Individualprevention handlar om den person som redan har begått ett brott.', True,
     'Här handlar det om den person som redan har begått ett brott.', '{特別予防|とくべつよぼう}は、すでに{犯罪|はんざい}をした{本人|ほんにん}に{関|かか}わる{考|かんが}えです。'),
  ch('q3', 'inference', 'Varför är återanpassning viktig?', ['Den gör att färre begår brott igen', 'Den gör straffen längre', 'Den avskräcker alla i samhället', 'Den är en form av straffskärpning'],
     'Därför är återanpassning viktig.', '{社会復帰|しゃかいふっき}できれば、{本人|ほんにん}が{再|ふたた}び{犯罪|はんざい}をする{危険|きけん}が{減|へ}ります。'),
  tf('q4', 'inference', 'Enligt många forskare är ett långt straff viktigare än risken att bli tagen.', False,
     'Men många forskare menar att risken att bli tagen av polisen betyder mer än hur långt straffet är.', '{多|おお}くの{研究者|けんきゅうしゃ}は、{刑|けい}の{長|なが}さよりも{捕|つか}まる{危険|きけん}のほうが{大切|たいせつ}だと{考|かんが}えています。'),
  ch('q5', 'usage', 'Vilket är ett exempel på brottsförebyggande arbete i texten?', ['Bättre belysning på gatorna', 'Längre straff', 'Högre böter', 'Fler domstolar'],
     'Därför lägger samhället också pengar på brottsförebyggande arbete, till exempel bättre belysning på gatorna och mer stöd till unga.', '{街灯|がいとう}を{明|あか}るくすることは{犯罪予防|はんざいよぼう}の{例|れい}です。')])
conv = ('Ni diskuterar ett förslag om att höja straffen för ett vanligt brott.',
 ['Tror du att hårdare straff avskräcker människor? Varför eller varför inte?', 'Vilken signal vill du att samhället ska sända om brott?',
  'Vad är det viktigaste för att en person ska kunna leva utan brott efter fängelset?', 'Vilket brottsförebyggande arbete skulle passa i ditt område?'])
fo(163, 'varfor-samhallet-straffar', 'Varför samhället straffar', '{社会|しゃかい}が{罰|ばっ}する{理由|りゆう}',
   'Lär dig förklara vilka mål straffen har och diskutera hur samhället kan minska brotten.',
   '{刑罰|けいばつ}の{目的|もくてき}を{説明|せつめい}し、{社会|しゃかい}がどうすれば{犯罪|はんざい}を{減|へ}らせるかを{話|はな}し{合|あ}えるようになります。',
   'C1', reading, conv, tags=['juridik', 'brott'])

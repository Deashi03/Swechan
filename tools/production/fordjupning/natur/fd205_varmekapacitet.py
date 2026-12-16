import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.energiåtgång.1', examples=[{'sv': 'Att göra stål har en mycket hög energiåtgång.', 'ja': '{鋼|はがね}を{作|つく}るには、とても{多|おお}くのエネルギーが{必要|ひつよう}です。'},
 {'sv': 'Energiåtgången för att värma huset minskade efter bytet av fönster.', 'ja': '{窓|まど}を{替|か}えた{後|あと}、{家|いえ}を{暖|あたた}めるのに{必要|ひつよう}なエネルギーが{減|へ}りました。'}])
reading = ('Ämnen som håller värmen', [
 'Om man tillför lika mycket energi till ett kilo vatten och ett kilo järn, blir temperaturhöjningen inte lika stor. Järnet blir mycket varmare än vattnet. Det beror på att olika ämnen har olika värmekapacitet. Vatten har hög värmekapacitet: det behövs mycket energi för att det ska bli varmare, och det håller värmen länge.',
 'Det märks i hemmet. En varmvattenberedare kan hålla flera hundra liter vatten varmt i många timmar. Men om hela familjen duschar länge tar det varma vattnet slut, och det tar tid innan nytt vatten har blivit varmt. Energiåtgången för varmvatten är därför en stor del av husets energi.',
 'I köket finns ett annat exempel. En gjutjärnsgryta är tung, och det tar lång tid innan den blir varm. Men sedan håller den värmen länge, även efter att man har stängt av spisen. Man måste ta i den med en grytlapp, och man ska ställa den på en grytlapp så att bordet inte skadas.',
 'Värmekapaciteten påverkar också klimatet. En solig dag i juli blir en sandstrand het, medan vattnet fortfarande känns svalt. Havet blir varmt långsamt på sommaren och kallt långsamt på vintern. Därför har platser vid havet ett kustklimat, med mild vinter och inte så varm sommar. Långt från havet är det inlandsklimat, med kall vinter och varm sommar.',
 'Att något håller värmen länge är inte samma sak som att det isolerar bra. Ett hus med hög värmeförlust släpper ut värmen genom väggar, tak och fönster, hur tunga väggarna än är. För att spara energi behöver man därför både material som lagrar värme och bra isolering.'],
 [ch('q1', 'detail', 'Vad händer om man tillför lika mycket energi till ett kilo vatten och ett kilo järn?', ['Järnet blir varmare än vattnet', 'Vattnet blir varmare än järnet', 'Båda får samma temperatur', 'Inget av dem blir varmare'],
     'Järnet blir mycket varmare än vattnet.', '{同|おな}じエネルギーを{加|くわ}えると、{鉄|てつ}のほうが{水|みず}よりずっと{熱|あつ}くなります。'),
  tf('q2', 'detail', 'En gjutjärnsgryta blir varm mycket snabbt.', False,
     'En gjutjärnsgryta är tung, och det tar lång tid innan den blir varm.', '{鋳鉄|ちゅうてつ}の{鍋|なべ}は{重|おも}く、{温|あたた}まるまで{時間|じかん}がかかります。'),
  ch('q3', 'usage', 'Vilket ord passar? ”I Göteborg är vintern mild tack vare …”', ['kustklimatet', 'inlandsklimatet', 'värmeförlusten', 'energiåtgången'],
     'Därför har platser vid havet ett kustklimat, med mild vinter och inte så varm sommar.', '{海|うみ}の{近|ちか}くの{町|まち}は{海洋性気候|かいようせいきこう}なので、{冬|ふゆ}が{穏|おだ}やかです。'),
  ch('q4', 'inference', 'Varför kan det varma vattnet ta slut när familjen duschar?', ['Det tar tid att värma nytt vatten', 'Varmvattenberedaren har låg värmekapacitet', 'Vattnet blir kallt i rören på natten', 'Grytlappen tar värmen'],
     'Men om hela familjen duschar länge tar det varma vattnet slut, och det tar tid innan nytt vatten har blivit varmt.', '{水|みず}は{温|あたた}まるのに{多|おお}くのエネルギーと{時間|じかん}がかかるので、すぐには{新|あたら}しいお{湯|ゆ}ができません。'),
  tf('q5', 'inference', 'Tunga väggar räcker inte för att ett hus ska hålla värmen.', True,
     'För att spara energi behöver man därför både material som lagrar värme och bra isolering.', 'エネルギーを{節約|せつやく}するには、{熱|ねつ}をためる{材料|ざいりょう}とよい{断熱|だんねつ}の{両方|りょうほう}が{必要|ひつよう}です。')])
conv = ('Ni pratar om värme i hemmet och i klimatet.',
 ['Har det varma vattnet någon gång tagit slut hemma hos dig?', 'Lagar du mat i en gjutjärnsgryta? Vad tycker du om den?',
  'Bor du helst i ett kustklimat eller ett inlandsklimat? Varför?', 'Vad kan man göra för att minska värmeförlusten i ett hus?'])
fd(205, 'varmekapacitet', 'Värmekapacitet', '{熱容量|ねつようりょう}',
   'Lär dig förklara varför olika ämnen blir varma olika snabbt, och hur det märks i köket, i badrummet och i klimatet vid kusten och i inlandet.',
   'なぜ{物質|ぶっしつ}によって{温|あたた}まる{速|はや}さが{違|ちが}うのかを{説明|せつめい}し、それが{台所|だいどころ}や{浴室|よくしつ}、{海岸|かいがん}と{内陸|ないりく}の{気候|きこう}にどう{表|あらわ}れるかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['fysik', 'värme'])

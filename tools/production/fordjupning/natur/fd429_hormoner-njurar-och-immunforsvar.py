import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
fix('s.nefron.1', defSv='En av de mycket små filterenheterna i njuren, där vatten och avfall filtreras ut ur blodet.',
 defJa='{腎臓|じんぞう}の{中|なか}にある、{血液|けつえき}から{水|みず}と{老廃物|ろうはいぶつ}をこし{出|だ}すとても{小|ちい}さなろ{過|か}の{単位|たんい}。',
 explanation={'sv': 'Ett nefron består av ett litet nystan av kapillärer och ett långt, tunt rör. I nystanet filtreras vatten, salt, socker och avfallsämnen ut ur blodet. I röret tar kroppen tillbaka det den behöver, till exempel det mesta av vattnet och sockret. Det som blir kvar kissar man ut.',
  'ja': 'ネフロンは、{毛細血管|もうさいけっかん}の{小|ちい}さな{玉|たま}（{糸球体|しきゅうたい}）と、{細長|ほそなが}い{管|くだ}からできています。{玉|たま}の{部分|ぶぶん}で、{水|みず}、{塩分|えんぶん}、{糖|とう}、{老廃物|ろうはいぶつ}が{血液|けつえき}からこし{出|だ}されます。{管|くだ}の{部分|ぶぶん}で、{水|みず}や{糖|とう}のほとんどなど、{体|からだ}に{必要|ひつよう}なものが{取|と}り{戻|もど}されます。{残|のこ}ったものは{尿|にょう}として{体|からだ}の{外|そと}に{出|で}ます。'})
fix('s.urea.1', explanation={'sv': 'När kroppen bryter ner protein bildas det giftiga ämnet ammoniak. Levern gör om det till urea, som är mycket mindre farligt. Urean går med blodet till njurarna, och sedan kissar man ut den. Urea finns också i en del hudkrämer, eftersom det gör huden mjuk.',
  'ja': '{体|からだ}がたんぱく{質|しつ}を{分解|ぶんかい}すると、{有毒|ゆうどく}なアンモニアができます。{肝臓|かんぞう}はそれを、ずっと{害|がい}の{少|すく}ない{尿素|にょうそ}に{変|か}えます。{尿素|にょうそ}は{血液|けつえき}で{腎臓|じんぞう}に{運|はこ}ばれ、{尿|にょう}として{体|からだ}の{外|そと}に{出|で}ていきます。{肌|はだ}をやわらかくするので、{一部|いちぶ}の{保湿|ほしつ}クリームにも{入|はい}っています。'})
fix('s.immunförsvar.1', explanation={'sv': 'Immunförsvaret är kroppens försvar mot sjukdomar. Det består av bland annat vita blodkroppar, antikroppar och små körtlar. När något farligt kommer in i kroppen känner immunförsvaret igen det och försöker ta bort det. Det minns också sjukdomar man har haft, så att man ofta inte blir sjuk av samma sak igen.',
  'ja': '「immunförsvar」は{病気|びょうき}に{対|たい}する{体|からだ}の{防御|ぼうぎょ}です。{白血球|はっけっきゅう}・{抗体|こうたい}・{小|ちい}さな{腺|せん}などでできています。{危険|きけん}なものが{体|からだ}に{入|はい}ると、それを{見分|みわ}けて{取|と}り{除|のぞ}こうとします。かかったことのある{病気|びょうき}を{覚|おぼ}えているので、{同|おな}じ{病気|びょうき}に{二度|にど}かからないことも{多|おお}いです。'})
reading = ('Kroppen styr, renar och skyddar sig', [
 'Hormoner styr många av kroppens förändringar. I puberteten börjar kroppen göra mer könshormoner, som östrogen och testosteron. Då förändras kroppen: rösten blir mörkare, brösten växer eller håret växer på nya ställen. Ett annat hormon, melatonin, gör oss sömniga när det blir mörkt. Ljus från skärmar gör att kroppen gör mindre melatonin, och därför kan det vara svårt att somna efter en kväll med mobilen.',
 'Njurarna renar blodet. Blodet består av blodkroppar och blodplasma, en gul vätska som mest är vatten. I blodplasman finns också salt, socker och avfallsprodukter, alltså ämnen som kroppen inte behöver. En viktig avfallsprodukt är urea, som bildas i levern när kroppen bryter ner protein.',
 'Varje njure har ungefär en miljon nefron, mycket små filter. I nefronet filtreras vatten, salt, socker och urea ut ur blodet. Sedan tar kroppen tillbaka det mesta av vattnet och sockret. Det som blir kvar kissar man ut. Kaffe och alkohol är vattendrivande, och då behöver man gå på toaletten oftare.',
 'Kroppen måste också skydda sig mot bakterier och virus. Det gör immunförsvaret. En viktig del av det är de vita blodkropparna, som känner igen det som är farligt och tar bort det. När man har en infektion ökar antalet vita blodkroppar.',
 'Vita blodkroppar finns också i lymfkörtlarna, små körtlar på halsen, i armhålorna och på andra ställen. När man är sjuk kan lymfkörtlarna bli svullna och ömma, och därför känner läkaren ofta på halsen.'],
 [ch('q1', 'detail', 'Vad gör melatonin?', ['Det gör oss sömniga', 'Det får håret att växa', 'Det renar blodet', 'Det skyddar mot bakterier'],
     'Ett annat hormon, melatonin, gör oss sömniga när det blir mörkt.', 'メラトニンは、{暗|くら}くなると{私|わたし}たちを{眠|ねむ}くさせるホルモンです。'),
  tf('q2', 'detail', 'Urea bildas i levern.', True,
     'En viktig avfallsprodukt är urea, som bildas i levern när kroppen bryter ner protein.', '{尿素|にょうそ}は、たんぱく{質|しつ}が{分解|ぶんかい}されるときに{肝臓|かんぞう}でつくられます。'),
  ch('q3', 'usage', 'Vad betyder det att kaffe är vattendrivande?', ['Man behöver gå på toaletten oftare', 'Man blir mer törstig', 'Man blir sömnig', 'Man blir sjuk'],
     'Kaffe och alkohol är vattendrivande, och då behöver man gå på toaletten oftare.', 'コーヒーやアルコールには{利尿作用|りにょうさよう}があり、トイレに{行|い}く{回数|かいすう}が{増|ふ}えます。'),
  tf('q4', 'inference', 'Kroppen tar tillbaka nästan inget av vattnet som filtreras i njurarna.', False,
     'Sedan tar kroppen tillbaka det mesta av vattnet och sockret.', 'こし{出|だ}された{水|みず}と{糖|とう}のほとんどは、{体|からだ}に{取|と}り{戻|もど}されます。'),
  ch('q5', 'inference', 'Varför känner läkaren ofta på halsen när man är sjuk?', ['Lymfkörtlarna kan bli svullna', 'Njurarna sitter där', 'Där görs melatonin', 'Där finns blodplasman'],
     'När man är sjuk kan lymfkörtlarna bli svullna och ömma, och därför känner läkaren ofta på halsen.', '{病気|びょうき}のときはリンパ{節|せつ}が{腫|は}れることがあるので、{医者|いしゃ}は{首|くび}を{触|さわ}って{調|しら}べます。')])
conv = ('Ni pratar om sömn, hälsa och kroppen.',
 ['Tittar du på mobilen innan du ska sova? Påverkar det din sömn?', 'Hur mycket vatten dricker du en vanlig dag?',
  'Vad gör du för att hålla immunförsvaret starkt på vintern?', 'Har du varit hos en läkare som kände på lymfkörtlarna? Vad hade du för problem?'])
fd(429, 'hormoner-njurar-och-immunforsvar', 'Hormoner, njurar och immunförsvar', 'ホルモン、{腎臓|じんぞう}、{免疫|めんえき}',
   'Lär dig förklara hur hormoner påverkar kroppen, hur njurarna renar blodet och hur immunförsvaret skyddar oss.',
   'ホルモンが{体|からだ}にどう{影響|えいきょう}するか、{腎臓|じんぞう}がどのように{血液|けつえき}をきれいにするか、{免疫|めんえき}がどのように{私|わたし}たちを{守|まも}るかを{説明|せつめい}できるようになります。',
   'B2', reading, conv, tags=['biologi', 'kroppen'])

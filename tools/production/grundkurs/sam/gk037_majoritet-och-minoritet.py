import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gk import *
fix('s.enhällig.1', explanation={
    'sv': 'Ett enhälligt beslut är ett beslut där alla röstar likadant och ingen säger nej. Ordet är formellt och används mest om beslut och omröstningar. Om människor säger man hellre att alla är överens.',
    'ja': '「enhällig」は、{全員|ぜんいん}が{同|おな}じように{投票|とうひょう}し、{誰|だれ}も{反対|はんたい}しなかった{決定|けってい}について{言|い}います。かたい{言葉|ことば}で、おもに{決定|けってい}や{投票|とうひょう}について{使|つか}います。{人|ひと}について{言|い}うときは、「alla är överens（みんなの{意見|いけん}が{一致|いっち}している）」のほうがよく{使|つか}われます。'})

reading = ('Vart ska klassen åka?', [
 'Klass 9B ska bestämma vart de ska åka på klassresa. Läraren håller en omröstning. 17 elever vill åka till Göteborg, och åtta vill åka till Kiruna. Två elever lägger ned sin röst. Göteborg vinner med enkel majoritet.',
 'Men en minoritet i klassen är ledsen. Maja kan kanske inte följa med om resan blir för dyr. Klassen pratar igen. De röstar ned ett förslag om att bo på ett dyrt hotell, och resan blir en dag kortare och billigare. När de röstar en gång till är beslutet enhälligt.',
 'Läraren förklarar att det är likadant i samhället. I en demokrati bestämmer majoriteten, men den måste respektera minoriteten och lyssna på den. Majoriteten får till exempel inte bestämma att en liten grupp inte ska få rösta eller tala sitt eget språk.',
 'Därför har Sverige lagar som ska skydda minoriteter. Fem minoritetsspråk har ett särskilt skydd i lagen, till exempel finska och samernas språk. Samerna har levt i norra delen av Sverige, Norge och Finland i mycket lång tid.',
 'Maja tänker på sin mormor, som pratar finska hemma. Mormor har länge engagerat sig i en förening för finska i Sverige. – Det är bra att även små grupper har inflytande, säger Maja. Hälften av klassen håller med henne direkt.'],
 [ch('q1', 'detail', 'Hur många elever lägger ned sin röst?', ['Två', 'Åtta', '17', 'Ingen'],
     'Två elever lägger ned sin röst.', '{二人|ふたり}の{生徒|せいと}が{棄権|きけん}します。'),
  ch('q2', 'inference', 'Varför är Maja ledsen?', ['Resan kan bli för dyr för henne', 'Hon ville åka till Göteborg', 'Hon fick inte rösta', 'Hon tycker inte om klassen'],
     'Maja kan kanske inte följa med om resan blir för dyr.', '{旅行|りょこう}が{高|たか}すぎると、{参加|さんか}できないかもしれないからです。'),
  tf('q3', 'detail', 'När klassen röstar en gång till är alla överens.', True,
     'När de röstar en gång till är beslutet enhälligt.', '2{回目|かいめ}の{投票|とうひょう}では{全員一致|ぜんいんいっち}でした。'),
  ch('q4', 'usage', 'Vilket ord passar? ”Mormor lägger mycket tid och kraft på föreningen. Hon … i den.”', ['engagerar sig', 'röstar ned', 'lägger ned sin röst', 'har majoritet'],
     'Mormor har länge engagerat sig i en förening för finska i Sverige.', '{大切|たいせつ}だと{思|おも}うことに{時間|じかん}と{力|ちから}を{使|つか}うことを「engagera sig」と{言|い}います。'),
  tf('q5', 'detail', 'Sverige har tre minoritetsspråk som har ett särskilt skydd i lagen.', False,
     'Fem minoritetsspråk har ett särskilt skydd i lagen, till exempel finska och samernas språk.', '{法律|ほうりつ}で{特別|とくべつ}に{守|まも}られている{少数言語|しょうすうげんご}は{五|いつ}つあります。')])
conv = ('Ni pratar om hur man fattar beslut i en grupp och om hur små grupper kan få inflytande.',
 ['Har du varit med i en omröstning där du var i minoritet? Hur kändes det?', 'När är det bättre att prata tills alla är överens än att rösta?',
  'Finns det minoriteter med egna språk i Japan?', 'Hur kan ett samhälle skydda små språk?'])
gk(37, 'majoritet-och-minoritet', 'Majoritet och minoritet', '{多数派|たすうは}と{少数派|しょうすうは}',
   'Lär dig hur en grupp fattar beslut genom att rösta, och varför majoriteten i en demokrati också måste skydda minoriteten.',
   'グループが{投票|とうひょう}でどのように{決定|けってい}するか、そして{民主主義|みんしゅしゅぎ}ではなぜ{多数派|たすうは}が{少数派|しょうすうは}を{守|まも}らなければならないかを{学|まな}びます。',
   'B2', reading, conv, tags=['politik', 'demokrati'],
   factSources=[('De nationella minoritetsspråken i Sverige är finska, jiddisch, meänkieli, romani chib och samiska.', 'Lag (2009:724) om nationella minoriteter och minoritetsspråk (riksdagen.se, minoritet.se)', 'årligen'),
                ('Samerna är Sveriges urfolk och har levt i norra Sverige, Norge, Finland och på Kolahalvön sedan mycket lång tid.', 'Sametinget (sametinget.se)', 'aldrig'),
                ('Riksdagens beslut fattas normalt med mer än hälften av de röstandes röster.', 'Regeringsformen 4 kap. 7 § (riksdagen.se)', 'årligen')])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *
fix('s.offentlig-rätt.1', explanation={
    'sv': 'Offentlig rätt handlar om förhållandet mellan staten och kommunerna å ena sidan och människor och företag å andra sidan. Där kan staten bestämma över människor, till exempel ta ut skatt eller ge tillstånd. Till den offentliga rätten hör bland annat reglerna om hur landet styrs, om myndigheternas beslut och om brott och straff.',
    'ja': '「offentlig rätt（{公法|こうほう}）」は、{国|くに}や{自治体|じちたい}などの「{公|おおやけ}」と{個人|こじん}や{会社|かいしゃ}との{関係|かんけい}を{扱|あつか}います。そこでは、{税金|ぜいきん}を{取|と}ったり{許可|きょか}を{出|だ}したりして、{公|おおやけ}が{人|ひと}びとについて{決|き}めることができます。{国|くに}の{治|おさ}め{方|かた}、{役所|やくしょ}の{決定|けってい}、{犯罪|はんざい}と{刑罰|けいばつ}についての{規則|きそく}などが{公法|こうほう}に{含|ふく}まれます。'})
fix('s.civilrätt.1', examples=[
    {'sv': 'Hon är expert på civilrätt.', 'ja': '{彼女|かのじょ}は{民事法|みんじほう}の{専門家|せんもんか}です。'},
    {'sv': 'Frågor om hyra och arv hör till civilrätten.', 'ja': '{家賃|やちん}や{相続|そうぞく}をめぐる{問題|もんだい}は{民事法|みんじほう}の{分野|ぶんや}に{入|はい}ります。'}])
fix('s.civilklädd.1', defSv='Om en polis: som har vanliga kläder och inte de särskilda kläder som poliser brukar ha.',
    explanation={'sv': 'En civilklädd polis ser ut som vem som helst, men är polis i tjänst. Civilklädda poliser arbetar ofta där polisens vanliga kläder skulle synas för mycket. När en civilklädd polis ingriper, visar hen sin legitimation.',
                 'ja': '{私服|しふく}の{警察官|けいさつかん}は、{見|み}た{目|め}はふつうの{人|ひと}ですが、{勤務中|きんむちゅう}の{警察官|けいさつかん}です。{制服|せいふく}だと{目立|めだ}ちすぎる{場所|ばしょ}でよく{働|はたら}きます。{私服|しふく}の{警察官|けいさつかん}が{介入|かいにゅう}するときは、{身分証|みぶんしょう}を{見|み}せます。'})
reading = ('Två stora delar av juridiken', [
 'Juridiken är delad i många rättsområden, till exempel regler om familjen, om arbete eller om skatt. Men man kan också dela in den i två stora delar: offentlig rätt och privaträtt. Skillnaden handlar om vem som står på varje sida.',
 'Offentlig rätt gäller förhållandet mellan det allmänna och människor eller företag. Med det allmänna menar man staten, regionerna och kommunerna. Där kan det allmänna bestämma över människor, till exempel ta ut skatt eller ge tillstånd att bygga ett hus. Även polisens arbete hör hit. En polis som arbetar civilklädd, alltså i vanliga kläder, använder ändå det allmännas makt när hon stoppar någon på gatan.',
 'Privaträtt gäller förhållandet mellan privatpersoner och företag, till exempel när de köper, säljer eller hyr av varandra. Där bestämmer ingen över den andra. Ett annat ord för privaträtt är civilrätt. Om du köper en gammal soffa av en privatperson och den går sönder, är det en fråga för civilrätten.',
 'När en domstol ska tillämpa en regel på ett fall, börjar den ofta med huvudregeln, alltså det som gäller i de flesta fall. Sedan kontrollerar den om det finns något undantag. Ibland nämner en regel bara vissa fall. Då kan man tolka den motsatsvis och säga att den inte gäller i andra fall. Om en skylt säger att hundar inte får komma in, kan man motsatsvis säga att katter får det. Men så enkelt är det inte alltid.'],
 [ch('q1', 'detail', 'Vad menar man med det allmänna?', ['Staten, regionerna och kommunerna', 'Alla privatpersoner', 'Alla företag i landet', 'Alla som arbetar med juridik'],
     'Med det allmänna menar man staten, regionerna och kommunerna.', '「det allmänna」とは、{国|くに}、{地域|ちいき}（region）、{市町村|しちょうそん}（kommun）のことです。'),
  tf('q2', 'detail', 'Ett annat ord för privaträtt är civilrätt.', True,
     'Ett annat ord för privaträtt är civilrätt.', '「privaträtt（{私法|しほう}）」の{別|べつ}の{言|い}い{方|かた}は「civilrätt（{民事法|みんじほう}）」です。'),
  ch('q3', 'usage', 'Vilket ord passar? Domstolen ska … lagen på fallet.', ['tillämpa', 'motsatsvis', 'privatperson', 'huvudregel'],
     'När en domstol ska tillämpa en regel på ett fall, börjar den ofta med huvudregeln, alltså det som gäller i de flesta fall.', '「tillämpa en regel på ett fall」は「ある{事件|じけん}に{規則|きそく}を{適用|てきよう}する」という{意味|いみ}です。'),
  tf('q4', 'inference', 'Om man köper en soffa av en privatperson och den går sönder, är det en fråga för den offentliga rätten.', False,
     'Om du köper en gammal soffa av en privatperson och den går sönder, är det en fråga för civilrätten.', '{個人|こじん}どうしの{売|う}り{買|か}いなので、{公法|こうほう}ではなく{民事法|みんじほう}の{問題|もんだい}です。'),
  ch('q5', 'inference', 'Vad kan man motsatsvis säga om en skylt säger att hundar inte får komma in?', ['Att katter får komma in', 'Att inga djur får komma in', 'Att hundar ändå får komma in', 'Att skylten inte gäller'],
     'Om en skylt säger att hundar inte får komma in, kan man motsatsvis säga att katter får det.', '{反対解釈|はんたいかいしゃく}では、{犬|いぬ}だけが{禁止|きんし}されているなら、{猫|ねこ}は{入|はい}ってよいと{考|かんが}えます。')])
conv = ('Ni pratar om vilka regler som gäller i olika situationer i vardagen.',
 ['Vilka situationer i din vardag hör till den offentliga rätten, och vilka till civilrätten?', 'Har du köpt något av en privatperson? Gick det bra?',
  'Vilket rättsområde skulle du vilja arbeta med, om du var jurist?', 'Tycker du att det är bra att poliser kan arbeta civilklädda? Varför?'])
fo(63, 'offentlig-och-privat-ratt', 'Offentlig och privat rätt', '{公法|こうほう}と{私法|しほう}',
   'Lär dig skilja mellan regler som gäller det allmänna och regler som gäller mellan människor, och förstå hur en domstol använder en regel.',
   '{公|おおやけ}にかかわる{規則|きそく}と{人|ひと}どうしの{間|あいだ}の{規則|きそく}を{区別|くべつ}し、{裁判所|さいばんしょ}が{規則|きそく}をどのように{使|つか}うかを{理解|りかい}できるようになります。',
   'C1', reading, conv, tags=['juridik'])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fo import *

fix('s.tala-för.1', explanation={'sv': 'Man säger att något talar för något, till exempel att ett spår talar för att en person har varit på en plats. Lagen säger att polisen ska ta fram både det som talar för och det som talar emot att en person har gjort ett brott.',
    'ja': '「tala för」は、{何|なに}かの{根拠|こんきょ}になることです。たとえば、ある{痕跡|こんせき}が、ある{人|ひと}がその{場所|ばしょ}にいたことを{示|しめ}す、というときに{使|つか}います。{法律|ほうりつ}は、ある{人|ひと}が{罪|つみ}を{犯|おか}したことを{示|しめ}す{点|てん}も、そうでないことを{示|しめ}す{点|てん}も{集|あつ}めるよう{警察|けいさつ}に{求|もと}めています。'})
fix('s.evidens.1', usageNote={'sv': 'Bevisning betyder ungefär samma sak, men ordet används mest inom juridiken, till exempel i domstolen.',
    'ja': '「bevisning」もほぼ{同|おな}じ{意味|いみ}ですが、{裁判所|さいばんしょ}など、おもに{法律|ほうりつ}の{分野|ぶんや}で{使|つか}われます。'})
fix('s.bevisning.1', examples=[{'sv': 'Bevisningen mot den tilltalade är stark.', 'ja': '{被告人|ひこくにん}に{不利|ふり}な{証拠|しょうこ}は{強力|きょうりょく}です。'},
    {'sv': 'Domstolen fick ingen skriftlig bevisning, bara vittnesmål.', 'ja': '{裁判所|さいばんしょ}には{書証|しょしょう}が{出|だ}されず、{証言|しょうげん}だけでした。'}])
fix('s.evidensbaserad.1', explanation={'sv': 'Evidensbaserad betyder att man har prövat och mätt att något fungerar. Ordet är vanligt inom vård, skola och socialt arbete, till exempel evidensbaserad vård. I Sverige ska vården bygga på vetenskap och på erfarenhet som har prövats.',
    'ja': '「evidensbaserad」は、{効果|こうか}があることを{試|ため}して{測|はか}って{確|たし}かめた、という{意味|いみ}です。「evidensbaserad vård（エビデンスに{基|もと}づく{医療|いりょう}）」のように、{医療|いりょう}、{学校|がっこう}、{社会福祉|しゃかいふくし}の{分野|ぶんや}でよく{使|つか}われます。スウェーデンでは、{医療|いりょう}は{科学|かがく}と{確|たし}かめられた{経験|けいけん}に{基|もと}づかなければなりません。'})

reading = ('Hur vet vi att något stämmer?', [
 'Både forskare och domstolar måste ofta fråga sig om ett påstående stämmer. De letar efter det som talar för och det som talar emot. Inom forskning och vård kallas sådana belägg ofta evidens. I domstolen talar man i stället om bevisning.',
 'Alla belägg är inte lika starka. Om en person berättar något som hon bara har hört från andra, är det hörsägen. Det är svagt som belägg, eftersom den som berättar inte själv var med. En forskare som läser en gammal text frågar därför om den som skrev texten själv såg det som hände.',
 'Anekdotiska belägg är också svaga. Om några personer säger att en dryck hjälpte mot huvudvärk, kan det vara sant, men det kan också finnas andra orsaker. För att belägga att något fungerar behöver man pröva det på många personer och jämföra.',
 'Därför vill vården vara evidensbaserad. Det betyder att metoderna ska bygga på resultat från forskning, inte bara på vana eller tro.',
 'Ibland räcker ett enda motbevis. Om en teori säger att alla svanar är vita, räcker det att hitta en svart svan för att visa att teorin är fel. Den som vill rättfärdiga en åsikt bör alltså inte bara leta efter det som talar för den, utan också ärligt titta på det som talar emot.',
 ], [
 ch('q1', 'detail', 'Vad kallas belägg i domstolen?', ['Bevisning', 'Evidens', 'Hörsägen', 'Motbevis'],
    'I domstolen talar man i stället om bevisning.',
    '{裁判所|さいばんしょ}では、{証拠|しょうこ}のことを「bevisning」と{言|い}います。'),
 ch('q2', 'usage', 'Vad betyder hörsägen?', ['Något man bara har hört från andra', 'Något man har sett själv', 'Ett resultat från forskning', 'Ett papper i domstolen'],
    'Om en person berättar något som hon bara har hört från andra, är det hörsägen.',
    '「hörsägen」は、{自分|じぶん}で{見|み}たのではなく、ほかの{人|ひと}から{聞|き}いただけのことです。'),
 tf('q3', 'detail', 'Anekdotiska belägg är starka belägg.', False,
    'Anekdotiska belägg är också svaga.',
    '{個人|こじん}の{体験談|たいけんだん}に{基|もと}づく{根拠|こんきょ}は{弱|よわ}いものです。'),
 ch('q4', 'inference', 'Varför kan ett enda motbevis räcka?', ['Det kan visa att en teori är fel', 'Det är alltid ett vittnesmål', 'Domstolen bestämmer det', 'Det kommer alltid från vården'],
    'Om en teori säger att alla svanar är vita, räcker det att hitta en svart svan för att visa att teorin är fel.',
    '「すべての{白鳥|はくちょう}は{白|しろ}い」という{理論|りろん}は、{黒|くろ}い{白鳥|はくちょう}が{一羽|いちわ}{見|み}つかるだけで{誤|あやま}りだとわかります。'),
 tf('q5', 'inference', 'Den som vill rättfärdiga en åsikt ska bara leta efter det som talar för den.', False,
    'Den som vill rättfärdiga en åsikt bör alltså inte bara leta efter det som talar för den, utan också ärligt titta på det som talar emot.',
    '{自分|じぶん}の{意見|いけん}を{正当化|せいとうか}するには、{反対|はんたい}の{根拠|こんきょ}にも{正直|しょうじき}に{目|め}を{向|む}けるべきです。'),
 ])
conv = ('Ni pratar om hur man vet om något är sant.',
 ['Har du hört något som visade sig bara vara hörsägen?', 'Varför tror många människor på anekdotiska belägg?',
  'Hur kan du ta reda på om ett råd om hälsa är evidensbaserat?', 'Hur skulle du rättfärdiga en åsikt som du har?'])
fo(191, 'evidens-och-belagg', 'Evidens och belägg', 'エビデンスと{根拠|こんきょ}',
   'Lär dig förklara skillnaden mellan starka och svaga belägg och resonera om vad som talar för och emot ett påstående.',
   '{強|つよ}い{根拠|こんきょ}と{弱|よわ}い{根拠|こんきょ}の{違|ちが}いを{説明|せつめい}し、ある{主張|しゅちょう}に{賛成|さんせい}する{根拠|こんきょ}と{反対|はんたい}する{根拠|こんきょ}について{論|ろん}じられるようになります。',
   'C1', reading, conv, tags=['historia', 'filosofi', 'kunskapsteori'])

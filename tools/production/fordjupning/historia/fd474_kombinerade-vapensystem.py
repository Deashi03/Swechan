import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fd import *
reading = ('Många vapen som arbetar tillsammans', [
 'Under 1900-talet lärde sig arméerna en viktig sak: inget vapen klarar sig ensamt. En stridsvagn utan infanteri är lätt att anfalla från sidan, och infanteri utan skydd är lätt att träffa. Därför bygger moderna arméer på kombinerade vapensystem, där olika vapen hjälper varandra.',
 'Infanteriet åker ofta i ett stridsfordon, en stor och skyddad bil med en kanon, som för soldaterna fram till striden och sedan skyddar dem med sin eld. Soldaterna själva bär hjälm och skyddsväst, som skyddar överkroppen mot kulor. Sverige har tillverkat ett eget stridsfordon som också används i flera andra länder.',
 'Längre bak står artilleriet. En haubits är en stor kanon som kan skjuta granater flera mil, och en granatkastare är ett mindre rör som skjuter granater högt upp i luften, så att de faller ner bakom ett hinder. När de egna soldaterna ska gå framåt ger artilleriet eldunderstöd: det skjuter mot fienden så att den måste ta skydd. Från luften kan en attackhelikopter anfalla fiendens stridsvagnar.',
 'För att allt detta ska fungera behövs en stab, en grupp officerare som hjälper befälhavaren att planera och styra. Staben bestämmer när artilleriet ska skjuta och när fordonen ska köra fram. En bra manöver, där trupperna snabbt flyttar sig till ett bättre läge, kan vinna en strid utan stora förluster.',
 'Men inget av detta går att planera utan underrättelser, alltså kunskap om var fienden är och vad den tänker göra. Underrättelser kommer från soldater som spanar, från flygplan och från satelliter, men också från landets underrättelsetjänst, som i hemlighet samlar in information om andra länder.'],
 [ch('q1', 'inference', 'Varför bygger moderna arméer på kombinerade vapensystem?', ['Inget vapen klarar sig ensamt', 'Det är billigare med ett vapen', 'Stridsvagnar behövs inte längre', 'Soldaterna vill ha många vapen'],
     'Under 1900-talet lärde sig arméerna en viktig sak: inget vapen klarar sig ensamt.', '20{世紀|せいき}に{軍隊|ぐんたい}は、どの{兵器|へいき}も{単独|たんどく}ではうまくいかないという{大切|たいせつ}なことを{学|まな}びました。'),
  ch('q2', 'detail', 'Vad gör ett stridsfordon?', ['För soldaterna fram och skyddar dem med sin eld', 'Skjuter granater flera mil', 'Flyger över fienden', 'Samlar in hemlig information'],
     'Infanteriet åker ofta i ett stridsfordon, en stor och skyddad bil med en kanon, som för soldaterna fram till striden och sedan skyddar dem med sin eld.', '{歩兵|ほへい}はよく{歩兵戦闘車|ほへいせんとうしゃ}に{乗|の}ります。これは{兵士|へいし}を{戦場|せんじょう}まで{運|はこ}び、その{後|あと}{砲火|ほうか}で{守|まも}ります。'),
  tf('q3', 'detail', 'En granatkastare skjuter granater högt upp i luften, så att de faller ner bakom ett hinder.', True,
     'En haubits är en stor kanon som kan skjuta granater flera mil, och en granatkastare är ett mindre rör som skjuter granater högt upp i luften, så att de faller ner bakom ett hinder.', '{迫撃砲|はくげきほう}は{砲弾|ほうだん}を{高|たか}く{打|う}ち{上|あ}げ、{障害物|しょうがいぶつ}の{向|む}こうに{落|お}とす{小|ちい}さな{筒|つつ}です。'),
  ch('q4', 'usage', 'Vad betyder det att artilleriet ger eldunderstöd?', ['Det skjuter så att de egna soldaterna kan gå framåt', 'Det lagar mat åt soldaterna', 'Det tar hand om skadade', 'Det kör soldaterna hem'],
     'När de egna soldaterna ska gå framåt ger artilleriet eldunderstöd: det skjuter mot fienden så att den måste ta skydd.', '{味方|みかた}の{兵士|へいし}が{前進|ぜんしん}するとき、{砲兵|ほうへい}は{敵|てき}を{撃|う}って{隠|かく}れさせ、{火力支援|かりょくしえん}をします。'),
  tf('q5', 'inference', 'Utan underrättelser är det svårt att planera en strid.', True,
     'Men inget av detta går att planera utan underrättelser, alltså kunskap om var fienden är och vad den tänker göra.', '{敵|てき}がどこにいて{何|なに}をしようとしているかという{情報|じょうほう}がなければ、どれも{計画|けいかく}できません。')])
conv = ('Ni pratar om hur moderna arméer är uppbyggda.',
 ['Varför tror du att det är så viktigt att olika vapen arbetar tillsammans?', 'Vad tycker du om att Sverige tillverkar och säljer vapen till andra länder?',
  'Vilken roll tror du att underrättelsetjänsten har i fredstid?', 'Hur ser försvaret ut i Japan, tror du?'])
fd(474, 'kombinerade-vapensystem', 'Kombinerade vapensystem', '{諸兵科連合|しょへいかれんごう}',
   'Lär dig förklara hur en modern armé låter olika vapen hjälpa varandra och vem som planerar och styr striden. Du kan också beskriva varför kunskap om fienden är så viktig.',
   '{現代|げんだい}の{軍隊|ぐんたい}が{異|こと}なる{兵器|へいき}をどのように{助|たす}け{合|あ}わせるか、{誰|だれ}が{戦闘|せんとう}を{計画|けいかく}し{指揮|しき}するかを{説明|せつめい}できるようになります。また、{敵|てき}についての{情報|じょうほう}がなぜそれほど{大切|たいせつ}かも{説明|せつめい}できます。',
   'B2', reading, conv, tags=['historia', 'krig', 'försvar'])

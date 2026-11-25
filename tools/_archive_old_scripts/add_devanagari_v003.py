"""Add `dialogue_roman` (natural spoken Delhi spelling) and `dialogue_devanagari` to FLOW_SHOTLIST_V003.json.
Devanagari is written the way the line is SPOKEN in everyday Delhi Hindustani (not shuddh Hindi):
used for (a) Devanagari-prompt tests in Flow and (b) the Chatterbox re-voice in post (tools/voice/revoice_ep1.py).
Run: python -I tools/add_devanagari_v003.py
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent.parent / "episodes" / "S01E01"

# shot: (natural roman, devanagari)
D = {
 "1D": ("Kon hai?", "कौन है?"),
 "1E": ("Mard hai toh saamne aa.", "मर्द है तो सामने आ।"),
 "2D": ("Feedback loop ulta laga hai. Sensor bol raha hai 'bhar gaya', aur tumhara valve sun hi nahi raha.",
        "फ़ीडबैक लूप उल्टा लगा है। सेंसर बोल रहा है 'भर गया', और तुम्हारा वाल्व सुन ही नहीं रहा।"),
 "2E1": ("Valve ka attitude problem hai.", "वाल्व का ऐटिट्यूड प्रॉब्लम है।"),
 "2E2": ("Nahi. Valve ke engineer ka problem hai.", "नहीं। वाल्व के इंजीनियर का प्रॉब्लम है।"),
 "2F": ("Aur fail-safe kahan hai? Agar pressure badhe, ya signal gadbad ho, toh system ko khud band hona chahiye. Warna... ye.",
        "और फ़ेल-सेफ़ कहाँ है? अगर प्रेशर बढ़े, या सिग्नल गड़बड़ हो, तो सिस्टम को ख़ुद बंद होना चाहिए। वरना... ये।"),
 "2G": ("Tum toh machine ki doctor ho.", "तुम तो मशीन की डॉक्टर हो।"),
 "3A1": ("Ye chai hai ya garam paani mein sharminda patti?", "ये चाय है या गरम पानी में शर्मिंदा पत्ती?"),
 "3A2": ("Pheeki hai kyunki tum cheeni daalna bhool gaye.", "फीकी है क्योंकि तुम चीनी डालना भूल गए।"),
 "4A": ("Ab next participant... Chemical Engineering department se... Samreen Khan!",
        "अब नेक्स्ट पार्टिसिपेंट... केमिकल इंजीनियरिंग डिपार्टमेंट से... समरीन ख़ान!"),
 "4B": ("Chalo, machine ki doctor!", "चलो, मशीन की डॉक्टर!"),
 "4F1": ("Darr nahi lagta upar?", "डर नहीं लगता ऊपर?"),
 "4F2": ("Rassi pe darr nahi lagta.", "रस्सी पे डर नहीं लगता।"),
 "4G": ("Zameen pe logon se lagta hai.", "ज़मीन पे लोगों से लगता है।"),
 "5B1": ("Subhan! Aaj phir chhodne aaya? Andar aa, beta. Chai pee ke jaana.",
         "सुभान! आज फिर छोड़ने आया? अंदर आ, बेटा। चाय पी के जाना।"),
 "5C2": ("Ammi, ye chai mein cheeni daalna bhool jaata hai.", "अम्मी, ये चाय में चीनी डालना भूल जाता है।"),
 "5C3": ("Ek baar! Ek baar bhoola tha. Chaar saal pehle.", "एक बार! एक बार भूला था। चार साल पहले।"),
 "5E": ("Ammi, cylinder khatam hai.", "अम्मी, सिलेंडर ख़त्म है।"),
 "5F": ("Pata tha. Subah se aapka dabba khaali baj raha tha, Aunty.", "पता था। सुबह से आपका डब्बा ख़ाली बज रहा था, आंटी।"),
 "5G2": ("Aunty, aur ek baat. Hospital ka pichhla bill maine clear kar diya hai. Aap tension mat lo.",
         "आंटी, और एक बात। हॉस्पिटल का पिछला बिल मैंने क्लियर कर दिया है। आप टेंशन मत लो।"),
 "5H1": ("Humne kaha tha aapse?", "हमने कहा था आपसे?"),
 "5H2": ("Padosi hoon. Kehne ki zaroorat padti hai kya?", "पड़ोसी हूँ। कहने की ज़रूरत पड़ती है क्या?"),
 "5I1": ("Aap... Subhan? Software wale?", "आप... सुभान? सॉफ़्टवेयर वाले?"),
 "5I2": ("Haan. Aap?", "हाँ। आप?"),
 "5I3": ("Main yahin rehta hoon. Hamesha se.", "मैं यहीं रहता हूँ। हमेशा से।"),
 "5J1": ("Accha aadmi hai.", "अच्छा आदमी है।"),
 "5J2": ("Haan. Sab yahi kehte hain.", "हाँ। सब यही कहते हैं।"),
 "6A1": ("Okhla wale godown ka contract mil gaya, bhai. Raat ke liye chaar guard. Do ke paas licence wali bandook.",
         "ओखला वाले गोदाम का कॉन्ट्रैक्ट मिल गया, भाई। रात के लिए चार गार्ड। दो के पास लाइसेंस वाली बंदूक़।"),
 "6A2": ("Chhe rakh. Paisa woh de rahe hain.", "छह रख। पैसा वो दे रहे हैं।"),
 "7A": ("Do saal. Bas do saal. Tumhara M.Tech, meri promotion. Phir main Ammi se baat karunga. Proper. Mithai ke dabbe ke saath.",
        "दो साल। बस दो साल। तुम्हारा एम.टेक, मेरी प्रमोशन। फिर मैं अम्मी से बात करूँगा। प्रॉपर। मिठाई के डब्बे के साथ।"),
 "7C": ("Abhi ke liye. Asli waali baad mein.", "अभी के लिए। असली वाली बाद में।"),
 "7D1": ("Ye toh ungli mein ghoom jaayegi.", "ये तो उँगली में घूम जाएगी।"),
 "7D2": ("Toh... gale mein pehen lo.", "तो... गले में पहन लो।"),
 "7E1": ("Waada?", "वादा?"),
 "7E2": ("Waada.", "वादा।"),
 "8B": ("Reports?", "रिपोर्ट्स?"),
 "8C1": ("Doctor keh raha hai transplant ki baat karni padegi. Saal bhar mein. Paisa lagega. Bahut.",
         "डॉक्टर कह रहा है ट्रांसप्लांट की बात करनी पड़ेगी। साल भर में। पैसा लगेगा। बहुत।"),
 "8C2": ("Hum dekh lenge.", "हम देख लेंगे।"),
 "8D1": ("'Hum'? Tum aur woh software wala? Uski tankhwah mein Aunty ki ek mahine ki dawai nahi aati.",
         "'हम'? तुम और वो सॉफ़्टवेयर वाला? उसकी तनख़्वाह में आंटी की एक महीने की दवाई नहीं आती।"),
 "8E": ("Main tumse shaadi karna chahta hoon, Samreen.", "मैं तुमसे शादी करना चाहता हूँ, समरीन।"),
 "8F1": ("Rehan bhai...", "रेहान भाई..."),
 "8F2": ("Bhai?", "भाई?"),
 "8F3": ("Main Subhan se pyaar karti hoon. Aur hum shaadi karne wale hain. Aap ye baat dobara mat kehna.",
         "मैं सुभान से प्यार करती हूँ। और हम शादी करने वाले हैं। आप ये बात दोबारा मत कहना।"),
 "8G1": ("Teen saal se tumhari Ammi ki dialysis main bhar raha hoon. Gas ka cylinder, bijli ka bill, ration. Aur main 'bhai'?",
         "तीन साल से तुम्हारी अम्मी का डायलिसिस मैं भर रहा हूँ। गैस का सिलेंडर, बिजली का बिल, राशन। और मैं 'भाई'?"),
 "8G2": ("Humne kabhi nahi maanga tha.", "हमने कभी नहीं माँगा था।"),
 "8H": ("Maangne ki zaroorat hi nahi padi na. Kyunki main tha.", "माँगने की ज़रूरत ही नहीं पड़ी ना। क्योंकि मैं था।"),
 "8I1": ("Rehan! Pagal ho gaye ho? Neeche aao!", "रेहान! पागल हो गए हो? नीचे आओ!"),
 "8I2": ("Haan bolo. Ya neeche dekho. Tumhari marzi.", "हाँ बोलो। या नीचे देखो। तुम्हारी मर्ज़ी।"),
 "8J1": ("Please. Please, neeche aao, hum baat karte hain...", "प्लीज़। प्लीज़, नीचे आओ, हम बात करते हैं..."),
 "8J2": ("Main bina tumhare nahi jee sakta, Samreen.", "मैं बिना तुम्हारे नहीं जी सकता, समरीन।"),
 "8K1": ("Theek hai! Theek hai... Haan.", "ठीक है! ठीक है... हाँ।"),
 "8K2": ("Kya?", "क्या?"),
 "8K3": ("Haan. Ab neeche aao.", "हाँ। अब नीचे आओ।"),
 "8L": ("Aunty ko kal batayenge. Saath mein.", "आंटी को कल बताएँगे। साथ में।"),
 "9A": ("Mubarak ho, Samreen! Rehan ne bataya. Rishta pakka!", "मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का!"),
 "9B2": ("Aur dekho, apne ghar ka ladka. Bahar waale ka kya bharosa.", "और देखो, अपने घर का लड़का। बाहर वाले का क्या भरोसा।"),
 "9C": ("Rehan subah aaya tha. Bol raha tha tumne haan kar di. Beta... Subhan?",
        "रेहान सुबह आया था। बोल रहा था तुमने हाँ कर दी। बेटा... सुभान?"),
 "9D": ("Rehan accha ladka hai. Sab sambhaal lega.", "रेहान अच्छा लड़का है। सब संभाल लेगा।"),
 "10A1": ("Kya hua? Ammi theek hain?", "क्या हुआ? अम्मी ठीक हैं?"),
 "10B1": ("Main tumse shaadi nahi kar sakti.", "मैं तुमसे शादी नहीं कर सकती।"),
 "10B2": ("Kya matlab?", "क्या मतलब?"),
 "10C1": ("Matlab... ab nahi. Kabhi nahi.", "मतलब... अब नहीं। कभी नहीं।"),
 "10C2": ("Paise ki baat hai? Transplant? Main loan le lunga, Samreen, mere office mein...",
          "पैसे की बात है? ट्रांसप्लांट? मैं लोन ले लूँगा, समरीन, मेरे ऑफ़िस में..."),
 "10D1": ("Paise ki baat nahi hai.", "पैसे की बात नहीं है।"),
 "10D3": ("Main tumse pyaar nahi karti, Subhan.", "मैं तुमसे प्यार नहीं करती, सुभान।"),
 "10E": ("Ek baar. Ek baar meri aankhon mein dekh ke bolo.", "एक बार। एक बार मेरी आँखों में देख के बोलो।"),
 "10F1": ("Rehan. Rehan ne kuch kaha hai na? Kuch kiya hai?", "रेहान। रेहान ने कुछ कहा है ना? कुछ किया है?"),
 "10F2": ("Nahi.", "नहीं।"),
 "10G": ("Koi 'hum' nahi hai.", "कोई 'हम' नहीं है।"),
 "10H1": ("Samreen. Please.", "समरीन। प्लीज़।"),
 "10H2": ("Mujhe dhoondhna mat.", "मुझे ढूँढना मत।"),
 "11A": ("Beta, Samreen raazi hai, Allah ka shukr...", "बेटा, समरीन राज़ी है, अल्लाह का शुक्र..."),
}


def main():
    path = EP / "FLOW_SHOTLIST_V003.json"
    shots = json.loads(path.read_text(encoding="utf-8"))
    missing = []
    for x in shots:
        if x.get("speaker"):
            if x["shot"] in D:
                x["dialogue_roman"], x["dialogue_devanagari"] = D[x["shot"]]
            else:
                missing.append(x["shot"])
    path.write_text(json.dumps(shots, ensure_ascii=False, indent=1), encoding="utf-8")
    print("updated;", "missing:", missing)


if __name__ == "__main__":
    main()

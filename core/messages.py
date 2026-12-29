"""All plain-language risk text in English and Hindi. No Streamlit code here (the PDF uses it too)."""

MESSAGES = {
    "en": {
        "level": {"Green": "Low", "Yellow": "Medium", "Red": "High"},
        "sev": {"green": "Clear", "yellow": "Review", "red": "Risk"},
        "param": {
            "owner": "Owner name", "litigation": "Court cases", "mutation": "Mutation status",
            "mortgage": "Mortgage or loan", "area": "Land area", "heirs": "Legal heir consent",
            "record": "Land record",
        },
        "explain": {
            "owner": "Is the seller the person the record names as owner? A seller who is not the recorded owner may have no right to sell.",
            "litigation": "A court case can freeze or cancel a sale, and you could be left with neither the land nor your money.",
            "mutation": "Mutation (dakhil-kharij) updates the government record when land changes hands. While it is pending, the record may not show the true owner.",
            "mortgage": "If the land is pledged to a bank or lender, the lender keeps a claim on it until the loan is cleared.",
            "area": "The size the seller claims should match the record. A big gap can mean a wrong measurement or that part of the land belongs to someone else.",
            "heirs": "When land is inherited, every legal heir has a share. A sale without all heirs' consent can be challenged years later.",
            "record": "Without a matching record there is nothing to check the seller's claims against.",
        },
        "finding": {
            "not_found": "Khasra number not found in the land records.",
            "owner_match": "Seller matches the recorded owner ({owner}).",
            "owner_similar": "Seller name is similar but not identical to the recorded owner ({owner}).",
            "owner_mismatch": "Seller does NOT match the recorded owner ({owner}).",
            "lit_yes": "A court case or dispute is recorded on this land.",
            "lit_no": "No litigation recorded.",
            "mut_pending": "Mutation (name transfer) is still pending.",
            "mut_done": "Mutation is completed.",
            "mort_yes": "Land is mortgaged or has a loan against it.",
            "mort_no": "No mortgage recorded.",
            "area_bad": "Claimed area differs by {diff} from the record ({area} sqft).",
            "area_ok": "Claimed area matches the record.",
            "area_unknown": "The record has no usable area, so the claimed area cannot be compared.",
            "heirs_ok": "All {n} heirs have consented.",
            "heirs_unsure": "Land has {n} legal heirs; consent is unconfirmed.",
            "heirs_missing": "Land has {n} legal heirs and consent is missing.",
            "heirs_single": "Single owner, no heir consent issue.",
        },
        "steps": {
            "Green": [
                "Get an official copy of the khasra/khatauni from the tehsil office to confirm.",
                "Have a lawyer draft and review the sale deed.",
                "Complete registration and mutation after purchase.",
            ],
            "Yellow": [
                "Do not pay any advance yet.",
                "Resolve the flagged issues (pending mutation, loan NOC, area survey, heir consent).",
                "Ask a property lawyer to review before you proceed.",
            ],
            "Red": [
                "Do NOT buy until the red flags are cleared.",
                "Visit the local revenue office and verify the records in person.",
                "Consult a property lawyer.",
            ],
        },
        "docs_base": "A fresh certified copy of the khasra/khatauni from the tehsil office",
        "docs": {
            "owner": "Seller's ID proof and the papers showing how they became owner (sale deed, will or inheritance papers)",
            "litigation": "Written confirmation of the court case status, and a court order if the case is closed",
            "mutation": "The mutation (dakhil-kharij) order, or the latest khatauni showing the current owner's name",
            "mortgage": "A no-objection certificate (NOC) or loan-closure letter from the bank or lender",
            "area": "A fresh measurement and map from the revenue surveyor (lekhpal / amin)",
            "heirs": "A heirship certificate and a signed, notarised consent from every legal heir",
            "record": "The correct khasra number from the seller's original papers",
        },
    },
    "hi": {
        "level": {"Green": "कम", "Yellow": "मध्यम", "Red": "उच्च"},
        "sev": {"green": "ठीक", "yellow": "जाँचें", "red": "जोखिम"},
        "param": {
            "owner": "मालिक का नाम", "litigation": "अदालती मामले", "mutation": "दाख़िल-ख़ारिज (म्यूटेशन)",
            "mortgage": "बंधक या ऋण", "area": "ज़मीन का क्षेत्रफल", "heirs": "वारिसों की सहमति",
            "record": "भूमि रिकॉर्ड",
        },
        "explain": {
            "owner": "क्या बेचने वाला वही व्यक्ति है जिसे रिकॉर्ड में मालिक दर्ज किया गया है? रिकॉर्ड के मालिक के अलावा कोई और बेचे तो उसे बेचने का अधिकार नहीं हो सकता।",
            "litigation": "अदालती मामले के कारण सौदा रुक सकता है या रद्द हो सकता है, और आपके पास न ज़मीन बचे न पैसा।",
            "mutation": "ज़मीन बिकने पर सरकारी रिकॉर्ड में नाम बदलने की प्रक्रिया को दाख़िल-ख़ारिज (म्यूटेशन) कहते हैं। लंबित होने पर रिकॉर्ड में असली मालिक का नाम नहीं हो सकता।",
            "mortgage": "अगर ज़मीन बैंक या साहूकार के पास गिरवी है, तो ऋण चुकाए जाने तक उस पर उसका हक़ बना रहता है।",
            "area": "विक्रेता द्वारा बताया गया क्षेत्रफल रिकॉर्ड से मिलना चाहिए। बड़ा अंतर ग़लत नाप का संकेत हो सकता है, या यह कि ज़मीन का कुछ हिस्सा किसी और का है।",
            "heirs": "विरासत की ज़मीन में हर कानूनी वारिस का हिस्सा होता है। सभी वारिसों की सहमति के बिना हुए सौदे को सालों बाद भी चुनौती दी जा सकती है।",
            "record": "रिकॉर्ड न मिले तो विक्रेता के दावों को जाँचने का कोई आधार नहीं रहता।",
        },
        "finding": {
            "not_found": "खसरा नंबर भूमि रिकॉर्ड में नहीं मिला।",
            "owner_match": "विक्रेता का नाम रिकॉर्ड में दर्ज मालिक ({owner}) से मेल खाता है।",
            "owner_similar": "विक्रेता का नाम रिकॉर्ड के मालिक ({owner}) से मिलता-जुलता है, पर बिल्कुल वही नहीं है।",
            "owner_mismatch": "विक्रेता का नाम रिकॉर्ड में दर्ज मालिक ({owner}) से मेल नहीं खाता।",
            "lit_yes": "इस ज़मीन पर अदालती मामला या विवाद दर्ज है।",
            "lit_no": "कोई मुक़दमा दर्ज नहीं है।",
            "mut_pending": "दाख़िल-ख़ारिज (नाम परिवर्तन) अभी लंबित है।",
            "mut_done": "दाख़िल-ख़ारिज पूरा हो चुका है।",
            "mort_yes": "ज़मीन बंधक है या उस पर ऋण दर्ज है।",
            "mort_no": "कोई बंधक दर्ज नहीं है।",
            "area_bad": "बताया गया क्षेत्रफल रिकॉर्ड ({area} वर्ग फुट) से {diff} अलग है।",
            "area_ok": "बताया गया क्षेत्रफल रिकॉर्ड से मेल खाता है।",
            "area_unknown": "रिकॉर्ड में क्षेत्रफल उपलब्ध नहीं है, इसलिए तुलना नहीं हो सकती।",
            "heirs_ok": "सभी {n} वारिसों ने सहमति दी है।",
            "heirs_unsure": "ज़मीन के {n} कानूनी वारिस हैं; सहमति की पुष्टि नहीं हुई है।",
            "heirs_missing": "ज़मीन के {n} कानूनी वारिस हैं और सहमति नहीं मिली है।",
            "heirs_single": "एकल मालिक है, वारिसों की सहमति का कोई मुद्दा नहीं है।",
        },
        "steps": {
            "Green": [
                "पुष्टि के लिए तहसील कार्यालय से खसरा/खतौनी की सरकारी नक़ल लें।",
                "वकील से बैनामा (सेल डीड) बनवाएँ और जँचवाएँ।",
                "ख़रीद के बाद रजिस्ट्री और दाख़िल-ख़ारिज पूरा करवाएँ।",
            ],
            "Yellow": [
                "अभी कोई अग्रिम राशि (बयाना) न दें।",
                "बताई गई समस्याएँ सुलझाएँ (लंबित म्यूटेशन, ऋण की NOC, नाप, वारिसों की सहमति)।",
                "आगे बढ़ने से पहले किसी संपत्ति वकील से जँचवाएँ।",
            ],
            "Red": [
                "लाल चेतावनियाँ दूर होने तक ज़मीन न ख़रीदें।",
                "स्थानीय राजस्व कार्यालय जाकर रिकॉर्ड की ख़ुद जाँच करें।",
                "किसी संपत्ति वकील से सलाह लें।",
            ],
        },
        "docs_base": "तहसील कार्यालय से खसरा/खतौनी की ताज़ा प्रमाणित नक़ल",
        "docs": {
            "owner": "विक्रेता का पहचान पत्र और मालिकाना हक़ के कागज़ (बैनामा, वसीयत या विरासत के दस्तावेज़)",
            "litigation": "अदालती मामले की स्थिति का लिखित प्रमाण, और मामला बंद हो तो अदालत का आदेश",
            "mutation": "दाख़िल-ख़ारिज का आदेश, या वर्तमान मालिक का नाम दिखाने वाली ताज़ा खतौनी",
            "mortgage": "बैंक या साहूकार से अनापत्ति प्रमाण पत्र (NOC) या ऋण-समाप्ति पत्र",
            "area": "राजस्व सर्वेयर (लेखपाल/अमीन) द्वारा नई नाप और नक्शा",
            "heirs": "वारिस प्रमाण पत्र और हर कानूनी वारिस की हस्ताक्षरित, नोटरी से प्रमाणित सहमति",
            "record": "विक्रेता के मूल कागज़ों से सही खसरा नंबर",
        },
    },
}


def finding_text(lang, check):
    template = MESSAGES.get(lang, MESSAGES["en"])["finding"][check["code"]]
    return template.format(**check["params"])

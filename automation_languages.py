"""Essential phrases and locale metadata.

These are small, reviewable phrase packs, not a claim of complete
translation. Every pack is marked for native-speaker review before it is
used in a safety-critical interface. Sign-language support is described
as a local service requirement; this module does not invent signs.
"""

from __future__ import annotations


_PHRASES = {
    "pt": {
        "name": "Portuguese", "direction": "ltr",
        "hello": "Olá", "thank_you": "Obrigado",
        "please_wait": "Aguarde um momento, por favor",
        "need_help": "Preciso de ajuda", "stop": "Pare",
        "yes": "Sim", "no": "Não",
        "responsible_called": "Chamei a pessoa responsável",
        "safe_stop": "Parei com segurança",
        "accessibility_help": "Posso ajudar com acessibilidade?",
    },
    "en": {
        "name": "English", "direction": "ltr",
        "hello": "Hello", "thank_you": "Thank you",
        "please_wait": "Please wait a moment",
        "need_help": "I need help", "stop": "Stop",
        "yes": "Yes", "no": "No",
        "responsible_called": "I called the responsible person",
        "safe_stop": "I stopped safely",
        "accessibility_help": "Can I help with accessibility?",
    },
    "es": {
        "name": "Spanish", "direction": "ltr",
        "hello": "Hola", "thank_you": "Gracias",
        "please_wait": "Espere un momento, por favor",
        "need_help": "Necesito ayuda", "stop": "Alto",
        "yes": "Sí", "no": "No",
        "responsible_called": "Llamé a la persona responsable",
        "safe_stop": "Me detuve de forma segura",
        "accessibility_help": "¿Puedo ayudar con accesibilidad?",
    },
    "fr": {
        "name": "French", "direction": "ltr",
        "hello": "Bonjour", "thank_you": "Merci",
        "please_wait": "Veuillez patienter un instant",
        "need_help": "J’ai besoin d’aide", "stop": "Arrêtez",
        "yes": "Oui", "no": "Non",
        "responsible_called": "J’ai appelé la personne responsable",
        "safe_stop": "Je me suis arrêté en sécurité",
        "accessibility_help": "Puis-je aider pour l’accessibilité ?",
    },
    "de": {
        "name": "German", "direction": "ltr",
        "hello": "Hallo", "thank_you": "Danke",
        "please_wait": "Bitte warten Sie einen Moment",
        "need_help": "Ich brauche Hilfe", "stop": "Stopp",
        "yes": "Ja", "no": "Nein",
        "responsible_called": "Ich habe die verantwortliche Person gerufen",
        "safe_stop": "Ich habe sicher angehalten",
        "accessibility_help": "Kann ich bei Barrierefreiheit helfen?",
    },
    "it": {
        "name": "Italian", "direction": "ltr",
        "hello": "Ciao", "thank_you": "Grazie",
        "please_wait": "Attenda un momento, per favore",
        "need_help": "Ho bisogno di aiuto", "stop": "Fermati",
        "yes": "Sì", "no": "No",
        "responsible_called": "Ho chiamato la persona responsabile",
        "safe_stop": "Mi sono fermato in sicurezza",
        "accessibility_help": "Posso aiutare con l’accessibilità?",
    },
    "ar": {
        "name": "Arabic", "direction": "rtl",
        "hello": "مرحبًا", "thank_you": "شكرًا",
        "please_wait": "يرجى الانتظار لحظة",
        "need_help": "أحتاج إلى مساعدة", "stop": "توقف",
        "yes": "نعم", "no": "لا",
        "responsible_called": "اتصلت بالشخص المسؤول",
        "safe_stop": "توقفت بأمان",
        "accessibility_help": "هل يمكنني المساعدة في إمكانية الوصول؟",
    },
    "zh": {
        "name": "Mandarin Chinese", "direction": "ltr",
        "hello": "你好", "thank_you": "谢谢",
        "please_wait": "请稍等一下",
        "need_help": "我需要帮助", "stop": "停止",
        "yes": "是", "no": "否",
        "responsible_called": "我已联系负责人",
        "safe_stop": "我已安全停止",
        "accessibility_help": "我可以提供无障碍帮助吗？",
    },
    "hi": {
        "name": "Hindi", "direction": "ltr",
        "hello": "नमस्ते", "thank_you": "धन्यवाद",
        "please_wait": "कृपया एक क्षण प्रतीक्षा करें",
        "need_help": "मुझे मदद चाहिए", "stop": "रुकिए",
        "yes": "हाँ", "no": "नहीं",
        "responsible_called": "मैंने जिम्मेदार व्यक्ति को बुलाया है",
        "safe_stop": "मैं सुरक्षित रूप से रुक गया हूँ",
        "accessibility_help": "क्या मैं सुगम्यता में मदद कर सकता हूँ?",
    },
    "ja": {
        "name": "Japanese", "direction": "ltr",
        "hello": "こんにちは", "thank_you": "ありがとうございます",
        "please_wait": "少しお待ちください",
        "need_help": "助けが必要です", "stop": "止まってください",
        "yes": "はい", "no": "いいえ",
        "responsible_called": "責任者に連絡しました",
        "safe_stop": "安全に停止しました",
        "accessibility_help": "アクセシビリティのお手伝いをしましょうか？",
    },
    "ru": {"name": "Russian", "direction": "ltr", "hello": "Здравствуйте", "thank_you": "Спасибо", "please_wait": "Подождите, пожалуйста", "need_help": "Мне нужна помощь", "stop": "Стоп", "yes": "Да", "no": "Нет", "responsible_called": "Я вызвал ответственного человека", "safe_stop": "Я безопасно остановился", "accessibility_help": "Могу ли я помочь с доступностью?"},
    "ko": {"name": "Korean", "direction": "ltr", "hello": "안녕하세요", "thank_you": "감사합니다", "please_wait": "잠시 기다려 주세요", "need_help": "도움이 필요합니다", "stop": "멈춰 주세요", "yes": "예", "no": "아니요", "responsible_called": "담당자를 불렀습니다", "safe_stop": "안전하게 멈췄습니다", "accessibility_help": "접근성을 도와드릴까요?"},
    "tr": {"name": "Turkish", "direction": "ltr", "hello": "Merhaba", "thank_you": "Teşekkür ederim", "please_wait": "Lütfen bir dakika bekleyin", "need_help": "Yardıma ihtiyacım var", "stop": "Dur", "yes": "Evet", "no": "Hayır", "responsible_called": "Sorumlu kişiyi çağırdım", "safe_stop": "Güvenli şekilde durdum", "accessibility_help": "Erişilebilirlik konusunda yardımcı olabilir miyim?"},
    "nl": {"name": "Dutch", "direction": "ltr", "hello": "Hallo", "thank_you": "Dank u wel", "please_wait": "Wacht even, alstublieft", "need_help": "Ik heb hulp nodig", "stop": "Stop", "yes": "Ja", "no": "Nee", "responsible_called": "Ik heb de verantwoordelijke persoon gebeld", "safe_stop": "Ik ben veilig gestopt", "accessibility_help": "Kan ik helpen met toegankelijkheid?"},
    "pl": {"name": "Polish", "direction": "ltr", "hello": "Dzień dobry", "thank_you": "Dziękuję", "please_wait": "Proszę chwilę poczekać", "need_help": "Potrzebuję pomocy", "stop": "Stop", "yes": "Tak", "no": "Nie", "responsible_called": "Wezwałem osobę odpowiedzialną", "safe_stop": "Zatrzymałem się bezpiecznie", "accessibility_help": "Czy mogę pomóc w dostępności?"},
    "uk": {"name": "Ukrainian", "direction": "ltr", "hello": "Добрий день", "thank_you": "Дякую", "please_wait": "Зачекайте, будь ласка", "need_help": "Мені потрібна допомога", "stop": "Стоп", "yes": "Так", "no": "Ні", "responsible_called": "Я викликав відповідальну особу", "safe_stop": "Я безпечно зупинився", "accessibility_help": "Чи можу я допомогти з доступністю?"},
    "vi": {"name": "Vietnamese", "direction": "ltr", "hello": "Xin chào", "thank_you": "Cảm ơn", "please_wait": "Vui lòng đợi một chút", "need_help": "Tôi cần giúp đỡ", "stop": "Dừng lại", "yes": "Có", "no": "Không", "responsible_called": "Tôi đã gọi người phụ trách", "safe_stop": "Tôi đã dừng an toàn", "accessibility_help": "Tôi có thể hỗ trợ khả năng tiếp cận không?"},
    "th": {"name": "Thai", "direction": "ltr", "hello": "สวัสดี", "thank_you": "ขอบคุณ", "please_wait": "กรุณารอสักครู่", "need_help": "ฉันต้องการความช่วยเหลือ", "stop": "หยุด", "yes": "ใช่", "no": "ไม่", "responsible_called": "ฉันเรียกผู้รับผิดชอบแล้ว", "safe_stop": "ฉันหยุดอย่างปลอดภัยแล้ว", "accessibility_help": "ฉันช่วยเรื่องการเข้าถึงได้ไหม"},
    "id": {"name": "Indonesian", "direction": "ltr", "hello": "Halo", "thank_you": "Terima kasih", "please_wait": "Tunggu sebentar, ya", "need_help": "Saya butuh bantuan", "stop": "Berhenti", "yes": "Ya", "no": "Tidak", "responsible_called": "Saya sudah memanggil penanggung jawab", "safe_stop": "Saya berhenti dengan aman", "accessibility_help": "Bisakah saya membantu aksesibilitas?"},
    "bn": {"name": "Bengali", "direction": "ltr", "hello": "হ্যালো", "thank_you": "ধন্যবাদ", "please_wait": "অনুগ্রহ করে একটু অপেক্ষা করুন", "need_help": "আমার সাহায্য দরকার", "stop": "থামুন", "yes": "হ্যাঁ", "no": "না", "responsible_called": "আমি দায়িত্বপ্রাপ্ত ব্যক্তিকে ডেকেছি", "safe_stop": "আমি নিরাপদে থেমেছি", "accessibility_help": "আমি কি অ্যাক্সেসিবিলিটিতে সাহায্য করতে পারি?"},
    "ur": {"name": "Urdu", "direction": "rtl", "hello": "السلام علیکم", "thank_you": "شکریہ", "please_wait": "براہ کرم ایک لمحہ انتظار کریں", "need_help": "مجھے مدد چاہیے", "stop": "رک جائیں", "yes": "جی ہاں", "no": "نہیں", "responsible_called": "میں نے ذمہ دار شخص کو بلا لیا ہے", "safe_stop": "میں محفوظ طریقے سے رک گیا ہوں", "accessibility_help": "کیا میں رسائی میں مدد کر سکتا ہوں؟"},
    "fa": {"name": "Persian", "direction": "rtl", "hello": "سلام", "thank_you": "متشکرم", "please_wait": "لطفاً یک لحظه صبر کنید", "need_help": "به کمک نیاز دارم", "stop": "توقف", "yes": "بله", "no": "نه", "responsible_called": "شخص مسئول را صدا زدم", "safe_stop": "با ایمنی متوقف شدم", "accessibility_help": "می‌توانم در دسترس‌پذیری کمک کنم؟"},
    "sw": {"name": "Swahili", "direction": "ltr", "hello": "Jambo", "thank_you": "Asante", "please_wait": "Tafadhali subiri kidogo", "need_help": "Nahitaji msaada", "stop": "Simama", "yes": "Ndiyo", "no": "Hapana", "responsible_called": "Nimemwita mtu anayehusika", "safe_stop": "Nimesimama kwa usalama", "accessibility_help": "Naweza kusaidia upatikanaji?"},
    "ha": {"name": "Hausa", "direction": "ltr", "hello": "Sannu", "thank_you": "Na gode", "please_wait": "Don Allah jira na ɗan lokaci", "need_help": "Ina bukatar taimako", "stop": "Tsaya", "yes": "I", "no": "A'a", "responsible_called": "Na kira mai alhaki", "safe_stop": "Na tsaya lafiya", "accessibility_help": "Zan iya taimakawa wajen samun dama?"},
    "yo": {"name": "Yoruba", "direction": "ltr", "hello": "Bawo ni", "thank_you": "E se", "please_wait": "Jowo duro die", "need_help": "Mo nilo iranlowo", "stop": "Duro", "yes": "Beeni", "no": "Rara", "responsible_called": "Mo ti pe eni ti o ni ojuse", "safe_stop": "Mo duro lailewu", "accessibility_help": "Se mo le ran lowo nipa iwọle?"},
    "ig": {"name": "Igbo", "direction": "ltr", "hello": "Ndewo", "thank_you": "Daalụ", "please_wait": "Biko chere obere oge", "need_help": "Achọrọ m enyemaka", "stop": "Kwụsị", "yes": "Ee", "no": "Mba", "responsible_called": "Akpọrọ m onye ọrụ", "safe_stop": "Akụsịrị m n'enweghị nsogbu", "accessibility_help": "Enwere m ike inyere aka na nnweta?"},
    "ro": {"name": "Romanian", "direction": "ltr", "hello": "Salut", "thank_you": "Mulțumesc", "please_wait": "Așteptați un moment, vă rog", "need_help": "Am nevoie de ajutor", "stop": "Opriți-vă", "yes": "Da", "no": "Nu", "responsible_called": "Am chemat persoana responsabilă", "safe_stop": "M-am oprit în siguranță", "accessibility_help": "Pot ajuta cu accesibilitatea?"},
    "el": {"name": "Greek", "direction": "ltr", "hello": "Γεια σας", "thank_you": "Ευχαριστώ", "please_wait": "Περιμένετε μια στιγμή, παρακαλώ", "need_help": "Χρειάζομαι βοήθεια", "stop": "Σταματήστε", "yes": "Ναι", "no": "Όχι", "responsible_called": "Κάλεσα το υπεύθυνο άτομο", "safe_stop": "Σταμάτησα με ασφάλεια", "accessibility_help": "Μπορώ να βοηθήσω με την προσβασιμότητα;"},
    "cs": {"name": "Czech", "direction": "ltr", "hello": "Dobrý den", "thank_you": "Děkuji", "please_wait": "Počkejte prosím chvíli", "need_help": "Potřebuji pomoc", "stop": "Stůjte", "yes": "Ano", "no": "Ne", "responsible_called": "Zavolal jsem odpovědnou osobu", "safe_stop": "Bezpečně jsem zastavil", "accessibility_help": "Mohu pomoci s přístupností?"},
    "sv": {"name": "Swedish", "direction": "ltr", "hello": "Hej", "thank_you": "Tack", "please_wait": "Vänta en stund, tack", "need_help": "Jag behöver hjälp", "stop": "Stopp", "yes": "Ja", "no": "Nej", "responsible_called": "Jag har kallat den ansvariga personen", "safe_stop": "Jag har stannat säkert", "accessibility_help": "Kan jag hjälpa till med tillgänglighet?"},
    "hu": {"name": "Hungarian", "direction": "ltr", "hello": "Szia", "thank_you": "Köszönöm", "please_wait": "Várjon egy pillanatot, kérem", "need_help": "Segítségre van szükségem", "stop": "Állj", "yes": "Igen", "no": "Nem", "responsible_called": "Hívtam a felelős személyt", "safe_stop": "Biztonságosan megálltam", "accessibility_help": "Segíthetek az akadálymentesítésben?"},
    "da": {"name": "Danish", "direction": "ltr", "hello": "Hej", "thank_you": "Tak", "please_wait": "Vent et øjeblik, tak", "need_help": "Jeg har brug for hjælp", "stop": "Stop", "yes": "Ja", "no": "Nej", "responsible_called": "Jeg har tilkaldt den ansvarlige person", "safe_stop": "Jeg er stoppet sikkert", "accessibility_help": "Kan jeg hjælpe med tilgængelighed?"},
    "fi": {"name": "Finnish", "direction": "ltr", "hello": "Hei", "thank_you": "Kiitos", "please_wait": "Odota hetki, kiitos", "need_help": "Tarvitsen apua", "stop": "Seis", "yes": "Kyllä", "no": "Ei", "responsible_called": "Kutsuin vastuuhenkilön", "safe_stop": "Pysähdyin turvallisesti", "accessibility_help": "Voinko auttaa saavutettavuudessa?"},
    "no": {"name": "Norwegian", "direction": "ltr", "hello": "Hei", "thank_you": "Takk", "please_wait": "Vent et øyeblikk, takk", "need_help": "Jeg trenger hjelp", "stop": "Stopp", "yes": "Ja", "no": "Nei", "responsible_called": "Jeg har tilkalt den ansvarlige personen", "safe_stop": "Jeg har stoppet trygt", "accessibility_help": "Kan jeg hjelpe med tilgjengelighet?"},
    "bg": {"name": "Bulgarian", "direction": "ltr", "hello": "Здравейте", "thank_you": "Благодаря", "please_wait": "Изчакайте момент, моля", "need_help": "Имам нужда от помощ", "stop": "Спрете", "yes": "Да", "no": "Не", "responsible_called": "Извиках отговорното лице", "safe_stop": "Спрях безопасно", "accessibility_help": "Мога ли да помогна с достъпността?"},
    "hr": {"name": "Croatian", "direction": "ltr", "hello": "Bok", "thank_you": "Hvala", "please_wait": "Pričekajte trenutak, molim", "need_help": "Treba mi pomoć", "stop": "Stanite", "yes": "Da", "no": "Ne", "responsible_called": "Pozvao sam odgovornu osobu", "safe_stop": "Sigurno sam se zaustavio", "accessibility_help": "Mogu li pomoći s pristupačnošću?"},
    "sr": {"name": "Serbian", "direction": "ltr", "hello": "Здраво", "thank_you": "Хвала", "please_wait": "Сачекајте тренутак, молим", "need_help": "Треба ми помоћ", "stop": "Станите", "yes": "Да", "no": "Не", "responsible_called": "Позвао сам одговорну особу", "safe_stop": "Безбедно сам се зауставио", "accessibility_help": "Могу ли да помогнем са приступачношћу?"},
    "sk": {"name": "Slovak", "direction": "ltr", "hello": "Dobrý deň", "thank_you": "Ďakujem", "please_wait": "Počkajte chvíľu, prosím", "need_help": "Potrebujem pomoc", "stop": "Stojte", "yes": "Áno", "no": "Nie", "responsible_called": "Zavolal som zodpovednú osobu", "safe_stop": "Bezpečne som zastavil", "accessibility_help": "Môžem pomôcť s prístupnosťou?"},
    "sl": {"name": "Slovenian", "direction": "ltr", "hello": "Pozdravljeni", "thank_you": "Hvala", "please_wait": "Počakajte trenutek, prosim", "need_help": "Potrebujem pomoč", "stop": "Ustavite se", "yes": "Da", "no": "Ne", "responsible_called": "Poklical sem odgovorno osebo", "safe_stop": "Varno sem se ustavil", "accessibility_help": "Lahko pomagam z dostopnostjo?"},
    "lt": {"name": "Lithuanian", "direction": "ltr", "hello": "Sveiki", "thank_you": "Ačiū", "please_wait": "Palaukite akimirką, prašau", "need_help": "Man reikia pagalbos", "stop": "Sustokite", "yes": "Taip", "no": "Ne", "responsible_called": "Pakviečiau atsakingą asmenį", "safe_stop": "Saugiai sustojau", "accessibility_help": "Ar galiu padėti dėl prieinamumo?"},
    "lv": {"name": "Latvian", "direction": "ltr", "hello": "Sveiki", "thank_you": "Paldies", "please_wait": "Uzgaidiet brīdi, lūdzu", "need_help": "Man vajadzīga palīdzība", "stop": "Apstājieties", "yes": "Jā", "no": "Nē", "responsible_called": "Es izsaucu atbildīgo personu", "safe_stop": "Es droši apstājos", "accessibility_help": "Vai varu palīdzēt ar pieejamību?"},
    "et": {"name": "Estonian", "direction": "ltr", "hello": "Tere", "thank_you": "Aitäh", "please_wait": "Oodake hetk, palun", "need_help": "Vajan abi", "stop": "Peatuge", "yes": "Jah", "no": "Ei", "responsible_called": "Kutsusin vastutava isiku", "safe_stop": "Peatusin ohutult", "accessibility_help": "Kas saan ligipääsetavusega aidata?"},
    "mt": {"name": "Maltese", "direction": "ltr", "hello": "Bongu", "thank_you": "Grazzi", "please_wait": "Stenna mument, jekk jogħġbok", "need_help": "Għandi bżonn għajnuna", "stop": "Waqaf", "yes": "Iva", "no": "Le", "responsible_called": "Sejjaħt il-persuna responsabbli", "safe_stop": "Waqaft b'mod sigur", "accessibility_help": "Nista' ngħin bl-aċċessibbiltà?"},
    "he": {"name": "Hebrew", "direction": "rtl", "hello": "שלום", "thank_you": "תודה", "please_wait": "אנא המתן רגע", "need_help": "אני צריך עזרה", "stop": "עצור", "yes": "כן", "no": "לא", "responsible_called": "קראתי לאדם האחראי", "safe_stop": "עצרתי בבטחה", "accessibility_help": "אוכל לעזור בנגישות?"},
    "am": {"name": "Amharic", "direction": "ltr", "hello": "ሰላም", "thank_you": "አመሰግናለሁ", "please_wait": "እባክዎ ትንሽ ይጠብቁ", "need_help": "እርዳታ እፈልጋለሁ", "stop": "ቁም", "yes": "አዎ", "no": "አይ", "responsible_called": "ኃላፊውን ሰው ጠርቻለሁ", "safe_stop": "በሰላም ቆምቻለሁ", "accessibility_help": "በተደራሽነት ልረዳ እችላለሁ?"},
    "ga": {"name": "Irish", "direction": "ltr", "hello": "Dia duit", "thank_you": "Go raibh maith agat", "please_wait": "Fan nóiméad, le do thoil", "need_help": "Teastaíonn cabhair uaim", "stop": "Stop", "yes": "Sea", "no": "Ní hea", "responsible_called": "Ghlaoigh mé ar an duine freagrach", "safe_stop": "Stop mé go sábháilte", "accessibility_help": "An féidir liom cabhrú le hinrochtaineacht?"},
    "cy": {"name": "Welsh", "direction": "ltr", "hello": "Helo", "thank_you": "Diolch", "please_wait": "Arhoswch eiliad, os gwelwch yn dda", "need_help": "Mae angen help arnaf", "stop": "Stopiwch", "yes": "Ie", "no": "Na", "responsible_called": "Galwais y person cyfrifol", "safe_stop": "Stopiais yn ddiogel", "accessibility_help": "A allaf helpu gyda hygyrchedd?"},
    "eu": {"name": "Basque", "direction": "ltr", "hello": "Kaixo", "thank_you": "Eskerrik asko", "please_wait": "Itxaron une bat, mesedez", "need_help": "Laguntza behar dut", "stop": "Gelditu", "yes": "Bai", "no": "Ez", "responsible_called": "Arduradunari deitu diot", "safe_stop": "Segurtasunez gelditu naiz", "accessibility_help": "Irisgarritasunean lagundu dezaket?"},
    "ca": {"name": "Catalan", "direction": "ltr", "hello": "Hola", "thank_you": "Gràcies", "please_wait": "Espereu un moment, si us plau", "need_help": "Necessito ajuda", "stop": "Atureu-vos", "yes": "Sí", "no": "No", "responsible_called": "He trucat a la persona responsable", "safe_stop": "M'he aturat amb seguretat", "accessibility_help": "Puc ajudar amb l'accessibilitat?"},
    "gl": {"name": "Galician", "direction": "ltr", "hello": "Ola", "thank_you": "Grazas", "please_wait": "Espere un momento, por favor", "need_help": "Necesito axuda", "stop": "Pare", "yes": "Si", "no": "Non", "responsible_called": "Chamei á persoa responsable", "safe_stop": "Parei con seguridade", "accessibility_help": "Podo axudar coa accesibilidade?"},
    "is": {"name": "Icelandic", "direction": "ltr", "hello": "Halló", "thank_you": "Takk fyrir", "please_wait": "Bíddu augnablik, takk", "need_help": "Ég þarf hjálp", "stop": "Stopp", "yes": "Já", "no": "Nei", "responsible_called": "Ég kallaði á ábyrga aðila", "safe_stop": "Ég stöðvaði örugglega", "accessibility_help": "Get ég hjálpað með aðgengi?"},
    "sq": {"name": "Albanian", "direction": "ltr", "hello": "Përshëndetje", "thank_you": "Faleminderit", "please_wait": "Prisni një moment, ju lutem", "need_help": "Kam nevojë për ndihmë", "stop": "Ndalo", "yes": "Po", "no": "Jo", "responsible_called": "Thirra personin përgjegjës", "safe_stop": "U ndala në siguri", "accessibility_help": "A mund të ndihmoj me aksesueshmërinë?"},
    "mk": {"name": "Macedonian", "direction": "ltr", "hello": "Здраво", "thank_you": "Благодарам", "please_wait": "Почекајте момент, ве молам", "need_help": "Ми треба помош", "stop": "Застанете", "yes": "Да", "no": "Не", "responsible_called": "Го повикав одговорното лице", "safe_stop": "Безбедно застанав", "accessibility_help": "Можам ли да помогнам со пристапноста?"},
}

_ALIASES = {
    "portuguese": "pt", "português": "pt", "english": "en",
    "spanish": "es", "español": "es", "french": "fr", "français": "fr",
    "german": "de", "deutsch": "de", "italian": "it", "italiano": "it",
    "arabic": "ar", "mandarin": "zh", "chinese": "zh", "hindi": "hi",
    "japanese": "ja", "russian": "ru", "korean": "ko", "turkish": "tr", "dutch": "nl", "polish": "pl", "ukrainian": "uk", "vietnamese": "vi", "thai": "th", "indonesian": "id", "bengali": "bn", "urdu": "ur", "persian": "fa", "swahili": "sw", "hausa": "ha", "yoruba": "yo", "igbo": "ig", "romanian": "ro", "greek": "el", "czech": "cs", "swedish": "sv", "hungarian": "hu", "danish": "da", "finnish": "fi", "norwegian": "no", "bulgarian": "bg", "croatian": "hr", "serbian": "sr", "slovak": "sk", "slovenian": "sl", "lithuanian": "lt", "latvian": "lv", "estonian": "et", "maltese": "mt", "hebrew": "he", "amharic": "am", "irish": "ga", "welsh": "cy", "basque": "eu", "catalan": "ca", "galician": "gl", "icelandic": "is", "albanian": "sq", "macedonian": "mk",
}


def essential_phrase_pack(language: str) -> dict:
    """Return essential phrases for one supported language code/name."""
    key = str(language or "").strip().lower()
    code = _ALIASES.get(key, key)
    if code not in _PHRASES:
        return {
            "ok": False,
            "escalate": True,
            "language": language,
            "supported": sorted(_PHRASES),
            "reason": "phrase pack not available yet; use a qualified translator and local sign-language service",
        }
    pack = dict(_PHRASES[code])
    return {
        "ok": True,
        "escalate": False,
        "code": code,
        "language": pack.pop("name"),
        "direction": pack.pop("direction"),
        "phrases": pack,
        "review_status": "native_speaker_review_required_before_safety_critical_use",
        "sign_language": "use the local sign language and qualified interpreters; never invent signs",
        "fallback": "show text, voice and pictograms together; confirm understanding",
    }


def locale_format_plan(language: str, country: str = "") -> dict:
    """Describe locale checks without pretending one format fits a country."""
    pack = essential_phrase_pack(language)
    return {
        "ok": pack["ok"],
        "escalate": not pack["ok"],
        "language": language,
        "country": country,
        "direction": pack.get("direction", "unknown"),
        "checks": [
            "confirm date order, time zone and calendar with local users",
            "confirm decimal separator, currency and number grouping",
            "confirm address, phone and measurement conventions",
            "test right-to-left layout when the language requires it",
            "test local sign language, captions, voice and plain language",
            "have native speakers review safety and consent phrases",
        ],
        "rule": "country and language are confirmed locally; never infer law or custom from language alone",
    }

class TranslateService:
    def __init__(self, languages):
        self.languages = languages

    def translate_text(self, text, from_language, to_language):
        if from_language not in self.languages or to_language not in self.languages:
            raise ValueError("Invalid language")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == to_language:
            return text

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "ru":
            return text.replace("hello", "привет")
        elif from_language == "ru" and to_language == "en":
            return text.replace("привет", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "uz":
            return text.replace("hello", "salom")
        elif from_language == "uz" and to_language == "en":
            return text.replace("salom", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "fr":
            return text.replace("hello", "bonjour")
        elif from_language == "fr" and to_language == "en":
            return text.replace("bonjour", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "es":
            return text.replace("hello", "hola")
        elif from_language == "es" and to_language == "en":
            return text.replace("hola", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "de":
            return text.replace("hello", "hallo")
        elif from_language == "de" and to_language == "en":
            return text.replace("hallo", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "it":
            return text.replace("hello", "ciao")
        elif from_language == "it" and to_language == "en":
            return text.replace("ciao", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "zh":
            return text.replace("hello", "nǐ hǎo")
        elif from_language == "zh" and to_language == "en":
            return text.replace("nǐ hǎo", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "ar":
            return text.replace("hello", "مرحبا")
        elif from_language == "ar" and to_language == "en":
            return text.replace("مرحبا", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "ja":
            return text.replace("hello", "konnichiwa")
        elif from_language == "ja" and to_language == "en":
            return text.replace("konnichiwa", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "ko":
            return text.replace("hello", "annyeonghaseyo")
        elif from_language == "ko" and to_language == "en":
            return text.replace("annyeonghaseyo", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "pt":
            return text.replace("hello", "olá")
        elif from_language == "pt" and to_language == "en":
            return text.replace("olá", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "tr":
            return text.replace("hello", "merhaba")
        elif from_language == "tr" and to_language == "en":
            return text.replace("merhaba", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "th":
            return text.replace("hello", "สวัสดี")
        elif from_language == "th" and to_language == "en":
            return text.replace("สวัสดี", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "vi":
            return text.replace("hello", "xin chào")
        elif from_language == "vi" and to_language == "en":
            return text.replace("xin chào", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "id":
            return text.replace("hello", "halo")
        elif from_language == "id" and to_language == "en":
            return text.replace("halo", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "fa":
            return text.replace("hello", "سلام")
        elif from_language == "fa" and to_language == "en":
            return text.replace("سلام", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "he":
            return text.replace("hello", "שלום")
        elif from_language == "he" and to_language == "en":
            return text.replace("שלום", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "el":
            return text.replace("hello", "Γεια σας")
        elif from_language == "el" and to_language == "en":
            return text.replace("Γεια σας", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "hu":
            return text.replace("hello", "szia")
        elif from_language == "hu" and to_language == "en":
            return text.replace("szia", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "cs":
            return text.replace("hello", "ahoj")
        elif from_language == "cs" and to_language == "en":
            return text.replace("ahoj", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "sk":
            return text.replace("hello", "ahoj")
        elif from_language == "sk" and to_language == "en":
            return text.replace("ahoj", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "pl":
            return text.replace("hello", "cześć")
        elif from_language == "pl" and to_language == "en":
            return text.replace("cześć", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "ro":
            return text.replace("hello", "salut")
        elif from_language == "ro" and to_language == "en":
            return text.replace("salut", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "bg":
            return text.replace("hello", "здравей")
        elif from_language == "bg" and to_language == "en":
            return text.replace("здравей", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "sr":
            return text.replace("hello", "добро")
        elif from_language == "sr" and to_language == "en":
            return text.replace("добро", "hello")

        # Simulyatsiya qilish uchun ingliz tilidan tarjima qilish
        if from_language == "en" and to_language == "mk":
            return text.replace("hello", "здраво")
        elif from_language == "mk" and to_language == "en":
            return text

// Sistema de traducción alemán/inglés para Manchester English Academy
const translations = {
    de: {
        nav_home: "Startseite",
        nav_about: "Über uns",
        nav_courses: "Kurse",
        nav_how: "So geht's",
        nav_blog: "Blog",
        nav_contact: "Kontakt",
        logo_text: "Manchester English Academy",
        hero_title: "Englischkurse in Zürich Oerlikon & Seebach",
        hero_subtitle: "Kleine Gruppen und Privatunterricht für Kinder, Jugendliche und Erwachsene in Zürich Nord. Business English, Prüfungsvorbereitung (Cambridge, IELTS) und Alltagsenglisch – vor Ort oder online.",
        hero_btn_primary: "Jetzt per WhatsApp schreiben",
        hero_btn_secondary: "Alle Kurse ansehen",
        about_title: "Ihre Englischschule in Zürich Nord",
        about_subtitle: "Echtes britisches Englisch, freundlich und praxisnah unterrichtet – ganz in Ihrer Nähe in Oerlikon und Seebach",
        about_card1_title: "Qualifizierte Lehrpersonen",
        about_card1_desc: "Unterricht von qualifizierten, erfahrenen Englischlehrern, die die typischen Fehler von Deutsch- und Schweizerdeutschsprachigen kennen – und wissen, wie man sie behebt.",
        about_card2_title: "Kleine Gruppen & Einzelunterricht",
        about_card2_desc: "Kleine Gruppen, damit alle zum Sprechen kommen – oder Privatstunden, ganz auf Sie zugeschnitten. Sie wählen, was zu Ihren Zielen passt.",
        about_card3_title: "In der Nähe oder online",
        about_card3_desc: "Unterricht vor Ort in Zürich Oerlikon und Seebach oder online aus der ganzen Schweiz. Zeiten, die zu Schule und Arbeit passen.",
        about_card4_title: "Kinder, Jugendliche & Erwachsene",
        about_card4_desc: "Von spielerischem Englisch für Kinder über Hausaufgabenhilfe, Gymi- und Cambridge-Vorbereitung bis zu Business English für Erwachsene.",
        courses_title: "Englischkurse in Oerlikon & Seebach",
        courses_subtitle: "Wählen Sie das passende Programm – wir helfen Ihnen, das richtige Niveau zu finden",
        course_badge: "Beliebt",
        course1_title: "Business English",
        course1_desc: "Sicher sprechen in Meetings, Calls, Präsentationen und E-Mails. Ideal für Berufstätige in Zürichs internationalen Firmen.",
        course1_features: "✓ Meetings & Calls\n✓ Präsentationen\n✓ Geschäftliche E-Mails\n✓ Vorstellungsgespräche",
        course2_title: "Allgemeines Englisch",
        course2_desc: "Alltagsenglisch für Reisen, Freunde und das Leben in der Schweiz. Viel Sprechpraxis in einer entspannten kleinen Gruppe.",
        course2_features: "✓ Konversation\n✓ Grammatik einfach erklärt\n✓ Hörverständnis\n✓ Alltagswortschatz",
        course5_title: "Englisch für Kinder & Jugendliche",
        course5_desc: "Spielerisches, strukturiertes Englisch für Kinder und Jugendliche in Seebach und Oerlikon: Spiele, Geschichten, Hausaufgabenhilfe und Gymi-Vorbereitung.",
        course5_features: "✓ Spielerisch lernen\n✓ Hausaufgabenhilfe\n✓ Gymi-Vorbereitung\n✓ Ferienkurse",
        course3_title: "Prüfungsvorbereitung",
        course3_desc: "Bereit für Cambridge (B2 First, C1 Advanced), IELTS oder TOEFL – mit klaren Strategien und echten Übungstests.",
        course3_features: "✓ Cambridge-Prüfungen\n✓ IELTS\n✓ TOEFL\n✓ Übungstests",
        course4_title: "Privatunterricht",
        course4_desc: "Einzelunterricht nach Ihren Zielen und Ihrem Zeitplan – vor Ort in Zürich Nord oder online.",
        course4_features: "✓ 1-zu-1 Betreuung\n✓ Eigener Lernplan\n✓ Flexible Zeiten\n✓ Schneller Fortschritt",
        course_btn: "Per WhatsApp anfragen",
        benefits_title: "Warum Englisch mit uns lernen?",
        benefits_subtitle: "Was gutes Englisch Ihnen in der Schweiz bringt",
        benefit1_title: "Mehr Karrierechancen",
        benefit1_desc: "Englisch ist in vielen Zürcher Firmen Arbeitssprache. Gutes Englisch öffnet Türen zu neuen Jobs, Beförderungen und internationalen Projekten.",
        benefit2_title: "Bessere Noten in der Schule",
        benefit2_desc: "Unterstützung für Schülerinnen, Schüler und Studierende: bessere Noten, Gymi-Vorbereitung und anerkannte Zertifikate wie Cambridge.",
        benefit3_title: "Kulturelles Verständnis",
        benefit3_desc: "Lernen Sie, wie Briten wirklich sprechen – Redewendungen, Humor und Small Talk, die im Lehrbuch fehlen.",
        benefit4_title: "Sicherheit beim Sprechen",
        benefit4_desc: "Schluss mit Übersetzen im Kopf. Sprechen Sie klar und sicher – im Meeting, beim Arzt oder mit Freunden.",
        benefit5_title: "Frei reisen",
        benefit5_desc: "Bestellen, fragen, erklären und Freunde finden – überall, wo Englisch gesprochen wird. Ohne Panik.",
        benefit6_title: "Eine Fähigkeit fürs Leben",
        benefit6_desc: "Englisch ist die Weltsprache von Wirtschaft, Wissenschaft und Technologie. Das zahlt sich ein Leben lang aus.",
        how_title: "So starten Sie – in 3 einfachen Schritten",
        how_subtitle: "Keine komplizierten Formulare. Schreiben Sie uns einfach.",
        how1_title: "Schreiben Sie uns auf WhatsApp",
        how1_text: "Sagen Sie uns, für wen der Kurs ist (Sie, Ihr Kind, Ihr Team) und wofür Sie Englisch brauchen.",
        how2_title: "Wir finden Ihr Niveau",
        how2_text: "Ein kurzes Gespräch über Niveau und Ziele – dann schlagen wir die passende Gruppe oder Privatstunden vor.",
        how3_title: "Loslegen",
        how3_text: "Steigen Sie in Ihre Gruppe in Oerlikon oder Seebach ein oder starten Sie online – und haben Sie endlich Freude am Englischsprechen.",
        how_btn: "Jetzt per WhatsApp starten",
        contact_title: "Kontaktieren Sie uns noch heute",
        contact_subtitle: "Am schnellsten per WhatsApp. Wir antworten meist am selben Tag.",
        contact_info_title: "Kontakt",
        contact_email_label: "E-Mail-Adresse",
        contact_locations_label: "Wo wir unterrichten",
        contact_locations_text: "Zürich Oerlikon & Seebach (Zürich Nord) – und online in der ganzen Schweiz",
        contact_follow: "Folgen Sie uns",
        contact_whatsapp_title: "Scannen für WhatsApp-Chat",
        contact_whatsapp_subtext: "Wir antworten meist am selben Tag",
        form_name: "Vollständiger Name *",
        form_email: "E-Mail-Adresse *",
        form_phone: "Telefonnummer *",
        form_course_select: "Welcher Kurs interessiert Sie? *",
        form_course_business: "Business English",
        form_course_general: "Allgemeines Englisch",
        form_course_kids: "Englisch für Kinder & Jugendliche",
        form_course_exam: "Prüfungsvorbereitung",
        form_course_private: "Privatunterricht",
        form_message: "Ihre Nachricht *",
        form_submit: "Nachricht senden",
        form_sending: "Wird gesendet...",
        form_privacy: "Mit dem Absenden erklären Sie sich einverstanden, dass wir Ihre Daten zur Beantwortung Ihrer Anfrage verwenden.",
        form_success: "Vielen Dank! Ihre Nachricht wurde gesendet. Wir melden uns bald bei Ihnen!",
        form_error: "Hoppla! Etwas ist schiefgelaufen. Bitte versuchen Sie es erneut oder schreiben Sie uns direkt per WhatsApp.",
        form_validation_fill: "Bitte füllen Sie alle Pflichtfelder aus.",
        form_validation_email: "Bitte geben Sie eine gültige E-Mail-Adresse ein.",
        footer_title: "Manchester English Academy",
        footer_desc: "Easy English Classes – Englisch für Kinder, Jugendliche und Erwachsene in Zürich Oerlikon & Seebach.",
        footer_quick_links: "Schnelllinks",
        footer_about: "Über uns",
        footer_courses: "Englischkurse",
        footer_contact: "Kontakt",
        footer_contact_info: "Kontaktinformationen",
        footer_email: "E-Mail:",
        footer_locations: "Zürich Oerlikon & Seebach · online",
        footer_copyright: "© 2026 Manchester English Academy · Easy English Classes, Zürich. Alle Rechte vorbehalten.",
        footer_privacy: "Datenschutz"
    },
    en: {
        nav_home: "Home",
        nav_about: "About",
        nav_courses: "Courses",
        nav_how: "How it works",
        nav_blog: "Blog",
        nav_contact: "Contact",
        logo_text: "Manchester English Academy",
        hero_title: "English Classes in Zürich Oerlikon & Seebach",
        hero_subtitle: "Small groups and private lessons for kids, teens and adults in Zürich Nord. Business English, exam preparation (Cambridge, IELTS) and everyday English – in person or online.",
        hero_btn_primary: "Message us on WhatsApp",
        hero_btn_secondary: "View All Courses",
        about_title: "Your English school in Zürich Nord",
        about_subtitle: "Real British English, taught in a friendly, practical way – close to home in Oerlikon and Seebach",
        about_card1_title: "Qualified Teachers",
        about_card1_desc: "Lessons planned and taught by qualified, experienced English teachers who know the mistakes German and Swiss German speakers make – and how to fix them.",
        about_card2_title: "Small Groups & 1-to-1",
        about_card2_desc: "Small groups so everyone gets to speak, or private lessons tailored to you. You choose what fits your goals.",
        about_card3_title: "Close to Home or Online",
        about_card3_desc: "Classes in person in Zürich Oerlikon and Seebach, or online from anywhere in Switzerland. Times that work around school and work.",
        about_card4_title: "Kids, Teens & Adults",
        about_card4_desc: "From playful English for children to homework help, Gymi and Cambridge prep for teens, and Business English for adults.",
        courses_title: "English Courses in Oerlikon & Seebach",
        courses_subtitle: "Choose the programme that fits your goals – we'll help you find the right level",
        course_badge: "Most Popular",
        course1_title: "Business English",
        course1_desc: "Speak confidently in meetings, calls, presentations and emails. Ideal for professionals working in Zürich's international companies.",
        course1_features: "✓ Meetings & Calls\n✓ Presentations\n✓ Professional Emails\n✓ Job Interviews",
        course2_title: "General English",
        course2_desc: "Everyday English for travel, friends and life in Switzerland. Lots of speaking practice in a relaxed small group.",
        course2_features: "✓ Conversation\n✓ Grammar Made Simple\n✓ Listening\n✓ Everyday Vocabulary",
        course5_title: "English for Kids & Teens",
        course5_desc: "Fun, structured English for children and teenagers in Seebach and Oerlikon: games, stories, homework help and Gymi preparation.",
        course5_features: "✓ Playful Learning\n✓ Homework Help\n✓ Gymi Prep\n✓ Holiday Groups",
        course3_title: "Exam Preparation",
        course3_desc: "Get ready for Cambridge (B2 First, C1 Advanced), IELTS or TOEFL with clear strategies and real practice tests.",
        course3_features: "✓ Cambridge Exams\n✓ IELTS\n✓ TOEFL\n✓ Practice Tests",
        course4_title: "Private Lessons",
        course4_desc: "One-to-one lessons built around your goals and your timetable – in person in Zürich Nord or online.",
        course4_features: "✓ 1-to-1 Attention\n✓ Your Own Plan\n✓ Flexible Times\n✓ Fast Progress",
        course_btn: "Ask on WhatsApp",
        benefits_title: "Why Learn English with Us?",
        benefits_subtitle: "What good English can do for you in Switzerland",
        benefit1_title: "More Career Opportunities",
        benefit1_desc: "English is the working language of many companies in Zürich. Good English opens doors to new jobs, promotions and international projects.",
        benefit2_title: "Better Results at School",
        benefit2_desc: "Support for pupils and students: stronger grades, Gymi preparation and recognised certificates like Cambridge.",
        benefit3_title: "Cultural Understanding",
        benefit3_desc: "Learn how British people really speak – the idioms, the humour and the small talk that textbooks leave out.",
        benefit4_title: "Confidence When You Speak",
        benefit4_desc: "Stop translating in your head. Speak clearly and confidently in meetings, at the doctor's, or chatting with friends.",
        benefit5_title: "Travel Freely",
        benefit5_desc: "Order, ask, explain and make friends anywhere English is spoken – without the panic.",
        benefit6_title: "A Skill for Life",
        benefit6_desc: "English is the global language of business, science and technology. It pays off for the rest of your life.",
        how_title: "How to Start – in 3 Easy Steps",
        how_subtitle: "No complicated forms. Just write to us.",
        how1_title: "Write to us on WhatsApp",
        how1_text: "Tell us who the classes are for (you, your child, your team) and what you need English for.",
        how2_title: "We find your level",
        how2_text: "A short chat about your level and goals, so we can suggest the right group or private lessons.",
        how3_title: "Start learning",
        how3_text: "Join your group in Oerlikon or Seebach, or start online – and finally enjoy speaking English.",
        how_btn: "Start now on WhatsApp",
        contact_title: "Contact Us Today",
        contact_subtitle: "The fastest way: WhatsApp. We usually answer the same day.",
        contact_info_title: "Get in Touch With Us",
        contact_email_label: "Email Address",
        contact_locations_label: "Where We Teach",
        contact_locations_text: "Zürich Oerlikon & Seebach (Zürich Nord) – and online throughout Switzerland",
        contact_follow: "Follow us",
        contact_whatsapp_title: "Scan to Chat on WhatsApp",
        contact_whatsapp_subtext: "We usually answer the same day",
        form_name: "Full Name *",
        form_email: "Email Address *",
        form_phone: "Phone Number *",
        form_course_select: "Select Your Course Interest *",
        form_course_business: "Business English",
        form_course_general: "General English",
        form_course_kids: "English for Kids & Teens",
        form_course_exam: "Exam Preparation",
        form_course_private: "Private Lessons",
        form_message: "Your Message *",
        form_submit: "Send Message",
        form_sending: "Sending...",
        form_privacy: "By sending this form you agree that we use your data to answer your enquiry.",
        form_success: "Thank you! Your message has been sent. We will contact you soon!",
        form_error: "Oops! Something went wrong. Please try again or write to us directly on WhatsApp.",
        form_validation_fill: "Please fill in all required fields.",
        form_validation_email: "Please enter a valid email address.",
        footer_title: "Manchester English Academy",
        footer_desc: "Easy English Classes – English for kids, teens and adults in Zürich Oerlikon & Seebach.",
        footer_quick_links: "Quick Links",
        footer_about: "About Us",
        footer_courses: "English Courses",
        footer_contact: "Contact Us",
        footer_contact_info: "Contact Information",
        footer_email: "Email:",
        footer_locations: "Zürich Oerlikon & Seebach · online",
        footer_copyright: "© 2026 Manchester English Academy · Easy English Classes, Zürich. All rights reserved.",
        footer_privacy: "Privacy Policy"
    }
};

// Función para cambiar el idioma
function changeLanguage(lang) {
    // Guardar preferencia en localStorage
    localStorage.setItem('preferredLanguage', lang);
    
    // Actualizar el atributo lang del HTML
    document.documentElement.lang = lang === 'de' ? 'de' : 'en';
    
    // Actualizar todos los elementos con data-translate
    document.querySelectorAll('[data-translate]').forEach(element => {
        const key = element.getAttribute('data-translate');
        if (translations[lang][key]) {
            if (element.tagName === 'INPUT' || element.tagName === 'TEXTAREA') {
                element.placeholder = translations[lang][key];
            } else if (element.tagName === 'SELECT' && key === 'form_course_select') {
                element.options[0].text = translations[lang][key];
            } else if (element.tagName === 'OPTION') {
                // Actualizar opciones del select
                const optionKey = element.getAttribute('data-translate');
                element.textContent = translations[lang][optionKey];
            } else {
                // Para elementos con saltos de línea (features)
                if (translations[lang][key].includes('\n')) {
                    element.innerHTML = translations[lang][key].replace(/\n/g, '<br>');
                } else {
                    element.textContent = translations[lang][key];
                }
            }
        }
    });
    
    // Actualizar banderas activas
    document.querySelectorAll('.lang-switch').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-lang="${lang}"]`).classList.add('active');
    
    // Actualizar texto del botón de envío del formulario si está enviando
    const submitBtn = document.querySelector('.btn-submit');
    if (submitBtn && submitBtn.disabled) {
        submitBtn.textContent = translations[lang].form_sending;
    }
}

// Inicializar idioma al cargar la página
document.addEventListener('DOMContentLoaded', function() {
    // Detectar idioma del navegador o usar el guardado
    let defaultLang = localStorage.getItem('preferredLanguage');
    
    if (!defaultLang) {
        // Detectar idioma del navegador
        const browserLang = navigator.language.toLowerCase();
        defaultLang = browserLang.startsWith('de') ? 'de' : 'en';
    }
    
    changeLanguage(defaultLang);
});

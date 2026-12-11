# Manchester English Academy · Easy English Classes – Website

Live: https://easyenglishclasses4you.github.io/

## Contact settings
- **WhatsApp:** +41 77 804 97 93. This number is set in `script.js` (`whatsappNumber`) and in the `wa.me` links in the HTML.
- **Form:** messages are sent through FormSubmit to easyenglishclasses4you@gmail.com. The first time someone submits the form, FormSubmit sends a confirmation email, which has to be clicked once.
- **Location wording:** Zürich Oerlikon & Seebach (Zürich Nord). The website shows no prices.

## Pages
- `index.html`: main page in German, English, French and Italian (flag buttons in the header). Texts are in `translations.js`. When you change CSS or JS, bump the `?v=` number in `index.html` so browsers load the new version.
- `englischkurs-oerlikon.html`, `englisch-kinder-seebach.html`: local landing pages.
- `privacy.html`: privacy policy (Swiss nDSG).
- `blog/`: the blog. Do not edit the generated files in it by hand.

## Blog (EN + DE / FR / IT)
1. Write the English post as Markdown in `blog/_src/YYYY-MM-DD-slug.md` (lang: en). Add the translations with the same slug and date: `YYYY-MM-DD-slug.de.md`, `.fr.md`, `.it.md`. The front matter needs title, description, date, slug, lang, keyword and tags. See `tools/build.py` for the format. The builder adds flag links between the languages, a sales box in the middle and at the end, and links to the socials.
2. Run `pip install markdown && python3 tools/build.py`. This builds the post pages, `blog/index.html` and `sitemap.xml`. Posts with a future date are not published until that day.
3. Commit and push to `main`. GitHub Pages publishes the changes automatically.

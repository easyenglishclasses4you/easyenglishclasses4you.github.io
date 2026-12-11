# Manchester English Academy · Easy English Classes – Website

Live: https://easyenglishclasses4you.github.io/

## Contact settings
- **WhatsApp:** +41 77 804 97 93. This number is set in `script.js` (`whatsappNumber`) and in the `wa.me` links in the HTML.
- **Form:** messages are sent through FormSubmit to easyenglishclasses4you@gmail.com. The first time someone submits the form, FormSubmit sends a confirmation email, which has to be clicked once.
- **Location wording:** Zürich Oerlikon & Seebach (Zürich Nord). The website shows no prices.

## Pages
- `index.html`: main page in German and English. Texts are in `translations.js`.
- `englischkurs-oerlikon.html`, `englisch-kinder-seebach.html`: local landing pages.
- `privacy.html`: privacy policy (Swiss nDSG).
- `blog/`: the blog. Do not edit the generated files in it by hand.

## Blog
1. Write a post as Markdown in `blog/_src/YYYY-MM-DD-slug.md`. The front matter needs title, description, date, slug, lang, keyword and tags. See `tools/build.py` for the format.
2. Run `pip install markdown && python3 tools/build.py`. This builds the post pages, `blog/index.html` and `sitemap.xml`. Posts with a future date are not published until that day.
3. Commit and push to `main`. GitHub Pages publishes the changes automatically.

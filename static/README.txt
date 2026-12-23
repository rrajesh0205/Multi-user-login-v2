QUILL — Free minimal long-form personal blog template by uiCookies

Design concept
Quill treats the blog as a reading room, not a feed. The whole site is set like a
printed book of essays: a warm "about the author" band opens it, the recent-essays
list is styled as a book's table of contents (folio numbers, dotted leaders and
reading times rather than photo cards), and the footer closes with a colophon. The
companion post.html is a proper long-form reading layout — drop cap, wide measure,
pull quote, a real footnote system, prev/next and a quiet reading-progress bar. It is
deliberately the opposite of a busy magazine: restrained, typographic, reading-first.

Palette ("reading room" — warm oat neutrals with one restrained study green)
  --paper  #F2F0EA  warm oat page (not cream, not newsprint)
  --band   #E8E4D9  warm section band (intro, featured, footer)
  --ink    #23211C  soft warm near-black — headlines & body
  --muted  #625D51  taupe-grey secondary text
  --accent #445C3F  muted moss / study green — links, drop cap, small marks only
  --rule   #D6D1C3  hairline rules
Deliberately avoids the cream+serif+terracotta cliche and shares nothing with the
category's magazine sibling: no navy masthead, no ochre — a single quiet green instead.

Font pairing
  Newsreader       — display headlines AND long-form reading serif (literary, warm)
  Hanken Grotesk   — navigation, dates, reading times, buttons and labels (quiet sans)

Tech
Bootstrap 5 (self-hosted, relative paths), vanilla JS only (no jQuery), inline-SVG
icons only (no icon fonts), Google Fonts. Mobile-first 360-1440, semantic landmarks,
skip link, visible :focus-visible styles, prefers-reduced-motion honored. Newsletter
form is front-end only — point its handler at your provider to make it live. Deploys
clean under a strict Content-Security-Policy.

Pages: index.html (essay home) · post.html (single long-form essay)
© 2026 — Free template by uiCookies.

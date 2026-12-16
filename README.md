# Doncaster Town Moor Golf Club: website redesign

A conversion-focused redesign of the homepage of https://dtmgc.co.uk/.
It's a static site with no build step. Open `index.html` in a browser or serve the folder with any static host.

## Structure
- `index.html`: single-page homepage with all sections
- `assets/css/style.css`: design system (colours from the club crest, Fraunces + Inter type)
- `assets/js/main.js`: sticky header, mobile menu, scroll reveal, mobile CTA bar, CTA click tracking hook
- `assets/img/`: the club's own photos and crest, converted to WebP

## Conversion features
- "Book a tee time" CTA in the header, hero, price card, visitors section, final CTA and a sticky mobile bar (links to BRS visitor booking)
- Visible pricing: green fees £30/£35, buggy £25, membership £995 / £50 / £25
- "No joining fee" offer, "Most popular" plan and application form download
- Four paths for different audiences (visitor, member, society, event)
- 2027 Opens with dates and entry fees, Facebook reviews, FAQ, and phone options 2 and 3 surfaced
- SEO: meta and OG tags, plus `GolfCourse` JSON-LD
- `data-cta` attributes push `cta_click` events to GA4/GTM if they are added

All content (prices, dates, contact details, reviews) is taken from the live site as of December 2026. Deeper pages (flyovers, course card, history, calendar, policies) link to the existing site.

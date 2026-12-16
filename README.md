# Doncaster Town Moor Golf Club: website redesign

A conversion-focused redesign of https://dtmgc.co.uk/.
It's a static site: the built `*.html` files in the root can be served by any static host as they are.

## Pages
| Page | Contents |
| --- | --- |
| `index.html` | Homepage: hero with prices, audience paths, membership, course, visitors, Opens, clubhouse, reviews, FAQ |
| `course.html` | Hole-by-hole explorer with Vimeo flyovers, full scorecard, layout, slope |
| `visitors.html` | Green fees, buggy hire, 2027 Opens, dress code |
| `membership.html` | Plans, how to join, reciprocal clubs, juniors, FAQ |
| `clubhouse.html` | Off Course bar and food, functions, cabaret, The Quizness, funeral wakes |
| `societies.html` | Society packages and race-day coach packages |
| `professional.html` | Pro shop, lessons, fittings, repairs |
| `contact.html` | Phone options, emails, address, map |
| `calendar.html` | Club Google Calendar embed |
| `history.html` | Timeline plus the full centenary history by D. A. Horncastle |
| `partners.html` | Corporate partners |

## Editing
Don't edit the root `*.html` files directly. Edit the sources and rebuild:

```bash
python3 build.py
```

- `src/pages/*.html`: each page's main content, starting with a JSON comment holding its title, description and active nav item
- `src/partials/`: shared head, header and footer
- `src/data/course.json`: per-hole yardages, par, SI and flyover video IDs. The scorecard and hole explorer are generated from it.
- `assets/css/style.css`: design system (colours from the club crest, Fraunces + Inter type)
- `assets/js/main.js`: sticky header, mobile menu, scroll reveal, mobile CTA bar, hole explorer, CTA click tracking hook
- `assets/img/`: the club's own photos, logos and crest, converted to WebP/PNG

## Conversion features
- "Book a tee time" CTA in the header, hero, price card, visitors section, final CTA and a sticky mobile bar (links to BRS visitor booking)
- Visible pricing: green fees £30/£35, buggy £25, membership £995 / £50 / £25
- "No joining fee" offer, "Most popular" plan and application form download
- Four paths for different audiences (visitor, member, society, event)
- 2027 Opens with dates and entry fees, Facebook reviews, FAQ, and phone options 2 and 3 surfaced
- SEO: meta and OG tags, plus `GolfCourse` JSON-LD
- `data-cta` attributes push `cta_click` events to GA4/GTM if they are added

All content (prices, dates, contact details, reviews) is taken from the live site as of December 2026. Policy PDFs and the membership application form still link to the files on the existing site.

# QA report — source project build

**Build date:** 14 December 2026  
**Target origin:** `https://thearwallet.co.im/`  
**Scope:** static source inspection and local file-level checks. The site is not yet deployed to the target domain.

## Implemented

- Eight indexable static pages: homepage, full guide, ARB Coin explainer, APK safety, P2P/UPI guide, About, Disclaimer and Privacy.
- One custom 404 page with noindex.
- Unique title, meta description, canonical URL, Open Graph and Twitter card metadata for each indexable page.
- Semantic HTML5 sections, navigation landmarks, one primary H1 per page, heading hierarchy, skip link and keyboard-operable mobile navigation.
- Responsive mobile-first CSS; reduced-motion support; no external font, image, analytics or advertising requests.
- XML sitemap, robots.txt, web manifest, favicon, social preview SVG, and hosting security/cache header file.
- JSON-LD limited to WebSite, page/article metadata and BreadcrumbList where visible breadcrumbs are present. No Product, SoftwareApplication, ratings or FAQPage markup is present.
- External factual references link to primary documentation from Arbitrum DAO, FIU-IND, NPCI, Android Help and Google Search Central.
- No unverified login links, APK files, payment forms, signup CTAs, referral claims or transaction flows.

## Local checks to run

Run `python3 scripts/check_site.py` from the project root. The script checks required files, page metadata, canonical URL uniqueness, JSON-LD parseability, local links, sitemap alignment and single-H1 counts.

## Not yet tested / cannot be claimed

- Live HTTPS, DNS, redirect chain, origin response headers and 404 status code (deployment required).
- Google indexing, crawlability as seen by Googlebot, Search Console properties, selected canonicals or rankings.
- Lighthouse score, PageSpeed Insights results or CrUX field metrics.
- LCP, INP and CLS in real user traffic. These require deployed measurement; thresholds are targets, not claimed results.
- W3C Nu HTML Checker, axe/WCAG audit and cross-browser/device tests. The source uses semantic elements and visible focus styles, but this is not a formal accessibility certification.
- AMP validation. AMP is intentionally not implemented because no benefit has been established for this small static guide.
- Legal sufficiency of the disclaimer/privacy policy, and identity of the publisher. Publisher name, editor and contact details are not supplied and remain launch blockers.

## Known launch blockers

1. Add truthful publisher/editor details and a functioning correction/privacy contact.
2. Deploy and configure DNS/TLS for the actual domain.
3. Run hosted performance, accessibility, security-header and structured-data tests.
4. Review the content with a qualified legal professional if the publisher plans to make specific regulatory or platform-related claims.

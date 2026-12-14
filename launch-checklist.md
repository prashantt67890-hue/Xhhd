# Pre-launch and post-launch checklist

## Must complete before public launch

- [ ] Confirm legal control of `thearwallet.co.im` and the canonical HTTPS host.
- [ ] Add the real legal publisher/owner name and accurately described editor to About and legal pages.
- [ ] Add a working correction/privacy contact email (not an invented address).
- [ ] Have the legal context and disclaimers reviewed for the publisher's jurisdiction and intended audience.
- [ ] Confirm every external factual claim against the cited primary source.
- [ ] Decide whether any statement about a named platform or domain needs a legal review.
- [ ] Confirm host-specific security-header syntax and HTTPS enforcement.

## Deployment

- [ ] Deploy the project root as a static site.
- [ ] Connect apex domain `thearwallet.co.im` using the host's exact DNS instructions.
- [ ] Verify TLS certificate and HTTP-to-HTTPS redirect.
- [ ] Choose one canonical host (currently apex, non-www) and 301-redirect alternatives at the edge.
- [ ] Verify that trailing-slash routes resolve and unknown paths return a 404 status with `404.html`.
- [ ] Check `/robots.txt` and `/sitemap.xml` over production HTTPS.
- [ ] Confirm `_headers` or translated host configuration is active.

## Search and measurement

- [ ] Verify the domain property in Google Search Console using its DNS TXT record.
- [ ] Submit `https://thearwallet.co.im/sitemap.xml`.
- [ ] Inspect homepage and core guide pages; check Google-selected canonical.
- [ ] Verify Open Graph metadata using a current social preview debugger.
- [ ] Validate JSON-LD with Schema.org Validator; test Google rich results only where an eligible feature exists.
- [ ] Run Lighthouse on mobile and desktop against the deployed domain.
- [ ] Measure real-user Core Web Vitals at the 75th percentile when sufficient field data becomes available.
- [ ] Review Search Console indexing, HTTPS, Core Web Vitals, manual actions and search queries monthly.

## Ongoing editorial maintenance

- [ ] Recheck official token, FIU-IND and NPCI links every quarter or after a relevant announcement.
- [ ] Update visible reviewed dates and sitemap `lastmod` only after substantive changes.
- [ ] Add a correction log for material factual updates.
- [ ] Do not add analytics, ad-tech or forms without updating the privacy policy and relevant consent controls.

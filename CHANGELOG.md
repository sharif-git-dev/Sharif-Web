# Changelog

## 2026-12-12

- Fixed large headlines cutting off the bottom of letters such as the "g" in "Intelligent".
- Added light WebP images for project cards, large case-study screens, the portrait and testimonial photos. Images loaded on a phone drop from about 2.6 MB to 0.4 MB on Home and from 3.5 MB to 0.6 MB on Work. `scripts/build_web_images.py` generates them; the originals are unchanged.
- Fixed the footer Animations switch so turning it on also restores thumbnail hover motion when the system asks for reduced motion.
- Stopped the About toolkit from announcing every automatic change to screen readers; it now announces only the tool a visitor picks.
- Made the Work filters respond faster: matching cards stay in place and new ones fade in within about a quarter of a second.
- Tidied the phone footer and enlarged the touch area of its links, the logo, text links and contact links.

## 2026-11-17

- Added JobApply as a featured case study with its live Vercel deployment, GitHub source repository link, and product screens covering application tailoring, ranked job search, the five-stage pipeline, and AI provider settings.

## 2026-11-14

- Rebuilt the portfolio with a shared dark/light design system, responsive navigation, case-study template and motion preferences.
- Fixed mobile drawer behavior when opening the menu partway down a page, including scroll restoration and closing the current-page link.
- Added a custom cursor with touch-device and reduced-motion support.
- Added Immigration PathFinder and WhisperLM with project descriptions and live links; WhisperLM also links to its source repository.
- Documented Immigration PathFinder's contextual AI case assistant and Civic Sol's AI-assisted article workflow.
- Curated case-study images, added descriptive captions beside matching deliverables, restored useful product screens, and softened thumbnail hover motion.
- Replaced Civic Sol imagery with light-mode screenshots captured after dismissing the update announcement.
- Ordered Work with Civic Sol, WhisperLM and Immigration PathFinder first, followed by dated projects from newest to oldest.
- Updated homepage features to Civic Sol, WhisperLM, Speed of Light, Adeptia and J-TAK.
- Created a two-page A4 resume PDF with clear sections, consistent spacing and a dedicated print/download action; included the generation scripts.
- Added a PHP/PHPMailer contact endpoint and Plesk configuration instructions. Delivery requires the mailbox password in private server configuration and a live SMTP delivery check.
- Validated the final website with 35 passing React tests and a successful production build.

Production builds and ZIP packages are generated locally rather than committed. The repository contains source, project assets, the checked resume PDF and deployment instructions; private SMTP credentials are excluded.

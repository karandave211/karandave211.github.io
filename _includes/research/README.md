# Research component library

The two research case studies use shared build-time Jekyll includes:

- `components-style.html`: approved research layouts, section styles, responsive rules, theme tokens, slider and connector styles.
- `components-script.html`: three-choice sliding selectors (including keyboard navigation), 1.8-second connector sweep, reduced-motion and viewport handling, and table-of-contents progress.

Use the paired includes with `variant='marketing'` for the marketing layout or `variant='ev'` for the EV layout. Both retain `.research-case.rc-ai` as the root class; `.rc-ev` selects the green theme. The EV variant also binds driver copy and brand panels.

The script expects a `#strategy-map` with a `.strategy-tabs.slider-viewport` containing `.slider-track` buttons and a `.sliding-indicator`; each choice corresponds to one `.lane` with three `.node` elements and two `.flow-connector` elements. Use at least four choices for the existing three-choice-with-peek behavior. Keep buttons and panels in matching order, preserve the accessible names, and retain the initial HTML fallback. The EV variant also expects `#brands` with matching `.brand-tabs` buttons and `.brand-detail` panels, and matching `.driver-copy article` elements. The navigation script expects `.rc-toc` links and the existing progress markup.

For future component additions, extend the shared library only when the behavior should apply across research pages. Keep content and page-specific markup in each research source page; use a distinct include or modifier for a new variant. Test both themes, keyboard selection, reduced motion, mobile layout and the no-JavaScript fallback before opening a PR.

This initial extraction deliberately preserves the existing HTML, CSS and JS order and behavior. The includes are rendered at build time; they add no client-side dependencies, network requests or public URLs.

## Content and templates

Research copy now lives in `_data/research_content.json`, grouped by research key, section and editable text field. HTML markup, layout, links, image sources, accessibility attributes and interaction contracts remain in `marketing-body.html` and `ev-body.html`. Metadata (title, description, permalink) stays in the page front matter. Text is HTML-escaped by the templates.

The two existing formats use `page.html`, which renders the shared styles, matching body template and shared interaction script at build time. For a new research entry of the same format, copy the corresponding data structure to a new key, preserve the matching field names and update the page's include `key`; adapt page-specific links, images and markup with a new body template when necessary. Additional format-specific templates should be created when a new research layout is actually needed, rather than inventing unsupported content.

## Local Insights Studio

Open `scripts/research-studio.html` directly in a browser (download the file from the repository if necessary). Select a template and component, switch desktop/mobile preview, edit copy and export the JSON. The exported file replaces `_data/research_content.json` on a separate review branch; review the diff and run the site validation before merging. There is no automatic GitHub write, login, token or publishing action. Local edits are temporary until exported. Images use the public Insights asset URLs in preview; no analytics or tracking scripts are included. The script directory is excluded by Jekyll, so Studio adds no public route or sitemap entry.

After changing the templates or data, regenerate the bundled Studio file with:
```sh
python3 scripts/validate_research_content.py
python3 scripts/build_research_studio.py
```

Keep the generated Studio file in sync when opening a PR. The generator does not publish; production builds continue to render the research directly from data and templates.

## Visual section builder

Insights Studio now supports reordering (drag or keyboard-accessible arrows), removing and restoring existing research sections, adding research callouts/evidence boundaries/playbook rows, changing visual treatment, and choosing connector motion. Introduction, overview and related research remain pinned. An approved layout is opt-in: `_data/research_layouts.json` is empty initially, so both public pages retain their original approved layout. No layout change is published from Studio.

Download/open `scripts/research-studio.html` to edit a local draft. Export `research_content.json` and/or `research_layouts.json` individually, then replace the matching files under `_data/` on a separate review branch. Removing a section from layout preserves the original copy. Added sections need your own complete text before layout export. Review changes to research scope, internal anchors, and SEO before publishing. Default section designs, the existing 1.8-second animation loop, and reduced-motion support are preserved unless explicitly changed in layout data.

The layout renderer assembles existing section markup server-side at build time in the selected order. Navigation is generated from that order, maintaining static content for crawlers. Optional extra sections are escaped. No new dependency or public editor route is introduced. With a nonempty layout configured, its visual treatments are included only on that research page.

After changing content, layout or templates, run `python3 scripts/validate_research_content.py` and `python3 scripts/build_research_studio.py`. Keep the generated HTML in sync. The generator reads the editor shell (`scripts/research-studio-template.html`) and embeds the current source templates, data and interaction code. Studio never stores credentials or directly commits; it exports files for your normal approval workflow.

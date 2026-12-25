# Research component library

The two research case studies use shared build-time Jekyll includes:

- `components-style.html`: approved research layouts, section styles, responsive rules, theme tokens, slider and connector styles.
- `components-script.html`: three-choice sliding selectors (including keyboard navigation), 1.8-second connector sweep, reduced-motion and viewport handling, and table-of-contents progress.

Use the paired includes with `variant='marketing'` for the marketing layout or `variant='ev'` for the EV layout. Both retain `.research-case.rc-ai` as the root class; `.rc-ev` selects the green theme. The EV variant also binds driver copy and brand panels.

The script expects a `#strategy-map` with a `.strategy-tabs.slider-viewport` containing `.slider-track` buttons and a `.sliding-indicator`; each choice corresponds to one `.lane` with three `.node` elements and two `.flow-connector` elements. Use at least four choices for the existing three-choice-with-peek behavior. Keep buttons and panels in matching order, preserve the accessible names, and retain the initial HTML fallback. The EV variant also expects `#brands` with matching `.brand-tabs` buttons and `.brand-detail` panels, and matching `.driver-copy article` elements. The navigation script expects `.rc-toc` links and the existing progress markup.

For future component additions, extend the shared library only when the behavior should apply across research pages. Keep content and page-specific markup in each research source page; use a distinct include or modifier for a new variant. Test both themes, keyboard selection, reduced motion, mobile layout and the no-JavaScript fallback before opening a PR.

This initial extraction deliberately preserves the existing HTML, CSS and JS order and behavior. The includes are rendered at build time; they add no client-side dependencies, network requests or public URLs.

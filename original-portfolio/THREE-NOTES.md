# Portfolio depth
- The only new runtime dependency is the two ES modules from three@0.180.0. The unmodified vendored build and MIT license are in dist/vendor/three.
- hero-3d.mjs is a decorative, lazily loaded rendering layer. The inline logo illustration remains the fallback. The HTML owns all stage controls, routing, and text.
- The landing page uses the existing static generator (python portfolio.py). The 5 sample-data demos, booking and contact links are not replaced.
- Original shortlist screenshots are kept outside the published site tree.

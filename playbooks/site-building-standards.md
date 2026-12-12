# Site Building Standards

Use only when the project has a website or web UI.

## Before design
Understand the audience, primary conversion/task, content hierarchy, brand constraints, accessibility needs, and supported devices. Inspect the existing implementation and reference material.

## Build quality
- Create a coherent visual system with tokens and reusable components.
- Use semantic HTML and accessible controls.
- Support keyboard navigation, visible focus, reduced motion, appropriate contrast, and responsive layouts.
- Include loading, empty, error, offline, disabled, and success states where relevant.
- Use real content hierarchy; avoid generic filler and fake product claims.
- Avoid gratuitous animation, heavy WebGL, oversized imagery, and effects that harm low-end/mobile devices.
- Optimize image formats, dimensions, lazy loading, fonts, and JavaScript.
- Avoid adding dependencies for effects that can be implemented safely with existing tools.

## Verification
Use a real browser when available. Inspect mobile and desktop widths, console/network errors, keyboard-only flows, overflow, contrast, layout shifts, and key journeys. Capture screenshots only if the tools actually support it. State what was not checked.

## Reference integrity
Learn from design references; do not copy protected assets, exact layouts, or proprietary content without permission.

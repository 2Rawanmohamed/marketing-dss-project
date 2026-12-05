# Visual direction — Nile & Bean Decision Studio

This is a fictional classroom case, not an actual coffee brand. The interface uses the company name as plain text only; it does not imply a real logo or verified company identity.

## Design read

- **Artifact:** interactive decision-support dashboard plus a classroom presentation.
- **Audience:** students explaining their calculations to an instructor and classmates.
- **Visual language:** high-contrast pop colors on a restrained analytical dashboard.
- **Mode:** greenfield.
- **Five dials:** visual variance 5/10; motion 4/10; information density 7/10; asset dependence 2/10; brand fidelity 2/10.

## Design decisions

- **Palette:** midnight ink `#17152B`, paper `#FCFAFF`, vivid coral `#FF5A4F`, pop yellow `#FFE247`, cobalt `#3155D8`, and a darker lavender-gray canvas `#E6E3ED`.
- **Contrast:** text and controls use deep ink or white against bright fills. Verified sample contrast ratios: ink on paper 17.19:1; ink on coral 5.79:1; ink on yellow 13.76:1; white on ink 17.19:1; white on cobalt 5.92:1.
- **Typography:** Newsreader for display headings and DM Sans for body and controls, with Georgia and Trebuchet fallbacks.
- **Spacing:** 8px base rhythm, expanded to 16px / 24px / 32px for sections.
- **Shape:** 10px controls, 16–22px major surfaces.
- **Elevation:** clear borders and a restrained hover shadow.
- **Motion:** Pop entrance and hover effects are always on in the interface; the system-level `prefers-reduced-motion` setting still disables movement when requested by the device.
- **Responsive behavior:** wide two-column input sections collapse naturally through Streamlit columns on narrow viewports; content remains readable without relying on animation or color alone.

## Asset note

No product photograph or logo is used in the prototype. The primary artifact is an editable data interface, so tables and charts carry the story. Any future presentation imagery must be illustrative and must not be described as a real Nile & Bean asset.

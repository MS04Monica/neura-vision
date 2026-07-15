NEURA VISION AI 2.0

Definitive UI/UX Specification

Implementation-Ready Design Document — v1.0

This document extends the approved Design Blueprint into a build-ready specification. Every value below is a final decision, not a range. Where multiple approaches were possible, one is chosen and justified. Developers should not need to make a single subjective visual judgment call while implementing this.


0. Foundational System (Locked Values)

These values are referenced by number throughout the document. They do not change per-screen.

0.1 Grid & Breakpoints

BreakpointWidthColumnsOuter GutterBehaviorDesktop XL≥1440px1296pxFull sidebar + max content 1280px, centeredDesktop1024–1439px1248pxFull sidebar, content fluid to 1120px maxTablet768–1023px824pxSidebar auto-collapses to icon rail (72px)Mobile375–767px416pxSidebar becomes a slide-over drawer, hidden by default

Decision: Sidebar auto-collapses at tablet width rather than at mobile only, because a 260px sidebar on a 768px viewport leaves under 500px for the canvas — not enough room for the two-column processing/results layouts to breathe. This is chosen over a hamburger-at-all-sizes approach because desktop/tablet users benefit from persistent navigation, while only true mobile needs it fully hidden.

0.2 Corner Radius Scale

TokenValueUsageradius-xs6pxChips, small badgesradius-sm10pxButtons, inputs, toastsradius-md16pxSidebar nav items, small cardsradius-lg24pxPrimary cards, dropzone, modalsradius-full999pxPills, avatars, segmented controls

Decision: A 5-step scale (not 3, not 8) — enough to distinguish hierarchy (buttons feel tighter/more precise than cards) without producing visual noise from too many distinct curvatures on screen at once.

0.3 Elevation & Shadow System

Three elevation levels only. Flat design + glass blur handles most depth; shadows are reserved for genuinely floating elements.

LevelShadowUsageE0 (resting)noneBase canvas, static glass cardsE1 (raised)0 4px 16px rgba(0,0,0,0.24)Hovered cards, dropdown menusE2 (floating)0 12px 40px rgba(0,0,0,0.4)Modals, toasts, sticky action barGlow (brand)0 0 32px rgba(124,92,252,0.28)Active/focused primary CTA only

Decision: Glow-shadow is applied ONLY to the single primary action on any given screen. If every button glowed, none would read as primary — glow is a scarce visual resource, spent deliberately.

0.4 Motion System

TokenDurationEasingUsagemotion-instant100msease-outIcon swaps, checkbox ticksmotion-fast150mscubic-bezier(0.4,0,0.2,1)Button press, hover statesmotion-base250mscubic-bezier(0.4,0,0.2,1)Card hover lift, tab switchmotion-slow400mscubic-bezier(0.16,1,0.3,1) (ease-out-expo)Page/state transitions, modal openmotion-ambient3000–4000msease-in-out, infinite alternateBreathing glows, idle pulsesmotion-stagger-gap80ms—Delay between sequential list/card reveals

Motion principle (governing rule): Elements that appear together enter together; elements that appear in sequence enter in sequence. A results dashboard populating all at once feels like a form; populating with an 80ms stagger feels like it's being composed for you in real time. This single rule resolves every "should this animate together or separately" question in the spec below.

Reduced motion: All motion-slow/motion-base transitions collapse to a 100ms opacity-only fade when prefers-reduced-motion is set. Ambient loops (breathing glow, scan-line) are disabled entirely (set to static 100% opacity mid-point of their range).

0.5 Typography — Final Scale

TokenSize / Line-heightWeightTrackingFontDisplay-XL56px / 64px600-1.5%GeistDisplay-L40px / 48px600-1%GeistHeading-L28px / 36px600-0.5%GeistHeading-M20px / 28px5000%GeistBody-L16px / 24px4000%InterBody-M14px / 20px4000%InterCaption12px / 16px500+2%InterEyebrow12px / 16px600+6% uppercaseInterMono-Meta12px / 16px4000%JetBrains Mono

Decision: Only 9 type styles exist in the entire product. Any developer facing an unstyled piece of text must map it to one of these nine — no ad-hoc sizes. This is what keeps a 40-screen product feeling like one product.

0.6 Color — Final Values (with contrast notes)

TokenHexUseContrast vs bg-basebg-base#0A0A0FCanvas background—surfacergba(255,255,255,0.04)Card fill (on blur)—surface-hoverrgba(255,255,255,0.07)Card hover fill—border-defaultrgba(255,255,255,0.08)Card borders—border-strongrgba(255,255,255,0.16)Focused/active borders—text-primary#F5F5F7Primary text17.9:1 (AAA)text-secondary#A1A1AASecondary text8.2:1 (AAA)text-muted#5C5C66Disabled/tertiary text3.9:1 (AA-large only)accent-violet#7C5CFCPrimary brand, CTA start4.6:1 (AA)accent-cyan#35E7C4Brand gradient end, success accents9.1:1 (AAA)success#3DDC97Success states8.4:1warning#F5B851Warning states10.9:1error#F86A6AError states6.8:1

Decision — text-muted usage rule: Because text-muted only passes AA at large-text sizes, it is restricted to Caption/Eyebrow tokens (12px, 500+ weight) only, never Body-M or larger. This is enforced, not optional — it's the one contrast guardrail every card in the spec below respects.


1. Screen: Landing / Hero

1.1 Layout & Grid


Full-viewport height section (min-height: 100vh), content vertically centered within top 90vh, proof-strip occupies remaining space below fold.
Content column: max-width 720px, centered, text-centered alignment (the only centered-text section in the whole product — everywhere else is left-aligned, because a hero is a poster, the app is a workstation).
Vertical stack order: Eyebrow (8px margin-bottom) → Headline (24px margin-bottom) → Subheadline (40px margin-bottom) → CTA row (64px margin-bottom) → Proof strip.


1.2 Exact Specs

ElementSpecEyebrowEyebrow token, accent-cyan color, centeredHeadlineDisplay-XL, text-primary, max 2 lines, wraps at 720pxSubheadlineBody-L, text-secondary, max-width 520px centeredPrimary CTAHeight 52px, horizontal padding 32px, radius-sm, gradient-brand fill, Body-L 500 weight text, Glow shadow (idle, static — not pulsing on landing, see 1.3)Ghost CTAHeight 52px, padding 32px, transparent fill, 1px border-default, text-secondary, positioned 16px right of primary CTA on desktop / stacked 12px below on mobileProof stripHeight 96px, horizontal auto-scroll (CSS marquee, 40s linear loop, pause-on-hover), 4 sample cards visible at once, 16px gap between cards, each card 220×80px

1.3 Background Treatment


bg-base with a radial gradient mesh: two soft blurred blobs — accent-violet at 8% opacity centered at (20%, 10%) of viewport, accent-cyan at 6% opacity at (80%, 40%) — both with 200px blur radius.
Ambient drift: blob positions shift ±40px over a 24s ease-in-out infinite-alternate loop — motion-ambient token, offset so the two blobs never move in sync (one at 24s cycle, other at 31s cycle, avoiding visible repetition/pattern).
Decision — CTA does not pulse on the hero: Idle glow-pulse (motion-ambient) is reserved for the empty dropzone in the Upload screen, because that is the true "waiting for input" moment. On the hero, the CTA is static-glow only, because a pulsing button before the user has even read the headline reads as anxious/pushy, not premium.


1.4 States


Default: as above.
CTA hover: background gradient shifts 10% brighter, glow shadow radius increases from 32px→44px, motion-fast.
CTA active (pressed): scale 0.97, motion-instant.
CTA focus (keyboard): 2px accent-violet outline, 2px offset — this is the only screen-wide focus ring style, applied identically everywhere in the product.
Loading (post-click, before Workspace mounts): CTA text crossfades to a 16px inline spinner (single rotating arc, accent-cyan, 800ms linear infinite) for a maximum of 400ms before transition — if the workspace isn't ready by 400ms, proceed with transition regardless and let the Upload screen's own states handle any residual wait.


1.5 Responsive Behavior


Tablet: Display-XL drops to 40px (matches Display-L token) to preserve 2-line max at narrower width.
Mobile: Headline drops to Heading-L (28px), CTA row stacks vertically (12px gap), proof strip switches from marquee to a static 2-card grid (motion disabled — marquee at mobile width feels cramped, not premium).



2. Screen: Workspace Shell (Persistent Chrome)

2.1 Sidebar — Exact Specs

PropertyValueWidth (expanded)260px, fixedWidth (collapsed)72px, fixedBackgroundsurface at higher opacity: rgba(18,18,24,0.6), backdrop-filter blur 24pxBorder1px solid border-default, right edge onlyPadding20px horizontal, 24px top, 20px bottomLogo block height40px, margin-bottom 32pxPrimary CTA ("+ New Analysis")Height 44px, full-width, radius-sm, gradient-brand fill, margin-bottom 24pxNav section label ("HISTORY" / "SAVED")Eyebrow token, text-muted, margin: 24px bottom 8px, top 4pxNav item height44px, radius-md, horizontal padding 12px, 8px internal gap between icon/thumbnail and labelNav item vertical gap4px between itemsBottom clusterPinned to bottom via flex, 1px top border-default, 16px padding-topAvatar size36px diameter, 2px usage-ring stroke (accent-cyan, proportional arc)

Nav item states:


Default: transparent background, text-secondary label, icon text-secondary.
Hover: background surface-hover, motion-fast.
Active/selected: background surface at rgba(255,255,255,0.06), 2px left accent bar (gradient-brand, radius-full, 20px tall, animates height in from 0 over motion-base on selection), label color text-primary.
Disabled (e.g., saved report still processing): 40% opacity, no hover response, cursor not-allowed.


Collapse behavior: Toggle chevron at bottom-left of sidebar, 32×32px hit target. On collapse: width animates 260px→72px over motion-base, labels fade out at 50% of the transition (motion-fast, starting immediately), icons remain centered, nav item padding adjusts to center icon (12px→0, computed). Tooltips (labeled, Body-M, dark glass background, 8px offset) appear on hover of any collapsed item after a 400ms delay.

Decision — 260/72px, not a hamburger-only pattern: An icon rail (rather than fully hiding navigation) keeps history and saved reports one click away at all times, which matters for a tool people return to repeatedly with prior work — full-hide is reserved for mobile only, where screen real estate is genuinely scarce.

2.2 Top Bar — Exact Specs

PropertyValueHeight64pxBackgroundtransparent by default; on scroll >8px, transitions to rgba(10,10,15,0.7) + blur 16px over motion-fastPadding32px horizontalLeft contentBreadcrumb/session title, Body-L, text-primary, truncates with ellipsis at 400px max-widthRight contentModel status pill (see below) + Export icon button, 16px gap betweenModel status pillHeight 28px, padding 4px 12px, radius-full, border-default, contains 6px status dot + Caption-token label ("GPT-Vision Pro · Ready")

Status dot colors: Ready = success green, Processing = accent-cyan (pulsing, motion-ambient 1.5s), Error = error red (static, no pulse — a pulsing error reads as alarming rather than informative).

2.3 Main Canvas Container


Max-width: 1120px, centered, top padding 48px (desktop) / 32px (tablet) / 20px (mobile).
Vertical alignment: justify-content: center when in Upload (empty) state; switches to justify-content: flex-start the instant a file is selected — this switch itself animates via a 300ms height/position interpolation so the dropzone doesn't jump, it glides upward.



3. Screen: Upload Experience

3.1 Dropzone — Exact Specs

PropertyValueDimensions100% of canvas width, height 360px (desktop) / 280px (mobile)Radiusradius-lg (24px)Border1.5px dashed border-default (default state)BackgroundsurfaceIconCustom aperture glyph, 64px, centered, accent gradient stroke, positioned 96px from topPrimary textHeading-M, text-primary, "Drop an image, or click to browse" — 16px below iconSecondary textCaption, text-muted, "PNG, JPG, WEBP — up to 10MB" — 8px below primary text

3.2 States


Idle (default): As above, plus a slow breathing glow on the border — box-shadow 0 0 0 rgba(124,92,252,0) animating to 0 0 24px rgba(124,92,252,0.15) and back, motion-ambient (3.5s cycle). This is the ONE ambient pulse in the entire Workspace — reserved exclusively for this "awaiting first input" state, never repeated elsewhere, so it retains meaning.
Hover (mouse over, no drag): Border color shifts to border-strong, background lightens to surface-hover, motion-fast. Breathing glow pauses at its current value (doesn't fight with hover feedback).
Drag-over (file dragged above dropzone): Border becomes solid 2px, color shifts to full gradient-brand (achieved via a gradient border technique), background lightens to rgba(255,255,255,0.06), icon scale 1→1.08, entire dropzone scale 1→1.01. All at motion-fast.
File selected (filled state): Dropzone content crossfades out (150ms) while the image preview crossfades in (150ms, starting at 50ms delay — slight overlap, not a hard cut). Preview: image object-fit cover, radius-lg, max-height 360px, centered, subtle E1 shadow. A remove button (24×24px circular, background rgba(0,0,0,0.5), ✕ icon 12px) appears top-right, 12px inset, opacity 0→1 only on dropzone hover (hidden otherwise to reduce visual noise).
Invalid file (wrong type/too large): Border flashes error red for 400ms then returns to idle border color (a "shake" of 4px amplitude, 2 cycles, 300ms total, applied simultaneously). Inline error message replaces secondary text: Caption token, error color, e.g., "File too large — max 10MB." Persists until next interaction.
Uploading (rare — only on slow connections, i.e., between file-select and local-preview-ready): Skeleton block (see 0-level skeleton spec, §7.2) fills the dropzone for whatever brief period file reading takes.


3.3 Post-Selection Layout


Below the filled dropzone: 24px margin, then a horizontally centered primary CTA — Height 48px, padding 28px horizontal, radius-sm, gradient-brand, glow shadow, text "Analyze Image" (Body-L, 500 weight).
Below CTA: 16px margin, a centered ghost disclosure link — Body-M, text-secondary, "Analysis Options ›" — click expands a motion-base height-animated panel containing two segmented controls (Model Depth: Fast/Detailed; Caption Tone: Descriptive/Creative/SEO), each following the Segmented Control spec in §7.4.



4. Screen: AI Analysis (Processing) Experience

4.1 Layout


Two-column split at desktop: left 40% (image dock), right 60% (reasoning panel), 32px gap. Below 1024px (tablet/mobile): stacks vertically, image on top (height capped 240px), reasoning panel below, 24px gap.
Entry transition: the filled dropzone from §3 does NOT get replaced — it morphs: width animates from 100%→40%, height from 360px→320px, position shifts left, all over motion-slow (400ms, ease-out-expo) — this is the single most important transition in the product, as it visually proves continuity ("the same image is now being analyzed," not "a new screen appeared").


4.2 Image Dock (left column)


Container: radius-lg, E1 shadow, border-default.
Scan-line animation: a 2px horizontal line, gradient-brand, full width, glow blur 8px, sweeps top→bottom over 2.5s linear, infinite loop, 0.3 opacity trail fading behind it (achieved via a secondary duplicate line at 40% opacity, 120ms behind the leading line).
Dimensions: 100% of column width, height auto (maintains image aspect ratio, capped at 480px max-height, object-fit contain against a subtle darker letterbox background rgba(0,0,0,0.2) if aspect ratio doesn't fill).


4.3 Reasoning Panel (right column)

PropertyValueContainerNo card background — sits directly on canvas (this panel is content, not a "boxed feature," matching Linear's changelog-style build logs)Progress line2px height, full width, radius-full, track color border-default, fill gradient-brand, animates width 0%→100% in discrete jumps as each step completes (not smooth continuous — jumps reinforce "distinct steps completed," continuous would falsely imply granular real-time progress data that doesn't exist)Step row height40pxStep row gap4pxStep icon20px circle: pending = 1.5px border-default outline only; in-progress = accent-cyan filled, pulsing opacity motion-ambient 1s; complete = success-green filled with 12px white checkmark, scale-in 0→1 over motion-fast on completionStep labelBody-M; pending = text-muted; in-progress = text-primary; complete = text-secondary (recedes once done, so the eye is drawn to what's currently active, not a growing list of past steps)Step revealEach subsequent step fades/slides up 8px into view only once the prior step reaches "in-progress" — never all steps pre-rendered as placeholders, since that would falsely promise a fixed, known step count to the user before it's confirmed

Step sequence (fixed, 5 steps): Analyzing visual composition → Identifying objects and regions → Understanding scene context → Generating caption → Compiling insights.

Decision — no percentage number anywhere: Confirmed final. A numeric percentage implies false precision for a variable-length model inference; the 5-step qualitative sequence plus the scan-line motion communicate progress more honestly and feel more premium than a countdown.

4.4 Cancel Affordance


Small ghost text button, Body-M, text-muted, bottom-left of reasoning panel: "Cancel analysis" — appears only after 2s (avoids offering an exit before the user has even registered what's happening). On click: confirmation not required (low-stakes, reversible action) — immediately returns to Upload state with the same file still loaded in the dropzone.


4.5 Error State (analysis fails)


Scan-line animation stops, freezes at last position, dims to 30% opacity.
Reasoning panel's current in-progress step icon converts to error-red circle with a "!" glyph.
Below the step list: an inline error card appears (slide-down, motion-base) — Body-M message ("Something went wrong analyzing this image."), plus a primary-style but error-colored "Retry" button (44px height, same geometry as primary CTA, error-red gradient instead of brand gradient) and a ghost "Choose different image" link beside it.



5. Screen: Results Experience

5.1 Overall Layout


Single column, max-width 1120px (matches canvas), vertical stack, 24px gap between major cards.
Entry: cards stagger-reveal per the Motion Principle (§0.4) — 80ms gap, each card: opacity 0→1 + translateY 12px→0, motion-base.
Order of appearance (matches order of arrival from the model, per §11 of the original blueprint): Hero Result Bar → Meta Strip → Scene Understanding → Detected Objects → Image Insights → Alternative Captions → sticky Action Bar (fades in once user scrolls past Hero Result Bar, independent of the stagger sequence).


5.2 Hero Result Bar

PropertyValueLayoutTwo-column: image thumbnail left (fixed 160×160px, radius-lg, object-fit cover), caption content right, 24px gapCard padding32pxCard backgroundsurface, border-default, radius-lg, no shadow (E0 — this is the anchor element, it should feel embedded, not floating above the page)Caption textDisplay-L, text-primary, max 3 lines, line-clamp with ellipsis if exceeded (full text available via "Show more" Body-M link beneath if clamped)Above captionEyebrow token, accent-cyan, "AI CAPTION" label, 8px margin-bottom

5.3 Meta Strip


Horizontal row of pill badges, 8px gap, wraps to new line on overflow (mobile).
Each pill: height 28px, padding 4px 12px, radius-full, border-default, surface background, Caption token text, optional 14px icon (2px gap from text): Model name, Processing time ("2.4s"), Confidence score ("94% confidence"), Resolution.


5.4 Scene Understanding Card


Card: surface, border-default, radius-lg, padding 28px.
Heading-M title "Scene Understanding" + small aperture-motif icon (16px, text-secondary), 16px margin-bottom.
Body-L paragraph, text-secondary, max 4 lines default with a "Read more" Body-M accent-cyan link if content exceeds — expands via motion-base height animation, link text swaps to "Show less."


5.5 Detected Objects Panel


Card: same base treatment, padding 28px.
Chips wrap in a flex row, 8px gap both axes.
Chip spec: height 32px, padding 6px 14px, radius-full, border-default, surface background, Body-M text-primary + Mono-Meta confidence value in text-muted parenthetical (e.g., "person (98%)").
Chip hover: background→surface-hover, border→border-strong, motion-fast; simultaneously, a bounding-box overlay fades in (motion-fast) on the Hero Result Bar's thumbnail — wait, thumbnail is only 160px, too small for meaningful overlay, so: decision — hovering a chip instead scrolls-into-view-anchors a larger reference image inline within this same card (a secondary, larger 100%-width copy of the image, max-height 320px, revealed via height-animate from 0, only rendered once the panel is first interacted with, to avoid loading a second image copy for users who never hover). The bounding box itself: 2px solid accent-cyan border, radius-sm, 20% cyan fill, positioned via percentage coordinates from the model output, opacity 0→1 motion-fast.
Chip active/pinned (click, not just hover): border becomes solid accent-cyan 1.5px, persists (bounding overlay stays visible) until another chip is clicked or clicked again to deselect.


5.6 Image Insights Card


Same card treatment, padding 28px.
Internal layout: 2-column grid at desktop (Heading-M subsections: "Composition," "Dominant Colors," "Suggested Tags," "Use Cases"), single column stacked at tablet/mobile, 24px row gap / 32px column gap.
Dominant Colors sub-block: row of 24×24px radius-sm swatches, 6px gap, each with a Mono-Meta hex label beneath on hover only (tooltip, not permanent text — keeps the row visually clean by default).
Suggested Tags / Use Cases: rendered as smaller chips (28px height, same style as Detected Objects chips but non-interactive — no hover bounding-box behavior, cursor default not pointer, since these aren't spatially mappable).


5.7 Alternative Captions


Card, padding 28px.
Segmented control at top (Descriptive / Creative / SEO) — spec per §7.4.
Below, 16px margin-top: the alternate caption text, Body-L, text-primary. On segment switch: current text fades out 100ms, a shimmer skeleton (2 lines, matching Body-L line-height) shows for the (simulated) regeneration period, then new text fades in — total perceived transition target: 400–800ms, never instant (instant swapping would undersell that a re-generation occurred; but never longer than 800ms, or it reads as sluggish for what should be a cached/fast operation).


5.8 Sticky Action Bar

PropertyValuePositionFixed to bottom of canvas viewport area (respects sidebar width, does not float over it), 24px inset from bottomContainerHeight 64px, radius-full, rgba(18,18,24,0.75) background, blur 20px, E2 shadow, border-default, padding 8px 8px 8px 24px, horizontal flex, space-betweenLeftBody-M text-secondary: "Report ready" + success-green 6px dot, 8px gapRight3 icon buttons (Copy, Share, Download — 40×40px each, radius-full, transparent default/surface-hover on hover) + 1 primary pill button "New Analysis" (height 40px, padding 20px, gradient-brand, radius-full)RevealFades + slides up 16px, motion-base, triggered once user scrolls 200px past top of results (i.e., past the Hero Result Bar) — hides again (reverse animation) if user scrolls back above that threshold, so it doesn't compete with the Hero Result Bar's own initial reveal

5.9 Download Action — Success/Error Feedback


Success: Download icon button morphs to a checkmark (icon crossfade, motion-fast) for 1.5s, then reverts. No toast for this specific action (see Copy in §7.6) — but a toast IS used for Download specifically, since it involves file-system output the user should be explicitly reassured about: bottom-right toast, "Report downloaded" + filename, success-green left-border accent, auto-dismiss 4s.
Error (download fails): Icon shakes (4px, 2 cycles, 300ms) and reverts to default; toast appears instead: error-red left-border accent, "Couldn't generate report — try again," with an inline "Retry" text action within the toast itself.



6. Empty, Loading, Success, Error — System-Wide Definitions

6.1 Empty States (non-upload)

Applies to: Sidebar History, Sidebar Saved Reports.

PropertyValueContainerCentered within available space, padding 32px verticalIcon32px, text-muted, relevant glyph (clock for History, bookmark for Saved)MessageBody-M, text-muted, single line, centered, e.g., "Your analyses will appear here."No CTAEmpty states never include a button — the primary CTA already exists elsewhere on screen (the "+ New Analysis" button above), duplicating it here would be redundant emphasis

6.2 Loading — Skeleton Specification


Skeleton shape must match final content's bounding box exactly (same width/height/radius as the real element).
Shimmer: a 120px-wide gradient band (rgba(255,255,255,0) → rgba(255,255,255,0.06) → rgba(255,255,255,0)) sweeps left-to-right across the skeleton shape, 1.4s linear infinite.
Base skeleton fill: rgba(255,255,255,0.03).
Used for: any content load between 300ms–3s (per original blueprint §13 tiering). Under 300ms: nothing rendered. Over 3s: the dedicated Processing screen (§4) takes over instead of a generic skeleton — skeletons are for fetching, the reasoning panel is for thinking.


6.3 Success State (system-wide pattern)


Two tiers only:

Micro-success (copy, chip select): icon-morph only, no toast, no color change to surrounding container.
Macro-success (download, share-link generated, analysis complete): toast notification, success-green left-border accent (3px), 16px success-checkmark icon, Body-M message, auto-dismiss 4s, swipeable-to-dismiss on mobile.



Decision: Analysis completion itself does NOT trigger a toast — the results simply appearing IS the success confirmation (a toast saying "Analysis complete!" on top of the results themselves appearing would be redundant, doubling up the same message).


6.4 Error State (system-wide pattern)


Three severities, visually distinct so users can gauge stakes at a glance:

Inline field error (e.g., invalid file): red text/border directly on the offending element, no toast, no modal — lowest ceremony for lowest-stakes errors.
Card-level error (e.g., analysis failed): dedicated error card within the flow (per §4.5), with explicit retry — medium ceremony, because it blocks a primary task.
System error (e.g., network/API down entirely): a full-canvas state replacing the whole main content area — centered icon (48px, error-red), Heading-M "Something went wrong on our end," Body-M explanation, single "Try again" primary button. Sidebar and top bar remain visible/functional (navigation should never be taken away, even during system errors).



Error color is never used for anything except genuine errors (not warnings, not neutral disabled states) — this keeps red meaningful and non-alarming in ordinary use.



7. Cross-Screen Component Consistency Rules

7.1 Buttons — Complete State Matrix

StatePrimary ButtonSecondary/Ghost ButtonDefaultgradient-brand fill, text-primary text, Glow shadowtransparent fill, border-default, text-secondary textHovergradient brightens 10%, glow radius 32→44px, motion-fastborder→border-strong, background→surface-hover, motion-fastActive/Pressedscale 0.97, motion-instantscale 0.97, motion-instantFocus (keyboard)2px accent-violet outline, 2px offsetsameDisabled40% opacity, no glow, cursor not-allowed, no hover response40% opacity, no hover responseLoadingtext replaced by 16px spinner (centered), width preserved (no layout shift), disabled interactionsame pattern

Sizes (fixed set, no arbitrary in-between sizes): Small (36px height, 16px padding, Body-M) · Default (44px height, 24px padding, Body-L) · Large (52px height, 32px padding, Body-L) — used only on the Hero.

7.2 Cards — Complete State Matrix

StateSpecStatic (non-interactive)surface bg, border-default, radius-lg, E0 — zero hover response, cursor defaultInteractive (clickable card, e.g., history item)Same base + hover: translateY -2px, shadow E0→E1, motion-base; active: translateY 0, shadow back to E1 but scale 0.995, motion-fast

Decision: the distinction between static and interactive cards is enforced by hover behavior alone (no icon/chevron needed to indicate clickability) — if a card doesn't lift on hover, it doesn't do anything; this trains the user's expectation consistently across the whole product within their first few interactions.

7.3 Inputs (search fields, future settings forms)

StateSpecDefaultHeight 44px, radius-sm, surface bg, border-default, padding 12px 16px, Body-M text-primary, placeholder text-mutedHoverborder→border-strongFocusborder→accent-violet (1.5px), no additional outline (border color change is sufficient feedback for text inputs, reserving the outline-ring treatment for buttons/nav where a border-color-only change is less noticeable against small hit areas)Errorborder→error, Caption error message below input, 4px margin-top, error colorDisabled40% opacity, background unchanged, cursor not-allowed

7.4 Segmented Control


Container: height 40px, radius-full, surface bg, border-default, padding 3px, flex row.
Segments: equal-width flex-1, Body-M, radius-full (matches container minus padding), text-secondary default.
Active indicator: a separate absolutely-positioned pill (gradient-brand bg, radius-full) slides between segments on selection via transform: translateX(), motion-base, ease-out-expo — active segment's text becomes text-primary (white), inactive stay text-secondary.


7.5 Chips/Tags

Already fully specified in §5.5/5.6 — reused verbatim anywhere else a chip appears (e.g., future filter UI), no variant deviation permitted.

7.6 Copy-to-Clipboard Pattern (system-wide)


Any copy icon button: on click, icon crossfades copy→checkmark (motion-fast), reverts after 1.5s. No toast (per §6.3 micro-success tier) — this pattern is identical whether copying a caption, a share link, or a JSON snippet, anywhere in the product.


7.7 Modals/Sheets


Used only for: Share dialog, Settings, delete-confirmation.
Desktop: centered modal, max-width 480px, radius-lg, rgba(18,18,24,0.85) bg, blur 24px, E2 shadow, backdrop rgba(0,0,0,0.5) behind it (canvas visually recedes but is not blurred itself — only darkened, to keep the backdrop cheap to render and avoid a double-blur stacking artifact against the already-blurred sidebar).
Mobile: converts to a bottom sheet, slides up from bottom edge, radius-lg on top two corners only, full-width, motion-slow.
Close: ✕ icon button top-right (32×32px), plus backdrop-click-to-dismiss, plus Escape key — all three always available, no exceptions.



8. Scroll Behavior


Sidebar: independently scrollable if History/Saved lists exceed viewport height; sidebar itself (logo, CTA, bottom cluster) stays pinned — only the middle nav-list region scrolls, using a custom thin scrollbar (4px width, rgba(255,255,255,0.15) thumb, no visible track, radius-full).
Main canvas: natural page scroll, no nested scroll containers (nested scroll-within-scroll is avoided everywhere except the sidebar list, to prevent scroll-trapping confusion).
Top bar: background blur activates at 8px scroll threshold (§2.2) — this threshold, not 0px, prevents a flicker on minor accidental scroll/bounce.
Sticky Action Bar (results): activates at 200px scroll threshold (§5.8), specifically past the Hero Result Bar so it never overlaps the results' own entrance animation.
Anchor behavior: clicking a Detected Objects chip that triggers the inline reference-image reveal (§5.5) does NOT auto-scroll the page — the reveal happens in place; forcing a scroll on click would feel like the interface is grabbing control from the user for a low-stakes hover-adjacent action.



9. Icon Usage Rules


Single source: Phosphor Icons, Regular weight only (never Bold/Fill/Duotone variants — mixing weights is a common tell of an unpolished product).
Fixed sizes only: 12px (inline with Caption text), 16px (inline with Body-M/inputs), 20px (nav items, standalone buttons), 24px (top-level empty-state icons), 32–64px (illustrative/empty-state hero icons only, per §6.1 and the aperture glyph).
Color: always text-secondary by default; shifts to text-primary on hover/active parent state; shifts to accent-cyan or gradient only for the three custom brand glyphs (aperture, scan-line, neural-node) — third-party Phosphor icons are never recolored to brand gradient, preserving the gradient's exclusivity as a brand signal.


10. Illustration Usage Rules


Decision: no illustration library, ever. No isometric people, no blob characters, no stock "AI robot" imagery anywhere in the product. This is a deliberate constraint: illustrations date fast and cheapen a technical product's credibility. The only graphic elements beyond photography (the user's own uploaded images) and icons are: the gradient mesh background, the three custom brand glyphs, and the scan-line motif. This restraint is itself a brand signature — competitors will look busier; Neura Vision will look engineered.



11. Responsive Behavior — Master Table

ScreenDesktop (≥1024px)Tablet (768–1023px)Mobile (<768px)HeroCentered, side-by-side CTAs, marquee proof stripSame, Display-L headlineStacked CTAs, static proof grid, Heading-L headlineSidebar260px expandedAuto-collapsed to 72px railHidden; hamburger icon (top bar) opens full-width slide-over drawer, motion-slow, backdrop dismissUploadFull dropzone 360px heightSame, 300px height280px height, icon scales to 48pxProcessingTwo-column 40/60Two-column, narrower gap (24px)Stacked, image capped 240px heightResultsSingle column, 1120px maxSingle column, fluidSingle column, Image Insights grid collapses 2-col→1-col, chips wrap tighter (6px gap)Action BarFloating pill, bottom-center within canvasSameFull-width bar (radius-lg top corners only, not full pill), pinned to true viewport bottom edge


12. Governance Summary — The Five Non-Negotiables

For any future screen not explicitly covered in this document, resolve design decisions against these five rules, in order:


One glow per screen. The gradient/glow treatment marks exactly one primary action. Never zero, never more than one.
Skeletons match shape; spinners are a last resort. Only use a bare spinner where content shape is genuinely unknown (e.g., initial app boot).
Sequence in, sequence out. Anything that populates in a meaningful order (steps, results) reveals with an 80ms stagger. Anything that appears as a single unit (a modal, a toast) does not stagger internally.
Red is reserved. Error color is never repurposed for warnings, neutral states, or emphasis.
No decoration without a referent. Every animated or illustrative element (scan-line, aperture, mesh glow) must trace back to the brand's "vision/intelligence" narrative — if a proposed visual flourish can't be explained by that narrative in one sentence, it doesn't belong in the product.



This specification, together with the approved Design Blueprint, constitutes the complete design authority for Neura Vision AI 2.0. No screen, state, or component should be implemented with values outside what is defined above without a documented design decision added to this file.
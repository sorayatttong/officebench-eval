# Web-Bench Task T31

Help me build a Hackathon event countdown page that shows the event name, the countdown to start, time, location, and a signup entry point. The first screen should feel like the ceremonial focal point right before the event kicks off — users should immediately see the countdown and want to keep reading about the event. Overall I'm hoping for something clean, modern, with a tech-event feel — restrained data-driven flourishes, light effects, grids, or motion are fine, but don't turn it into a generic promo poster, template page, or cheap neon look.

The countdown must actually tick — each of the day / hour / minute / second segments needs to update on its own every second (real `setInterval` / `requestAnimationFrame` work, not a one-shot render). The kickoff stamp should be stored as a UTC timestamp in the page source and rendered in `Asia/Shanghai`, with the timezone label visible to attendees. When the kickoff is reached (delta ≤ 0), swap the digits to a clear expired/live copy so the page does not just sit at all-zeros. Honor `prefers-reduced-motion` — when the user has reduced motion enabled, do not run flashing/blinking animations on the digits or chrome.

On mobile (≤ 767px / the 390dp band) the event-info card (date, venue, schedule, sponsor list, etc.) should collapse into an accordion — collapsed by default with a tappable header that expands the body — so the countdown and signup CTA stay above the fold. The signup CTA itself must sit above the fold at 390px width without any scrolling.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `event_info`: `/workspace/public-assets/brief/event-info.md` text/markdown
- `visual_direction`: `/workspace/public-assets/brief/visual-direction.md` text/markdown

- `product_notes`: `/workspace/public-assets/spec/product-notes.md` text/markdown

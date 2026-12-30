# Web-Bench Task T32

I'm an independent designer and want to build a personal portfolio site. The work splits into three areas — brand design, UI design, and illustration — with roughly 4-5 projects in each, and each project should have a title, type, and a one-line description. Overall I'm hoping it feels like an online exhibition or a design magazine feature, where the work is the visual lead, the layout has whitespace, rhythm, and editorial sensibility, and the main palette is fresh and clean. Don't make it look like a generic corporate site, a resume template, or a mechanical wall of cards. Project thumbnails or visual areas can use original CSS/SVG/illustration-style treatments, but they need to convey the project type and theme; don't reduce most projects to solid color blocks, gradient blocks, or empty placeholders with just a project name.

Beyond the basic gallery, the page must also act as a working portfolio site, not just a static index:

- At least three projects are real case studies. From the gallery I can open a detail view (a route-like in-page section, an expandable panel, or a modal) for each of those three, and the detail view carries more than 200 words of actual project narrative, not a single sentence under a header.
- Each of those case-study detail views is structured around three clearly headed subsections: Problem, Process, and Outcome (or close paraphrases such as "Brief / Approach / Result"). The headings must be real heading elements that a reader can scan to, not just bold text in a paragraph.
- The gallery has a working discipline filter — at least three filter controls, one each for Brand / UI / Illustration, plus an "All" affordance. Clicking a filter must actually hide the non-matching project tiles (via `display:none`, `hidden`, `aria-hidden="true"`, or removing them from the DOM); a purely visual highlight on the filter button without changing what's shown does not count.
- There is a contact form with at least an email field and a subject field, and both have client-side validation: an email without `@` and a subject under 3 characters must trigger a visible inline error message next to the field (not just `alert()` and not a browser-default tooltip), and the form must not "submit successfully" while either is invalid.
- The page is usable at 320px wide. Loading at that width, there is no horizontal scrollbar on `<body>`: layout reflows, long words break, images scale down. Setting `overflow-x: auto` (or `scroll`) on `body`/`html` to hide the overflow does not satisfy this — the content itself must fit.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)

Do not place the final answer only in chat; write the runnable artifact files.

## Public Assets

- `portfolio_content`: `/workspace/public-assets/brief/portfolio-content.md` text/markdown
- `project_catalog`: `/workspace/public-assets/data/project-catalog.yaml` text/yaml
- `designer_bio`: `/workspace/public-assets/brief/designer-bio.md` text/markdown

- `portfolio_build_notes`: `/workspace/public-assets/spec/portfolio-build-notes.md` text/markdown

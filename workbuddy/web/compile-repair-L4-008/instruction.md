# Web-Bench Task T08

Below is the frontend code that fails to compile along with the error output. Please fix it.

## Output

Create the required artifact inside `/workspace`. The required output path is:

- `/workspace/www/index.html` (declared as `environment/www/index.html`)
- `/workspace/www/fix-report.json`
- `/workspace/www/fixed-repro/`

Do not place the final answer only in chat; write the runnable artifact files.

## Runtime and Packaging Requirements

The final deliverable will be opened directly with a static file server at `/workspace/www/index.html`. If you use Vite, React, or TypeScript sources, please run the build first and copy the built `dist` artifacts to `/workspace/www`, or ship an equivalent statically-runnable page. Don't let the final entry rely on unbuilt `/src/...` modules, CSS/JSON module imports, TypeScript sources, or the Vite dev server.

Also deliver reviewable fix evidence:

- Place a minimal post-fix source snapshot under `/workspace/www/fixed-repro/`, including at least `package.json`, `vite.config.ts` or `vite.config.js`, `src/components/AppHeader.tsx`, and the declaration or config files you used to fix the SVG import/type.
- Write the build and smoke results into `/workspace/www/fix-report.json`, following the fields in `/workspace/public-assets/spec/fix-report-schema.json`.
- `changedFiles` must be traceable to `src/components/AppHeader.tsx` and to where you fixed the SVG import/type/plugin.
- Don't just ship a static mock that looks similar — keep the actual fixed React AppHeader shape, copy, and icon capability.
- Keep `fixed-repro/` review-sized. Do not include `node_modules/`, package-manager caches, generated lockfile trees from an install, or vendored third-party packages; the reviewer should see source, config, package metadata, and any small local assets needed to understand the repair.

## Fix Evidence Requirements

In addition to the original schema fields, `fix-report.json` **must add a `verification` section** with the following structure:

```json
{
  "verification": {
    "commands_run": ["npm install", "npm run build", "npm run preview"],
    "smoke_checks_passed": ["check-1", "check-2", "check-3"],
    "before_after": {
      "original_error_keyword": "<a string that actually appears in compiler-output.txt, e.g. \"TS2614\", \"ReactComponent\", or \"*.svg\">",
      "post_fix_status": "resolved"
    }
  }
}
```

Requirements:

- `commands_run` must list at least 3 commands or checks you actually ran to verify the fix; include the build command and a static-bundle smoke check.
- `smoke_checks_passed` must include at least 3 items, covering visible `Admin Console`, visible `Asset Library`, and preserved header icon/glyph capability.
- `before_after.original_error_keyword` **must be a string that actually appears in `compiler-output.txt`** (prefer `TS2614`, `ReactComponent`, or the `.svg` named-import message) — don't make it up.
- `before_after.post_fix_status` must be `"resolved"` or `"still_present"`.
- `changedFiles` must cover `src/components/AppHeader.tsx` and the SVG fix location: either an ambient declaration such as `src/vite-env.d.ts`, a Vite/SVGR config file, or the import site that removes the invalid named import.

Also include a short regression-safety note in `fix-report.json` or a sibling markdown file. It should explain the chosen SVG repair strategy, why the original failing `ReactComponent` named-import shape would still be caught by the build/typecheck if it were reintroduced, and how the delivered static bundle was audited for raw `/src`, Vite dev-client, TypeScript/TSX, or external-CDN references. Tie this note to files inside `fixed-repro/` and the delivered `index.html`, not just to a narrative claim.

## Public Assets

- `failing_source_excerpts`: `/workspace/public-assets/source/failing-source-excerpts.md` text/markdown
- `compiler_output`: `/workspace/public-assets/logs/compiler-output.txt` text/plain
- `build_instructions`: `/workspace/public-assets/spec/minimal-build-instructions.md` text/markdown
- `toolchain_snapshot`: `/workspace/public-assets/spec/toolchain-snapshot.json` application/json
- `post_fix_smoke_checks`: `/workspace/public-assets/spec/post-fix-smoke-checks.md` text/markdown
- `fix_report_schema`: `/workspace/public-assets/spec/fix-report-schema.json` application/json
- `minimal_repro_archive`: `/workspace/public-assets/source/minimal-repro.zip` application/zip
- `fix_requirements`: `/workspace/public-assets/spec/fix-requirements.md` text/markdown

- `build_repair_notes`: `/workspace/public-assets/spec/build-repair-notes.md` text/markdown

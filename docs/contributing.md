# Extending This Site

This site is plain Markdown built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/). Adding new results or research notes takes only a file and a line in `mkdocs.yml`.

## Preview locally

```bash
pip install -r docs/requirements.txt
mkdocs serve
```

Open `http://127.0.0.1:8000` in your browser—changes hot-reload as you edit. Before opening a pull request, run:

```bash
mkdocs build --strict
```

Strict mode catches broken internal links, missing nav entries, and Markdown warnings.

## Add a research log entry

1. Create a dated file such as `docs/log/2027-01-15-bayesian-fit.md`.
2. Add a link row to the top of `docs/log/index.md`.
3. Add it under `Research Log:` in `mkdocs.yml`:

```yaml
  - Research Log:
      - log/index.md
      - 2027-01-15 · Bayesian fit: log/2027-01-15-bayesian-fit.md
      - 2026-12-30 · Feasibility: log/2026-12-30-feasibility.md
      - Extending This Site: contributing.md
```

## Add a new stage results page

1. Save raw script output under `results/YYYY-MM-DD-<name>.txt`.
2. Create `docs/results/<name>.md` summarizing the run and linking to the raw file.
3. Add it under `Results:` in `mkdocs.yml`.

## Conventions

### Evidence badges

Keep simulated and measured claims visually distinct using the built-in HTML badges:

```markdown
<span class="nv-badge nv-badge-sim">Sim</span>
<span class="nv-badge nv-badge-blind">Blind</span>
<span class="nv-badge nv-badge-obs">Obs</span>
```

### Math and diagrams

KaTeX renders inline `$...$` and display `$$...$$` equations automatically. Mermaid diagrams work directly inside fenced ```` ```mermaid ```` blocks.

### Figures

Inline SVGs inside `<figure class="nv-figure">...</figure>` inherit the site's light and dark color tokens automatically (`--nv-primary`, `--nv-accent`, `--nv-danger`, `--nv-ink`). See `docs/results/feasibility.md` for reusable templates.

## Deployment

Every pull request runs `mkdocs build --strict` via `.github/workflows/docs.yml`. Pushing or merging to `main` builds and deploys automatically to GitHub Pages.

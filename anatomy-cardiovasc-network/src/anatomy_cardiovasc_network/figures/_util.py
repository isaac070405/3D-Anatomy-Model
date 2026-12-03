"""Small helpers shared by the figure modules."""
from pathlib import Path


def out_path(out_dir, name):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    return out / name


def write_plotly(fig, out_dir, stem, png=True):
    """Write an interactive HTML and, when kaleido and a Chrome binary are available, a PNG. Returns the written files."""
    written = []
    html = out_path(out_dir, f"{stem}.html")
    fig.write_html(html, include_plotlyjs="cdn")
    written.append(html)
    if png:
        try:
            p = out_path(out_dir, f"{stem}.png")
            fig.write_image(p, scale=1)
            written.append(p)
        except Exception as ex:  # kaleido needs Chrome; the HTML is still complete
            print(f"  PNG skipped for {stem}: {str(ex)[:100]}")
    return written

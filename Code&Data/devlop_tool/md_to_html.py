import argparse
import html
import pathlib
import re
import sys


def _convert_md_basic(text: str) -> str:
    # Minimal fallback: headings, lists, paragraphs, inline code, fenced code
    lines = text.splitlines()
    out: list[str] = []
    in_ul = False
    in_ol = False
    in_code = False

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    codebuf: list[str] = []

    for raw in lines:
        line = raw.rstrip("\n")

        # fenced code blocks
        if line.strip().startswith("```"):
            if in_code:
                # close block
                out.append("<pre><code>" + html.escape("\n".join(codebuf)) + "</code></pre>")
                codebuf = []
                in_code = False
            else:
                close_lists()
                in_code = True
            continue

        if in_code:
            codebuf.append(line)
            continue

        # headings: # .. ######
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            close_lists()
            level = len(m.group(1))
            text_ = m.group(2).strip()
            out.append(f"<h{level}>" + html.escape(text_) + f"</h{level}>")
            continue

        # unordered list '- '
        m = re.match(r"^\s*[-*]\s+(.*)$", line)
        if m:
            if not in_ul:
                close_lists()
                out.append("<ul>")
                in_ul = True
            out.append("  <li>" + _inline_format(m.group(1)) + "</li>")
            continue

        # ordered list like '1) ' or '1. ' or '1、'
        m = re.match(r"^\s*(\d+)\s*[\)\.、]\s+(.*)$", line)
        if m:
            if not in_ol:
                close_lists()
                out.append("<ol>")
                in_ol = True
            out.append("  <li>" + _inline_format(m.group(2)) + "</li>")
            continue

        # blank line => paragraph break
        if line.strip() == "":
            close_lists()
            out.append("")
            continue

        # default paragraph
        close_lists()
        out.append("<p>" + _inline_format(line) + "</p>")

    close_lists()
    # join while preserving blank lines
    return "\n".join([s for s in out if s is not None])


def _inline_format(s: str) -> str:
    # inline code: `code`
    def repl(m: re.Match[str]) -> str:
        return "<code>" + html.escape(m.group(1)) + "</code>"

    s = html.escape(s)
    s = re.sub(r"`([^`]+)`", repl, s)
    return s


def convert_md_to_html(md_path: pathlib.Path, html_path: pathlib.Path) -> None:
    text = md_path.read_text(encoding="utf-8")
    html_body: str
    try:
        import markdown  # type: ignore
        html_body = markdown.markdown(
            text,
            extensions=[
                "extra",
                "admonition",
                "toc",
                "sane_lists",
                "smarty",
            ],
            output_format="html5",
        )
    except Exception:
        html_body = _convert_md_basic(text)

    css = """
    body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans', 'PingFang SC', 'Microsoft YaHei', sans-serif; margin: 2rem auto; max-width: 900px; line-height: 1.6; color: #222; }
    h1, h2, h3, h4 { line-height: 1.25; }
    pre { background: #f6f8fa; padding: 12px; overflow: auto; border-radius: 6px; }
    code { background: #f6f8fa; padding: 2px 4px; border-radius: 4px; }
    table { border-collapse: collapse; width: 100%; margin: 1rem 0; }
    th, td { border: 1px solid #ddd; padding: 8px; }
    th { background: #fafafa; }
    hr { border: none; border-top: 1px solid #eee; margin: 2rem 0; }
    .toc { background: #fbfbfb; border: 1px solid #eee; padding: 10px 14px; border-radius: 6px; }
    @page { size: A4; margin: 18mm 16mm; }
    """

    html = f"""
<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{md_path.stem}</title>
    <style>{css}</style>
  </head>
  <body>
    {html_body}
  </body>
</html>
"""

    html_path.write_text(html, encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Convert Markdown to styled HTML")
    parser.add_argument("input", type=pathlib.Path, help="Path to .md file")
    parser.add_argument("-o", "--output", type=pathlib.Path, help="Output .html path; default same name as input")
    args = parser.parse_args(argv)

    md_path: pathlib.Path = args.input.resolve()
    if not md_path.exists():
        print(f"Input not found: {md_path}", file=sys.stderr)
        return 2

    html_path: pathlib.Path
    if args.output:
        html_path = args.output.resolve()
    else:
        html_path = md_path.with_suffix(".html")

    html_path.parent.mkdir(parents=True, exist_ok=True)

    convert_md_to_html(md_path, html_path)
    print(f"HTML written to: {html_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

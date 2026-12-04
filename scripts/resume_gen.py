#!/usr/bin/env python3
"""Build tailored, ATS-friendly resume HTML files from resume data + per-job tailoring specs.

Usage: python3 scripts/resume_gen.py <resume_data.json> <tailoring.json> <out_dir>
Then:  node scripts/resume_pdf.js <out_dir>      # renders every .html to an A4 PDF

resume_data.json  (kept on the user's private board, never in this repo):
{
  "name": "...", "phone": "...", "links": "linkedin.com/in/... · github.com/...",
  "link_items": [{"label": "LinkedIn", "url": "https://linkedin.com/in/..."}],   # optional: clickable labels
  "bases": {
    "<BaseName e.g. UI>": {
      "email": "...",
      "experience": [ {"company": "...", "title": "...", "dates": "...", "location": "...", "bullets": ["..."]} ],
      "projects":   [ {"name": "...", "dates": "...", "link": "...", "bullets": ["..."]} ],
      "education":  [ {"school": "...", "degree": "...", "dates": "..."} ],
      "achievements": ["..."]
    }
  }
}

tailoring.json: a list of specs, one per opportunity:
{
  "base": "UI", "file": "Name_Company_Role",
  "summary": "one-line summary aimed at this JD",
  "skills": "comma-separated skills the candidate really has, JD keywords first",
  "skills_first": true,
  "rewrite": {"0:1": "reworded bullet 1 of experience 0"},   # reframe only, never invent
  "order":   {"1": [2, 0, 1]}                                 # reorder bullets of experience 1
}
Rule: rewrites and reorders must restate facts already in the resume. Missing skills stay missing.
"""
import html, json, os, sys

def ul(items):
    return "<ul>" + "".join(f"<li>{html.escape(x)}</li>" for x in items) + "</ul>"

CSS = """@page{size:A4;margin:13mm 14mm}
body{font-family:Helvetica,Arial,sans-serif;font-size:9.6pt;line-height:1.32;color:#111;margin:0}
h1{font-size:18pt;margin:0;letter-spacing:.3px}.contact{font-size:9pt;color:#333;margin:2px 0 6px}.contact a{color:#1a4fb4;text-decoration:underline}
.summary{margin:4px 0 2px}h2{font-size:10.5pt;text-transform:uppercase;letter-spacing:.8px;border-bottom:1px solid #444;margin:9px 0 4px;padding-bottom:1px}
.row{display:flex;justify-content:space-between}.sub{color:#333}ul{margin:2px 0 4px 16px;padding:0}li{margin:0 0 1.5px}.job{margin-bottom:3px}.sk{margin:0}"""

def links_html(data):
    """Contact links. Prefer data["link_items"] = [{"label": "LinkedIn", "url": "https://..."}] (clickable
    labels); fall back to the plain data["links"] string."""
    items = [x for x in data.get("link_items", []) if str(x.get("url", "")).startswith("https://")]
    if items:
        return " · ".join(f'<a href="{html.escape(x["url"], quote=True)}">{html.escape(x["label"])}</a>' for x in items)
    return html.escape(data.get("links", ""))

def build(data, spec, out_dir):
    base = data["bases"][spec["base"]]
    exps = json.loads(json.dumps(base["experience"]))
    for key, text in spec.get("rewrite", {}).items():
        e, i = (int(x) for x in key.split(":"))
        exps[e]["bullets"][i] = text
    for e, order in spec.get("order", {}).items():
        b = exps[int(e)]["bullets"]
        exps[int(e)]["bullets"] = [b[i] for i in order]
    e = html.escape
    exp_html = "<h2>Experience</h2>" + "".join(
        f'<div class="job"><div class="row"><b>{e(x["company"])}</b><span>{e(x["dates"])}</span></div>'
        f'<div class="row sub"><i>{e(x["title"])}</i><span>{e(x.get("location",""))}</span></div>{ul(x["bullets"])}</div>'
        for x in exps)
    skills = f"<h2>Technical Skills</h2><p class='sk'>{e(spec['skills'])}</p>" if spec.get("skills") else ""
    proj = ""
    if base.get("projects"):
        proj = "<h2>Projects</h2>" + "".join(
            f'<div class="row"><b>{e(p["name"])}</b><span>{e(p.get("dates",""))}</span></div>'
            + (f'<div class="sub">{e(p["link"])}</div>' if p.get("link") else "") + ul(p["bullets"])
            for p in base["projects"])
    edu = "<h2>Education</h2>" + "".join(
        f'<div class="row"><span><b>{e(x["school"])}</b> — {e(x["degree"])}</span><span>{e(x["dates"])}</span></div>'
        for x in base.get("education", []))
    ach = ("<h2>Achievements &amp; Publications</h2>" + ul(base["achievements"])) if base.get("achievements") else ""
    doc = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
           f'<h1>{e(data["name"])}</h1><div class="contact">{e(data["phone"])} · {e(base["email"])} · {links_html(data)}</div>'
           + (f'<p class="summary">{e(spec["summary"])}</p>' if spec.get("summary") else "")
           + (skills if spec.get("skills_first") else "") + exp_html + ("" if spec.get("skills_first") else skills)
           + proj + edu + ach + "</body></html>")
    with open(os.path.join(out_dir, spec["file"] + ".html"), "w") as f:
        f.write(doc)

if __name__ == "__main__":
    data = json.load(open(sys.argv[1]))
    specs = json.load(open(sys.argv[2]))
    os.makedirs(sys.argv[3], exist_ok=True)
    for s in specs:
        build(data, s, sys.argv[3])
    print(f"built {len(specs)} resume(s) in {sys.argv[3]}")

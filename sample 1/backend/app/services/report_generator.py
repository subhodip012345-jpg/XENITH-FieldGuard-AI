import base64, io
from xml.sax.saxutils import escape

def pdf(r):
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Image, Table, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    st, out = getSampleStyleSheet(), io.BytesIO()
    P = lambda t, s="BodyText": Paragraph(escape(str(t)), st[s])
    def box(rows, fill, widths):
        return Table(rows, colWidths=widths, style=[("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(fill)),
            ("GRID", (0, 0), (-1, -1), .5, colors.HexColor("#c5cdc8")), ("VALIGN", (0, 0), (-1, -1), "TOP")])
    info = [("Report", f"{r['ref']} (record {r['id']})"), ("Worker", r["worker"]), ("Occupation", r.get("job", "")),
            ("Task", r["task"]), ("Submitted", r["at"]), ("Decision", r["status"])]
    story = [P("XENITH - FieldGuard AI", "Title"), box([[P(a, "Heading4"), P(b)] for a, b in info], "#f3f5f0", [100, 351]), Spacer(1, 12)]
    for i in r["items"]:
        fill = "#dcefe4" if i["status"] == "Completed" else "#fbeeb8"
        story += [box([[P(i["item"], "Heading3"), P(i["status"], "Heading4")]], fill, [300, 151]),
                  P(f"Worker note: {i.get('note') or 'none'}"), P("Issues: " + ("; ".join(i.get("issues", [])) or "none"))]
        if i.get("finding"):
            story.append(P(f"AI finding (not expert confirmed): {i['finding']}. {i.get('explanation', '')} Confidence: {i.get('confidence', 'not given')}. Next: {i.get('action', '')}"))
        for url in i.get("images", []):
            if url: story.append(Image(io.BytesIO(base64.b64decode(url.split(",", 1)[1])), 220, 165, kind="proportional"))
        story.append(Spacer(1, 10))
    story.append(P("Audit history and expert comments", "Heading2"))
    story += [P(f"{at} {who}: {action}. {note}") for who, action, note, at in r["audit"]]
    story.append(P("Documentation record only. Not a safety certification."))
    SimpleDocTemplate(out, title=r["ref"]).build(story)
    return out.getvalue()

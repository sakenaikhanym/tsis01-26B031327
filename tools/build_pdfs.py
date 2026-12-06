"""Builds submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown/CSV sources."""
import csv, re, os, glob
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image, Preformatted, KeepTogether
FD="/usr/share/fonts/truetype/dejavu/"
for n,f in [("DV","DejaVuSans.ttf"),("DV-B","DejaVuSans-Bold.ttf"),("DV-I","DejaVuSans-Oblique.ttf"),("DVM","DejaVuSansMono.ttf")]:
    pdfmetrics.registerFont(TTFont(n,FD+f))
pdfmetrics.registerFontFamily("DV",normal="DV",bold="DV-B",italic="DV-I",boldItalic="DV-B")
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ROSE=colors.HexColor("#A63D5F"); SOFT=colors.HexColor("#FBE3EA")
S={ "body":ParagraphStyle("b",fontName="DV",fontSize=9,leading=13,spaceAfter=4),
    "h1":ParagraphStyle("h1",fontName="DV-B",fontSize=16,leading=20,textColor=ROSE,spaceBefore=6,spaceAfter=8),
    "h2":ParagraphStyle("h2",fontName="DV-B",fontSize=12,leading=16,textColor=ROSE,spaceBefore=8,spaceAfter=4),
    "h3":ParagraphStyle("h3",fontName="DV-B",fontSize=10,leading=14,spaceBefore=6,spaceAfter=3),
    "li":ParagraphStyle("li",fontName="DV",fontSize=9,leading=13,leftIndent=12,bulletIndent=2,spaceAfter=2),
    "cell":ParagraphStyle("c",fontName="DV",fontSize=7,leading=9),
    "cellh":ParagraphStyle("ch",fontName="DV-B",fontSize=7,leading=9,textColor=colors.white),
    "title":ParagraphStyle("t",fontName="DV-B",fontSize=24,leading=30,textColor=ROSE,spaceAfter=10),
    "mono":ParagraphStyle("m",fontName="DVM",fontSize=7,leading=9)}
def inline(t):
    t=escape(t)
    t=re.sub(r"\*\*(.+?)\*\*",r"<b>\1</b>",t)
    t=re.sub(r"`(.+?)`",r"<font name='DVM' size='8'>\1</font>",t)
    return t
def table(rows,widths=None):
    data=[[Paragraph(escape(str(c)),S["cellh"] if i==0 else S["cell"]) for c in r] for i,r in enumerate(rows)]
    W=A4[0]-36*mm
    if widths: tot=sum(widths); widths=[W*w/tot for w in widths]
    t=Table(data,colWidths=widths,repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),ROSE),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#d9a8ba")),
        ("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,SOFT]),
        ("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),("TOPPADDING",(0,0),(-1,-1),2),("BOTTOMPADDING",(0,0),(-1,-1),2)]))
    return t
def md(path,skip_front=True,shift=0):
    out=[]; lines=open(path,encoding="utf-8").read().split("\n")
    if skip_front and lines and lines[0]=="---":
        end=lines.index("---",1); lines=lines[end+1:]
    i=0
    while i<len(lines):
        L=lines[i]
        if L.startswith("```"):
            j=i+1; blk=[]
            while j<len(lines) and not lines[j].startswith("```"): blk.append(lines[j]); j+=1
            out.append(Preformatted("\n".join(blk),S["mono"])); i=j+1; continue
        if L.startswith("|"):
            blk=[]
            while i<len(lines) and lines[i].startswith("|"): blk.append(lines[i]); i+=1
            rows=[[c.strip() for c in b.strip().strip("|").split("|")] for b in blk if not re.match(r"^\|\s*-",b)]
            out.append(table(rows)); out.append(Spacer(1,4)); continue
        m=re.match(r"^(#{1,3}) (.*)",L)
        if m:
            lvl=min(len(m.group(1))+shift,3); out.append(Paragraph(inline(m.group(2)),S["h%d"%lvl]))
        elif re.match(r"^\s*(-|\d+\.) ",L):
            txt=re.sub(r"^\s*(-|\d+\.) ","",L); out.append(Paragraph(inline(txt),S["li"],bulletText="•"))
        elif L.strip(): out.append(Paragraph(inline(L),S["body"]))
        i+=1
    return out
def footer(c,d):
    c.saveState(); c.setFont("DV",7); c.setFillColor(colors.grey)
    c.drawString(18*mm,10*mm,"TSIS #01 | Aikhanym Saken | 26B031327"); c.drawRightString(A4[0]-18*mm,10*mm,"Page %d"%d.page); c.restoreState()
def build(path,story):
    SimpleDocTemplate(path,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=16*mm,bottomMargin=18*mm,
        title=os.path.basename(path),author="Aikhanym Saken").build(story,onFirstPage=footer,onLaterPages=footer)
def csvtable(p,cols=None,widths=None):
    rows=list(csv.reader(open(p,encoding="utf-8")))
    if cols: idx=[rows[0].index(c) for c in cols]; rows=[[r[i] for i in idx] for r in rows]
    return table(rows,widths)

# ---------------- 01_Report ----------------
st=[Paragraph("TSIS #01 Report",S["title"]),
    Paragraph("Vibe-coded trilingual personal website (Kazakh, Russian, English)",S["h2"]),
    Paragraph("Student: Aikhanym Saken, ID 26B031327, group Tue, 16 - 19",S["body"]),
    Paragraph("Course: CSCI2208 Software Engineering, KBTU",S["body"]),
    Paragraph("Website: https://26b031327.freedev.app",S["body"]),
    Paragraph("Repository: https://github.com/sakenaikhanym/tsis01-26B031327",S["body"]),
    Paragraph("Vibe-coding platform: Claude (claude.ai), model Claude Sonnet 5.5",S["body"]),
    Paragraph("Release tag: v1.0. Launch date: 2026-12-06.",S["body"]),
    Spacer(1,8),Paragraph("Contents",S["h2"])]
for t in ["1. Requirements","2. Content, privacy and ethics","3. Design and UML","4. Testing, security and quality","5. AI workflow and agentic review","6. Deployment and launch","7. Reflection","8. Supervision checkpoints"]:
    st.append(Paragraph(t,S["li"],bulletText="•"))
st.append(PageBreak())
st+=md("docs/01_requirements.md"); st.append(Paragraph("Requirements table (docs/requirements.csv)",S["h2"])); st.append(csvtable("docs/requirements.csv",widths=[1,0.7,1,7,1,0.8])); st.append(PageBreak())
st+=md("docs/02_content_privacy.md"); st.append(PageBreak())
st+=md("docs/03_design.md")
for f,t in [("usecase.mmd","Use-case diagram (Mermaid source)"),("sequence_language.mmd","Sequence diagram, language switch (Mermaid source)"),("components.mmd","Component diagram (Mermaid source)"),("sitemap.mmd","Sitemap (Mermaid source)")]:
    st.append(KeepTogether([Paragraph(t,S["h3"]),Preformatted(open("docs/diagrams/"+f,encoding="utf-8").read(),S["mono"])]))
st.append(Paragraph("Wireframes (docs/diagrams/wireframes.md)",S["h3"])); st+=md("docs/diagrams/wireframes.md",shift=1); st.append(PageBreak())
st+=md("docs/04_testing.md"); st.append(Paragraph("Traceability: acceptance criteria to tests (docs/tests.csv)",S["h2"]))
st.append(csvtable("docs/tests.csv",cols=["test_id","ac_id","category","expected","actual","result","evidence"],widths=[0.7,0.7,1,2.2,3,0.7,2])); st.append(PageBreak())
st+=md("docs/05_ai_review.md"); st.append(PageBreak())
st+=md("docs/06_deployment.md")
for im,cap in [("deploy_desktop_kk.png","Desktop, Kazakh"),("deploy_desktop_en.png","Desktop, English"),("deploy_desktop_ru_education.png","Desktop, Russian, education"),("deploy_mobile_ru.png","iPhone, Russian"),("github_two_commits.png","GitHub repository"),("infinityfree_htdocs.png","InfinityFree htdocs")]:
    p="docs/evidence/"+im; from PIL import Image as PI
    w,h=PI.open(p).size; W=120*mm if h/w<1.5 else 45*mm; st.append(KeepTogether([Paragraph(cap,S["h3"]),Image(p,width=W,height=W*h/w)]))
st.append(PageBreak()); st+=md("docs/07_reflection.md"); st+=md("docs/08_checkpoints.md")
build("submission/01_Report.pdf",st)

# ---------------- 03_AI_Evidence ----------------
ex=sorted(glob.glob("ai/exchange-*.md"))
st=[Paragraph("TSIS #01 AI Evidence",S["title"]),
    Paragraph("Aikhanym Saken, 26B031327. Tool: Claude (claude.ai), model Claude Sonnet 5.5. Date: 2026-12-06.",S["body"]),
    Paragraph("Overview",S["h2"])]
rows=[["#","Stage","Short description"]]
for p in ex:
    t=open(p,encoding="utf-8").read(); stage=re.search(r"stage: (\w+)",t).group(1); num=re.search(r"id: (\d+)",t).group(1)
    summ=re.search(r"## Prompt summary\n(.+)",t).group(1); rows.append([num,stage,summ])
st.append(table(rows,[0.4,1.3,7]))
st.append(Paragraph("Evaluation",S["h2"]))
for t in ["All six exchanges are real parts of one conversation held on 2026-12-06; nothing was invented afterwards.",
          "Useful: planning, first version of the site and documents, the contrast review, the quick diagnosis of the cache problem.",
          "Needed correction: the assistant read the deadline as 'tomorrow'; the first design did not match what I wanted and was redone twice; the first menu fix did not work and was corrected.",
          "The platform field was first given as Bolt.new by mistake; it was corrected to Claude because the site was built in Claude.",
          "I checked the results myself on the deployed site on a Mac and an iPhone, and the assistant measured the results in a scripted browser."]:
    st.append(Paragraph(inline(t),S["li"],bulletText="•"))
st.append(Paragraph("Initial prompt and first output",S["h2"])); st+=md("docs/evidence/initial_prompt.md",shift=1); st+=md("docs/evidence/first_output.md",shift=1)
for p in ex:
    st.append(PageBreak()); t=open(p,encoding="utf-8").read(); num=re.search(r"id: (\d+)",t).group(1); stage=re.search(r"stage: (\w+)",t).group(1)
    st.append(Paragraph(f"Exchange {num}: {stage}",S["h1"])); st+=md(p,shift=1)
build("submission/03_AI_Evidence.pdf",st)
print("pdfs built")

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from pathlib import Path
import sys
p=Path(sys.argv[1]); d=Document(p); styles={s.name:s for s in d.styles}
sec=d.sections[0];sec.top_margin=Inches(.77);sec.bottom_margin=Inches(.77);sec.left_margin=Inches(.84);sec.right_margin=Inches(.84);sec.page_width=Inches(8.5);sec.page_height=Inches(11)
for name in ['Normal','Body Text','First Paragraph','Compact','Caption']:
 if name not in styles: continue
 s=styles[name];s.font.name='Liberation Sans';s.font.size=Pt(10.5 if name!='Caption' else 9);s.font.color.rgb=RGBColor.from_string('27272B');s.paragraph_format.space_after=Pt(6);s.paragraph_format.line_spacing=1.13;s.paragraph_format.widow_control=True
for name,sz,color in [('Title',33,'18181D'),('Subtitle',19,'A42F40'),('Heading 1',19,'A42F40'),('Heading 2',13,'292A30')]:
 s=styles[name];s.font.name='Liberation Sans';s.font.size=Pt(sz);s.font.color.rgb=RGBColor.from_string(color);s.font.bold=True;s.paragraph_format.keep_with_next=True;s.paragraph_format.space_before=Pt(14 if 'Heading' in name else 0);s.paragraph_format.space_after=Pt(6)
for name in ['Author','Date']:
 if name in styles:
  s=styles[name];s.font.name='Liberation Sans';s.font.size=Pt(11);s.font.color.rgb=RGBColor.from_string('55555B')
for pp in d.paragraphs:
 if pp._p.xpath('.//w:drawing'):
  pp.alignment=WD_ALIGN_PARAGRAPH.CENTER;pp.paragraph_format.keep_with_next=True;pp.paragraph_format.space_before=Pt(5);pp.paragraph_format.space_after=Pt(3)
 if pp.text.startswith('Figure ') or pp.text.startswith('Table '):
  pp.paragraph_format.space_after=Pt(8)
  for run in pp.runs:run.font.size=Pt(9);run.font.color.rgb=RGBColor.from_string('52525B')
for table in d.tables:
 table.autofit=True
 for ri,row in enumerate(table.rows):
  if ri==0:
   pr=row._tr.get_or_add_trPr();el=OxmlElement('w:tblHeader');pr.append(el)
  pr=row._tr.get_or_add_trPr();pr.append(OxmlElement('w:cantSplit'))
  for cell in row.cells:
   if ri==0 or ri%2==0:
    tcPr=cell._tc.get_or_add_tcPr();sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'303038' if ri==0 else 'F1EFED');tcPr.append(sh)
   for pp in cell.paragraphs:
    pp.paragraph_format.space_after=Pt(3);pp.paragraph_format.space_before=Pt(3);pp.paragraph_format.line_spacing=1.05
    for rr in pp.runs:
     rr.font.name='Liberation Sans';rr.font.size=Pt(9)
     if ri==0:rr.font.bold=True;rr.font.color.rgb=RGBColor.from_string('FFFFFF')
inrefs=False
for pp in d.paragraphs:
 if pp.text=='References':
  inrefs=True;pp.paragraph_format.page_break_before=True;continue
 if inrefs:
  pp.paragraph_format.left_indent=Inches(.25);pp.paragraph_format.first_line_indent=Inches(-.25);pp.paragraph_format.space_after=Pt(7)
h=sec.header.paragraphs[0];h.text='THE ARCHITECTURE OF FEELING  /  RESEARCH MANUSCRIPT';h.alignment=WD_ALIGN_PARAGRAPH.RIGHT
for run in h.runs:run.font.name='Liberation Sans';run.font.size=Pt(8);run.font.color.rgb=RGBColor.from_string('77777F')
f=sec.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.RIGHT
run=f.add_run('CHRISTOPHER HAYES  ·  AUTHOR REVIEW  /  ');run.font.name='Liberation Sans';run.font.size=Pt(8);run.font.color.rgb=RGBColor.from_string('77777F')
fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');f._p.append(fld)
d.core_properties.author='Christopher Hayes';d.core_properties.title='The Architecture of Feeling: What data reveals about Depeche Mode — and what it cannot';d.save(p)

from docx import Document
from docx.shared import Pt

lines = []
with open('docs/STUDY_CHECKLIST.md', 'r', encoding='utf-8') as f:
    lines = f.read().splitlines()

doc = Document()
para_style = doc.styles['Normal'].font
para_style.name = 'Calibri'
para_style.size = Pt(11)

for line in lines:
    if line.startswith('# '):
        doc.add_heading(line[2:].strip(), level=0)
    elif line.startswith('## '):
        doc.add_heading(line[3:].strip(), level=2)
    elif line.startswith('- [ ]'):
        # checkbox style
        p = doc.add_paragraph()
        run = p.add_run('☐ ' + line[5:].strip())
        run.font.size = Pt(11)
    elif line.startswith('- [x]'):
        p = doc.add_paragraph()
        run = p.add_run('☑ ' + line[5:].strip())
        run.font.size = Pt(11)
    elif line.startswith('- '):
        p = doc.add_paragraph()
        run = p.add_run('• ' + line[2:].strip())
        run.font.size = Pt(11)
    elif line.strip() == '---':
        doc.add_paragraph('')
    else:
        p = doc.add_paragraph()
        run = p.add_run(line)
        run.font.size = Pt(11)

output = 'study_checklist.docx'
doc.save(output)
print('Archivo creado:', output)

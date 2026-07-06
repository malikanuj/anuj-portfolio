from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors

output_path = 'assets/resume.pdf'

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='SectionTitle', fontSize=14, leading=18, spaceAfter=8, textColor=colors.HexColor('#5d7cff'), fontName='Helvetica-Bold'))
styles.add(ParagraphStyle(name='Body', fontSize=10.5, leading=14, textColor=colors.HexColor('#202124'), fontName='Helvetica'))
styles.add(ParagraphStyle(name='Heading', fontSize=20, leading=24, textColor=colors.HexColor('#0b1340'), alignment=TA_CENTER, fontName='Helvetica-Bold'))
styles.add(ParagraphStyle(name='SubHeading', fontSize=12, leading=14, spaceAfter=6, textColor=colors.HexColor('#0b1340'), fontName='Helvetica-Bold'))

story = []

story.append(Paragraph('Anuj Malik', styles['Heading']))
story.append(Paragraph('Full Stack Developer | React Developer | C++ Programmer', styles['Body']))
story.append(Spacer(1, 12))

contact_data = [
    ['Email:', 'malikanuj0151@gmail.com'],
    ['Phone:', '+91 9991610151'],
    ['Location:', 'Jind, Haryana, India'],
    ['LinkedIn:', 'linkedin.com/in/anuj-malik-5b3b0b299/'],
    ['GitHub:', 'github.com/malikanuj'],
    ['LeetCode:', 'leetcode.com/u/E4EkbQf4uh/'],
]

contact_table = Table(contact_data, hAlign='LEFT', colWidths=[80, 380])
contact_table.setStyle(TableStyle([
    ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('TEXTCOLOR', (0, 0), (-1, -1), colors.HexColor('#1f2937')),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
]))
story.append(contact_table)
story.append(Spacer(1, 14))

story.append(Paragraph('Summary', styles['SectionTitle']))
summary_text = ('Computer Science Engineering student at Lovely Professional University with a passion for Full Stack Development, Data Structures & Algorithms, and modern web technologies. ' 
                'Experienced in building responsive web applications, learning new technologies, and solving coding challenges. Currently seeking software development internship opportunities.')
story.append(Paragraph(summary_text, styles['Body']))
story.append(Spacer(1, 12))

story.append(Paragraph('Skills', styles['SectionTitle']))
skills_text = ('C++, Java, C, HTML5, CSS3, JavaScript, React.js, Node.js, Express.js, MySQL, MongoDB, Git, GitHub, VS Code, Postman, DBMS / SQL')
story.append(Paragraph(skills_text, styles['Body']))
story.append(Spacer(1, 12))

story.append(Paragraph('Projects', styles['SectionTitle']))
project1 = ('<b>Resume Builder</b> — A Resume Builder application that allows users to create professional resumes with dynamic forms, live preview and PDF download. Tech: HTML, CSS, JavaScript, React, Node.js.')
project2 = ('<b>Volunteer Registration Hub</b> — A Volunteer Registration and Event Management System for event onboarding and volunteer coordination. Tech: React, Node.js, Express, MySQL.')
story.append(Paragraph(project1, styles['Body']))
story.append(Spacer(1, 6))
story.append(Paragraph(project2, styles['Body']))
story.append(Spacer(1, 12))

story.append(Paragraph('Experience & Training', styles['SectionTitle']))
training_text = ('Completed an intensive Data Structures and Algorithms course at Cipher Schools (Jan 2026 – May 2026), mastering arrays, linked lists, stacks, queues, trees, graphs, searching, sorting, recursion, algorithm design and complexity analysis using C++.')
story.append(Paragraph(training_text, styles['Body']))
story.append(Spacer(1, 12))

story.append(Paragraph('Achievements', styles['SectionTitle']))
achievement_text = ('150+ LeetCode problems solved and participated in the Code Off Duty Web Hackathon organized by Coding Wise in March 2024.')
story.append(Paragraph(achievement_text, styles['Body']))
story.append(Spacer(1, 12))

story.append(Paragraph('Education', styles['SectionTitle']))
edu1 = ('<b>Lovely Professional University</b> — B.Tech in Computer Science Engineering | CGPA: 6.67')
edu2 = ('<b>Class 12</b> — Senior Secondary Education. View marksheet: https://drive.google.com/file/d/16yfsrwa6S13Na8BKq8Mub5JWg8VkPNJA/view?usp=sharing')
edu3 = ('<b>Class 10</b> — Secondary Education. View marksheet: https://drive.google.com/file/d/16yfsrwa6S13Na8BKq8Mub5JWg8VkPNJA/view?usp=sharing')
story.append(Paragraph(edu1, styles['Body']))
story.append(Spacer(1, 4))
story.append(Paragraph(edu2, styles['Body']))
story.append(Spacer(1, 4))
story.append(Paragraph(edu3, styles['Body']))

PDF = SimpleDocTemplate(output_path, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
PDF.build(story)
print('Generated', output_path)

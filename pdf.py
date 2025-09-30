import PyPDF2

pdf = open('example.pdf', 'rb')
reader = PyPDF2.PdfReader(pdf)
page = reader.get_page(0)
text = page.extract_text()
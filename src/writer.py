from docx import Document


class DocWriter:

    def save(self, text, path):

        doc = Document()

        for line in text.split("\n"):
            doc.add_paragraph(line)

        doc.save(path)
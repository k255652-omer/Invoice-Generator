from docxtpl import DocxTemplate

doc = DocxTemplate("Invoice.docx")
invoice_list = [[2, "Pen", 0.5, 1],
                [1, "Notebook", 2.5, 2],
                [3, "Eraser", 0.25, 3]]

doc.render({"name":"Omer", 
            "phone": "12345-67890", 
            "invoice_list": invoice_list,
            "subtotal": 6,
            "salestax": "10%",
            "total": 6.6})

doc.save("generated_invoice.docx")
import PyPDF2

file_path="/home/mohan/Documents/pythoncodeInterview.pdf"

with open(file_path,"rb")as file:
    pdf_reader=PyPDF2.PdfReader(file)
    num=1
    for page in (pdf_reader.pages):
        progerss= int((num / len(pdf_reader.pages)) * 100)
        print(page.extract_text())
        print(f'{"=="*10} {num}/{len(pdf_reader.pages)}{"=="*10}')
        print(f'{"=="* progerss}')
        num+=1


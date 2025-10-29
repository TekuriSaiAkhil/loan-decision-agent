from langchain_community.document_loaders import PyPDFLoader


def read_pdf(file_name):    # Load the PDF file
    loader = PyPDFLoader(file_name)
    documents = loader.load()
    return documents



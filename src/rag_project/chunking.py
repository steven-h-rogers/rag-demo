from langchain_text_splitters import RecursiveCharacterTextSplitter


text_splitter = RecursiveCharacterTextSplitter(separators=[r"\n(?=\d+\..+)",
                                                           r"\n\n",
                                                           r"\n",
                                                           " ",
                                                           ""], 
                                                chunk_size=700,
                                                chunk_overlap=100,
                                                is_separator_regex=True
                                                )

with open("documents/beatles.txt", "r", encoding="utf-8") as document:
    document_text = document.read()

chunks = text_splitter.split_text(document_text)

print(chunks)


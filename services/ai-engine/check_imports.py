try:
    from langchain_text_splitters import RecursiveTextSplitter
    print("RecursiveTextSplitter found in langchain_text_splitters")
except ImportError:
    print("RecursiveTextSplitter NOT found in langchain_text_splitters")

try:
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    print("RecursiveCharacterTextSplitter found in langchain_text_splitters")
except ImportError:
    print("RecursiveCharacterTextSplitter NOT found in langchain_text_splitters")

try:
    from langchain.text_splitter import RecursiveTextSplitter
    print("RecursiveTextSplitter found in langchain.text_splitter")
except ImportError:
    print("RecursiveTextSplitter NOT found in langchain.text_splitter")

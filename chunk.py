# chunk.py
import chromadb
from google import genai
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re


def read_data() -> str:
    # 确保文件路径存在
    with open("./static/source1.md", "r", encoding="utf-8") as f:
        return f.read()

def get_chunks() -> list[str]:
    content = read_data()
    
    sections = re.split(r'(?m)(?=^#)', content)    
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )
    
    result = []
    
    for sec in sections:
        sec = sec.strip()
        if not sec:
            continue
            
        lines = sec.splitlines()
        header = ""
        body = sec

        if lines and lines[0].startswith("#"):
            header = lines[0]
            body = "\n".join(lines[1:]).strip()
        
        if not body:
            result.append(header)
            continue

        sub_chunks = splitter.split_text(body)
        
        for sub in sub_chunks:
            if header:
                result.append(f"{header}\n{sub}")
            else:
                result.append(sub)

    return result

if __name__ == '__main__':
    chunks = get_chunks()
    out_put_file="./static/chunks.txt"
    with open(out_put_file, "w", encoding="utf-8") as f:
        for i, c in enumerate(chunks):
            f.write(f"--- Chunk {i} ---\n")
            f.write(c)
            f.write("\n\n")
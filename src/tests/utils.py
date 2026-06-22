from pathlib import Path


def load_text_files(folder_path):
    docs = []

    for file in Path(folder_path).glob("*.txt"):

        text = file.read_text(
            encoding="utf-8"
        )

        docs.append(
            {
                "source": file.name,
                "text": text
            }
        )

    return docs

def chunk_text(
    text,
    chunk_size,
    overlap
):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunks.append(
            text[start:end]
        )

        start += (
            chunk_size - overlap
        )

    return chunks
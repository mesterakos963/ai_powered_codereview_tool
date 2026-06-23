from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class KnowledgeDocument:
    source: str
    title: str
    content: str


class KnowledgeLoader:
    def __init__(self, knowledge_base_path: Path | str = "knowledge_base"):
        self.knowledge_base_path = Path(knowledge_base_path)

    def load_documents(self) -> list[KnowledgeDocument]:
        documents: list[KnowledgeDocument] = []

        for path in sorted(self.knowledge_base_path.glob("*.md")):
            documents.extend(self._load_markdown_file(path))

        return documents

    def _load_markdown_file(self, path: Path) -> list[KnowledgeDocument]:
        content = path.read_text(encoding="utf-8")
        chunks = self._split_markdown_by_heading(content)

        return [
            KnowledgeDocument(
                source=str(path),
                title=title,
                content=chunk,
            )
            for title, chunk in chunks
        ]

    def _split_markdown_by_heading(self, content: str) -> list[tuple[str, str]]:
        chunks: list[tuple[str, str]] = []
        current_title: str | None = None
        current_lines: list[str] = []

        for line in content.splitlines():
            if line.startswith("#"):
                if current_title is not None and current_lines:
                    chunks.append(
                        (current_title, "\n".join(current_lines).strip())
                    )

                current_title = line.lstrip("#").strip()
                current_lines = [line]
            elif current_title is not None:
                current_lines.append(line)

        if current_title is not None and current_lines:
            chunks.append((current_title, "\n".join(current_lines).strip()))

        return chunks

import re

from app.knowledge.loader import KnowledgeDocument, KnowledgeLoader

TOKEN_PATTERN = re.compile(r"[a-zA-Z][a-zA-Z0-9_]+")


class KnowledgeRetriever:
    def __init__(self, loader: KnowledgeLoader | None = None):
        self.loader = loader or KnowledgeLoader()

    def retrieve(self, query: str, limit: int = 3) -> list[KnowledgeDocument]:
        query_tokens = self._tokenize(query)
        if not query_tokens:
            return []

        scored_documents: list[tuple[int, KnowledgeDocument]] = []

        for document in self.loader.load_documents():
            document_tokens = self._tokenize(f"{document.title}\n{document.content}")
            score = len(query_tokens & document_tokens)

            if score > 0:
                scored_documents.append((score, document))

        scored_documents.sort(
            key=lambda scored_document: (
                -scored_document[0],
                scored_document[1].source,
                scored_document[1].title,
            )
        )

        return [document for _, document in scored_documents[:limit]]

    def _tokenize(self, text: str) -> set[str]:
        return {token.lower() for token in TOKEN_PATTERN.findall(text)}

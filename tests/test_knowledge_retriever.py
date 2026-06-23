from app.knowledge import KnowledgeDocument, KnowledgeRetriever


class FakeKnowledgeLoader:
    def __init__(self, documents: list[KnowledgeDocument]):
        self.documents = documents

    def load_documents(self) -> list[KnowledgeDocument]:
        return self.documents


def test_knowledge_retriever_returns_matching_documents_by_score() -> None:
    compose_document = KnowledgeDocument(
        source="compose.md",
        title="Jetpack Compose",
        content="Use remember for local UI state during recomposition.",
    )
    coroutine_document = KnowledgeDocument(
        source="coroutines.md",
        title="Kotlin Coroutines",
        content="Avoid GlobalScope and prefer lifecycle-aware scopes.",
    )
    retriever = KnowledgeRetriever(
        loader=FakeKnowledgeLoader([coroutine_document, compose_document])
    )

    results = retriever.retrieve("Compose state remember recomposition", limit=2)

    assert results == [compose_document]


def test_knowledge_retriever_respects_limit() -> None:
    documents = [
        KnowledgeDocument(
            source=f"document-{index}.md",
            title="Compose",
            content="Compose state",
        )
        for index in range(3)
    ]
    retriever = KnowledgeRetriever(loader=FakeKnowledgeLoader(documents))

    results = retriever.retrieve("Compose state", limit=2)

    assert len(results) == 2


def test_knowledge_retriever_returns_empty_list_without_query_tokens() -> None:
    retriever = KnowledgeRetriever(loader=FakeKnowledgeLoader([]))

    assert retriever.retrieve("123 !!") == []


def test_knowledge_retriever_returns_empty_list_without_matches() -> None:
    retriever = KnowledgeRetriever(
        loader=FakeKnowledgeLoader(
            [
                KnowledgeDocument(
                    source="compose.md",
                    title="Compose",
                    content="remember state",
                )
            ]
        )
    )

    assert retriever.retrieve("database migration") == []

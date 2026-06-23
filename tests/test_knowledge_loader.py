from pathlib import Path

from app.knowledge import KnowledgeDocument, KnowledgeLoader


def test_knowledge_loader_loads_markdown_documents() -> None:
    loader = KnowledgeLoader()

    documents = loader.load_documents()

    assert documents
    assert all(isinstance(document, KnowledgeDocument) for document in documents)
    assert all(document.source.endswith(".md") for document in documents)
    assert all(document.title for document in documents)
    assert all(document.content for document in documents)


def test_knowledge_loader_splits_markdown_by_headings(tmp_path: Path) -> None:
    knowledge_base_path = tmp_path / "knowledge_base"
    knowledge_base_path.mkdir()
    document_path = knowledge_base_path / "sample.md"
    document_path.write_text(
        "# Sample\n\nIntro text.\n\n## Details\n\nDetail text.",
        encoding="utf-8",
    )
    loader = KnowledgeLoader(knowledge_base_path=knowledge_base_path)

    documents = loader.load_documents()

    assert documents == [
        KnowledgeDocument(
            source=str(document_path),
            title="Sample",
            content="# Sample\n\nIntro text.",
        ),
        KnowledgeDocument(
            source=str(document_path),
            title="Details",
            content="## Details\n\nDetail text.",
        ),
    ]


def test_knowledge_loader_returns_empty_list_for_empty_directory(
    tmp_path: Path,
) -> None:
    loader = KnowledgeLoader(knowledge_base_path=tmp_path)

    assert loader.load_documents() == []

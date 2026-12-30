import sys
from pathlib import Path
from src.document_search_agent.config.config import Config
from src.document_search_agent.document_ingestion.document_processor import (
    DocumentProcessor,
)
from src.document_search_agent.graph_builder.graph_builder import GraphBuilder
from src.document_search_agent.Vectorstrore.vectorstore import VectorStore

sys.path.append(str(Path(__file__).parent))


class AgenticRag:
    def __init__(self, urls=None):
        print("🚀 Initializing Agentic RAG System...")
        self.urls = urls or Config.DEFAULT_URLS
        self.llm = Config.get_llm()
        self.doc_processor = DocumentProcessor(
            chunk_size=Config.CHUNK_SIZE, chunk_overlap=Config.CHUNK_OVERLAP
        )
        self.vectorstore = VectorStore()
        self._setup_vectorstore()
        self.graph_builder = GraphBuilder(
            retriever=self.vectorstore.get_retriever(), llm=self.llm
        )
        self.graph_builder.build()
        print("✅ System initialized successfully!\n")

    def _setup_vectorstore(self):
        print(f"📄 Processing {len(self.urls)} URLs...")
        documents = self.doc_processor.process_urls(self.urls)
        print(f"📊 Created {len(documents)} document chunks")

        print("🔍 Creating vector store...")
        self.vectorstore.create_vectorstore(documents)

    def ask(self, question: str) -> str:
        """
        Ask a question to the RAG system

        Args:
            question: User question

        Returns:
            Generated answer
        """
        print(f"❓ Question: {question}\n")
        print("🤔 Processing...")

        result = self.graph_builder.run(question)
        answer = result["answer"]

        print(f"✅ Answer: {answer}\n")
        return answer

    def interactive_mode(self):
        """Run in interactive mode"""
        print("💬 Interactive Mode - Type 'quit' to exit\n")

        while True:
            question = input("Enter your question: ").strip()

            if question.lower() in ["quit", "exit", "q"]:
                print("👋 Goodbye!")
                break

            if question:
                self.ask(question)
                print("-" * 80 + "\n")


def main():
    urls_file = Path("data/urls.txt")
    urls = None
    if urls_file.exists():
        with open(urls_file, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
    rag = AgenticRag(urls=urls)
    example_questions = [
        "What is the concept of agent loop in autonomous agents?",
        "What are the key components of LLM-powered agents?",
        "Explain the concept of diffusion models for video generation.",
    ]
    print("=" * 80)
    print("📝 Running example questions:")
    print("=" * 80 + "\n")
    for question in example_questions:
        rag.ask(question)
        print("=" * 80 + "\n")
    print("\n" + "=" * 80)
    user_input = input("Would you like to enter interactive mode? (y/n): ")
    if user_input.lower() == "y":
        rag.interactive_mode()


if __name__ == "__main__":
    main()

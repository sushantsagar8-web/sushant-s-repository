"""
AI Content Processing Pipeline for LawShots India

This module handles the automated processing of legal content:
- Summarization
- Classification
- Translation
- Keyword extraction
- Content validation
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum
import logging

logger = logging.getLogger(__name__)


class ContentType(Enum):
    JUDGMENT = "judgment"
    ORDER = "order"
    NEWS = "news"
    LEGISLATION = "legislation"
    GAZETTE = "gazette"
    PRESS_RELEASE = "press_release"


class ContentStatus(Enum):
    DRAFT = "draft"
    PENDING_REVIEW = "pending_review"
    PUBLISHED = "published"
    ARCHIVED = "archived"
    FLAGGED = "flagged"


@dataclass
class ProcessedContent:
    """Represents processed legal content"""
    id: str
    original_text: str
    title: str
    summary_30: str
    summary_60: str
    summary_120: str
    category: str
    court: str
    source: str
    source_url: str
    tags: List[str]
    keywords: List[str]
    language: str = "en"
    hindi_title: Optional[str] = None
    hindi_summary: Optional[str] = None
    content_type: ContentType = ContentType.NEWS
    status: ContentStatus = ContentStatus.DRAFT
    is_landmark: bool = False
    is_breaking: bool = False
    confidence_score: float = 0.0
    metadata: Dict[str, Any] = None


class BaseProcessor(ABC):
    """Base class for all content processors"""
    
    @abstractmethod
    async def process(self, content: str, metadata: Dict[str, Any]) -> ProcessedContent:
        """Process raw content and return structured data"""
        pass
    
    @abstractmethod
    async def validate(self, content: ProcessedContent) -> bool:
        """Validate processed content for accuracy"""
        pass


class SummarizerProcessor(BaseProcessor):
    """
    AI-powered legal text summarizer
    Uses transformer models optimized for legal text
    """
    
    def __init__(self, model_name: str = "Qwen/Qwen-7B"):
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
        
    async def load_model(self):
        """Load the summarization model"""
        try:
            from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
            
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForSeq2SeqLM.from_pretrained(self.model_name)
            logger.info(f"Loaded model: {self.model_name}")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    async def process(self, content: str, metadata: Dict[str, Any]) -> ProcessedContent:
        """Generate summaries of different lengths"""
        if not self.model:
            await self.load_model()
        
        # Generate summaries
        summary_30 = await self._generate_summary(content, max_length=30)
        summary_60 = await self._generate_summary(content, max_length=60)
        summary_120 = await self._generate_summary(content, max_length=120)
        
        # Extract title
        title = await self._extract_title(content)
        
        return ProcessedContent(
            id=metadata.get("id", ""),
            original_text=content,
            title=title,
            summary_30=summary_30,
            summary_60=summary_60,
            summary_120=summary_120,
            category=metadata.get("category", "General"),
            court=metadata.get("court", "Unknown"),
            source=metadata.get("source", "Unknown"),
            source_url=metadata.get("source_url", ""),
            tags=[],
            keywords=[],
            metadata=metadata
        )
    
    async def _generate_summary(self, text: str, max_length: int) -> str:
        """Generate summary with specified length"""
        # Implementation using transformer model
        # For now, return placeholder
        return text[:max_length * 10] + "..." if len(text) > max_length * 10 else text
    
    async def _extract_title(self, text: str) -> str:
        """Extract or generate title from content"""
        # Simple heuristic: first sentence or line
        lines = text.split('\n')
        for line in lines:
            if line.strip() and len(line) < 200:
                return line.strip()
        return text[:100] + "..."
    
    async def validate(self, content: ProcessedContent) -> bool:
        """Validate summary quality"""
        # Check summary lengths
        if len(content.summary_30.split()) > 35:
            return False
        if len(content.summary_60.split()) > 70:
            return False
        if len(content.summary_120.split()) > 140:
            return False
        return True


class ClassifierProcessor(BaseProcessor):
    """
    Legal content classifier
    Categorizes content into legal domains
    """
    
    CATEGORIES = [
        "Supreme Court",
        "High Courts",
        "Constitutional Law",
        "Criminal Law",
        "Civil Law",
        "Corporate Law",
        "Taxation",
        "Arbitration",
        "Technology Law",
        "Data Privacy",
        "Environment Law",
        "International Law",
    ]
    
    def __init__(self):
        self.model = None
    
    async def process(self, content: str, metadata: Dict[str, Any]) -> ProcessedContent:
        """Classify content into categories"""
        category = await self._classify(content)
        court = await self._extract_court(content)
        content_type = await self._detect_content_type(content)
        
        return ProcessedContent(
            id=metadata.get("id", ""),
            original_text=content,
            title=metadata.get("title", ""),
            summary_30=metadata.get("summary_30", ""),
            summary_60=metadata.get("summary_60", ""),
            summary_120=metadata.get("summary_120", ""),
            category=category,
            court=court,
            source=metadata.get("source", ""),
            source_url=metadata.get("source_url", ""),
            tags=[],
            keywords=[],
            content_type=content_type,
            metadata=metadata
        )
    
    async def _classify(self, text: str) -> str:
        """Classify text into legal category"""
        # Simple keyword-based classification for now
        text_lower = text.lower()
        
        if any(word in text_lower for word in ["supreme court", "constitution bench"]):
            return "Supreme Court"
        elif any(word in text_lower for word in ["high court", "hc"]):
            return "High Courts"
        elif any(word in text_lower for word in ["constitutional", "constitution", "article "]):
            return "Constitutional Law"
        elif any(word in text_lower for word in ["criminal", "ipc", "crpc", "bail"]):
            return "Criminal Law"
        elif any(word in text_lower for word in ["civil", "cpc", "suit", "decree"]):
            return "Civil Law"
        elif any(word in text_lower for word in ["company", "corporate", "mca", "nclt"]):
            return "Corporate Law"
        elif any(word in text_lower for word in ["tax", "income tax", "gst", "cbd"]):
            return "Taxation"
        elif any(word in text_lower for word in ["arbitration", "mediation"]):
            return "Arbitration"
        elif any(word in text_lower for word in ["technology", "digital", "it act"]):
            return "Technology Law"
        elif any(word in text_lower for word in ["privacy", "data protection", "gdpr"]):
            return "Data Privacy"
        elif any(word in text_lower for word in ["environment", "pollution", "climate"]):
            return "Environment Law"
        else:
            return "General"
    
    async def _extract_court(self, text: str) -> str:
        """Extract court name from text"""
        # Simple pattern matching
        courts = {
            "supreme court": "Supreme Court of India",
            "delhi high court": "Delhi High Court",
            "bombay high court": "Bombay High Court",
            "madras high court": "Madras High Court",
            "kolkata high court": "Calcutta High Court",
            "karnataka high court": "Karnataka High Court",
        }
        
        text_lower = text.lower()
        for key, value in courts.items():
            if key in text_lower:
                return value
        
        return "Unknown Court"
    
    async def _detect_content_type(self, text: str) -> ContentType:
        """Detect type of legal content"""
        text_lower = text.lower()
        
        if any(word in text_lower for word in ["judgment", "judgement", "held"]):
            return ContentType.JUDGMENT
        elif "order" in text_lower:
            return ContentType.ORDER
        elif any(word in text_lower for word in ["act", "amendment", "bill", "passed"]):
            return ContentType.LEGISLATION
        elif "gazette" in text_lower:
            return ContentType.GAZETTE
        else:
            return ContentType.NEWS
    
    async def validate(self, content: ProcessedContent) -> bool:
        """Validate classification"""
        return content.category in self.CATEGORIES


class TranslatorProcessor(BaseProcessor):
    """
    English to Hindi translator for legal content
    """
    
    def __init__(self):
        self.model = None
    
    async def translate_to_hindi(self, text: str) -> str:
        """Translate English text to Hindi"""
        # Placeholder - would use actual translation model
        # Could use IndicTrans, AI4Bharat models, or Google Translate API
        return text  # Return original for now
    
    async def process(self, content: str, metadata: Dict[str, Any]) -> ProcessedContent:
        """Translate content to Hindi"""
        hindi_title = await self.translate_to_hindi(metadata.get("title", ""))
        hindi_summary = await self.translate_to_hindi(metadata.get("summary_60", ""))
        
        return ProcessedContent(
            id=metadata.get("id", ""),
            original_text=content,
            title=metadata.get("title", ""),
            summary_30=metadata.get("summary_30", ""),
            summary_60=metadata.get("summary_60", ""),
            summary_120=metadata.get("summary_120", ""),
            category=metadata.get("category", ""),
            court=metadata.get("court", ""),
            source=metadata.get("source", ""),
            source_url=metadata.get("source_url", ""),
            tags=metadata.get("tags", []),
            keywords=metadata.get("keywords", []),
            language="en",
            hindi_title=hindi_title,
            hindi_summary=hindi_summary,
            metadata=metadata
        )
    
    async def validate(self, content: ProcessedContent) -> bool:
        """Validate translation"""
        # Basic validation
        return content.hindi_title is not None


class KeywordExtractor(BaseProcessor):
    """
    Extract keywords and tags from legal content
    """
    
    async def extract_keywords(self, text: str, top_k: int = 10) -> List[str]:
        """Extract keywords from text"""
        # Using simple TF-IDF approach
        # Could use YAKE, RAKE, or transformer-based extraction
        words = text.lower().split()
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for'}
        
        word_freq = {}
        for word in words:
            if word not in stop_words and len(word) > 3:
                word_freq[word] = word_freq.get(word, 0) + 1
        
        sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
        return [word for word, freq in sorted_words[:top_k]]
    
    async def process(self, content: str, metadata: Dict[str, Any]) -> ProcessedContent:
        """Extract keywords and tags"""
        keywords = await self.extract_keywords(content)
        tags = await self._generate_tags(keywords, metadata)
        
        return ProcessedContent(
            id=metadata.get("id", ""),
            original_text=content,
            title=metadata.get("title", ""),
            summary_30=metadata.get("summary_30", ""),
            summary_60=metadata.get("summary_60", ""),
            summary_120=metadata.get("summary_120", ""),
            category=metadata.get("category", ""),
            court=metadata.get("court", ""),
            source=metadata.get("source", ""),
            source_url=metadata.get("source_url", ""),
            tags=tags,
            keywords=keywords,
            metadata=metadata
        )
    
    async def _generate_tags(self, keywords: List[str], metadata: Dict[str, Any]) -> List[str]:
        """Generate relevant tags"""
        tags = set(keywords[:5])
        
        # Add category tag
        if metadata.get("category"):
            tags.add(metadata["category"])
        
        # Add court tag
        if metadata.get("court"):
            tags.add(metadata["court"])
        
        return list(tags)
    
    async def validate(self, content: ProcessedContent) -> bool:
        """Validate keywords"""
        return len(content.keywords) > 0


class ContentPipeline:
    """
    Main pipeline orchestrating all processors
    """
    
    def __init__(self):
        self.summarizer = SummarizerProcessor()
        self.classifier = ClassifierProcessor()
        self.translator = TranslatorProcessor()
        self.keyword_extractor = KeywordExtractor()
    
    async def process_content(self, raw_content: str, metadata: Dict[str, Any]) -> ProcessedContent:
        """
        Run complete content processing pipeline
        
        Steps:
        1. Summarize
        2. Classify
        3. Extract keywords
        4. Translate to Hindi
        5. Validate
        """
        logger.info(f"Processing content from source: {metadata.get('source', 'Unknown')}")
        
        # Step 1: Summarization
        result = await self.summarizer.process(raw_content, metadata)
        
        # Step 2: Classification
        classified = await self.classifier.process(raw_content, {
            **metadata,
            "title": result.title,
            "summary_30": result.summary_30,
            "summary_60": result.summary_60,
            "summary_120": result.summary_120,
        })
        
        # Merge results
        result.category = classified.category
        result.court = classified.court
        result.content_type = classified.content_type
        
        # Step 3: Keyword extraction
        keyword_result = await self.keyword_extractor.process(raw_content, {
            **metadata,
            "title": result.title,
            "summary_30": result.summary_30,
            "summary_60": result.summary_60,
            "summary_120": result.summary_120,
            "category": result.category,
            "court": result.court,
        })
        
        result.tags = keyword_result.tags
        result.keywords = keyword_result.keywords
        
        # Step 4: Translation
        translated = await self.translator.process(raw_content, {
            **metadata,
            "title": result.title,
            "summary_30": result.summary_30,
            "summary_60": result.summary_60,
            "summary_120": result.summary_120,
            "category": result.category,
            "court": result.court,
            "tags": result.tags,
            "keywords": result.keywords,
        })
        
        result.hindi_title = translated.hindi_title
        result.hindi_summary = translated.hindi_summary
        
        # Step 5: Validation
        is_valid = await self.summarizer.validate(result)
        result.status = ContentStatus.PUBLISHED if is_valid else ContentStatus.PENDING_REVIEW
        
        # Calculate confidence score
        result.confidence_score = self._calculate_confidence(result)
        
        # Detect landmark and breaking
        result.is_landmark = self._detect_landmark(result)
        result.is_breaking = self._detect_breaking(result)
        
        logger.info(f"Content processed successfully: {result.id}")
        return result
    
    def _calculate_confidence(self, content: ProcessedContent) -> float:
        """Calculate confidence score for processed content"""
        score = 0.5  # Base score
        
        # Has all summaries
        if content.summary_30 and content.summary_60 and content.summary_120:
            score += 0.1
        
        # Has keywords
        if content.keywords and len(content.keywords) > 5:
            score += 0.1
        
        # Has Hindi translation
        if content.hindi_title:
            score += 0.1
        
        # Known source
        if content.source:
            score += 0.1
        
        # Known court
        if content.court != "Unknown Court":
            score += 0.1
        
        return min(score, 1.0)
    
    def _detect_landmark(self, content: ProcessedContent) -> bool:
        """Detect if content is a landmark judgment"""
        landmark_keywords = [
            "constitution bench",
            "landmark",
            "historic",
            "overruled",
            "precedent",
            "constitutional validity",
            "fundamental rights",
        ]
        
        text = f"{content.title} {content.summary_120}".lower()
        return any(keyword in text for keyword in landmark_keywords)
    
    def _detect_breaking(self, content: ProcessedContent) -> bool:
        """Detect if content is breaking news"""
        breaking_keywords = [
            "just in",
            "breaking",
            "latest",
            "today",
            "minutes ago",
        ]
        
        text = f"{content.title}".lower()
        return any(keyword in text for keyword in breaking_keywords)


# Example usage
async def main():
    """Example of using the content pipeline"""
    pipeline = ContentPipeline()
    
    sample_content = """
    Supreme Court of India
    Case: Vishal Sharma vs. Union of India
    The Supreme Court today delivered a landmark judgment on data privacy rights.
    The constitution bench held that privacy is a fundamental right under Article 21.
    This decision overrules previous judgments and sets a new precedent.
    """
    
    metadata = {
        "id": "test-001",
        "source": "Supreme Court of India",
        "source_url": "https://sci.gov.in/judgment/123",
        "published_at": "2024-01-15T10:30:00Z",
    }
    
    result = await pipeline.process_content(sample_content, metadata)
    
    print(f"Title: {result.title}")
    print(f"Category: {result.category}")
    print(f"Court: {result.court}")
    print(f"Summary (60 words): {result.summary_60}")
    print(f"Keywords: {result.keywords}")
    print(f"Is Landmark: {result.is_landmark}")
    print(f"Confidence: {result.confidence_score}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

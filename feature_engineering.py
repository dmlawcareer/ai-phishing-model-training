import math
import re
from collections import Counter
from urllib.parse import urlparse
import tldextract

# Pre-compile regex for performance
SPECIAL_CHAR_RE = re.compile(r'[^a-zA-Z0-9]')
SUSPICIOUS_KEYWORDS = ["login", "verify", "bank", "secure", "update", "free"]


def calculate_entropy(text: str) -> float:
    """Calculates the Shannon entropy of a given text string."""
    if not text:
        return 0.0
        
    total_len = len(text)
    counts = Counter(text)
    
    return -sum(
        (count / total_len) * math.log2(count / total_len) 
        for count in counts.values()
    )


def extract_features(url: str) -> dict:
    """Extracts lexical and structural features from a URL for phishing detection."""
    parsed = urlparse(url)
    ext = tldextract.extract(url)
    url_lower = url.lower()

    return {
        # Basic Lengths & Counts
        "url_length": len(url),
        "count_dots": url.count("."),
        "count_hyphens": url.count("-"),
        "count_at": url.count("@"),
        "count_question": url.count("?"),
        "count_equal": url.count("="),
        "count_digits": sum(c.isdigit() for c in url),
        "count_special_chars": len(SPECIAL_CHAR_RE.findall(url)),
        
        # Domain Metrics
        "subdomain_length": len(ext.subdomain),
        "domain_length": len(ext.domain),
        
        # Security & Context Features
        "is_https": 1 if parsed.scheme == "https" else 0,
        "url_entropy": calculate_entropy(url),
        "has_suspicious_keyword": 1 if any(word in url_lower for word in SUSPICIOUS_KEYWORDS) else 0
    }

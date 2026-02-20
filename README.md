# Hallucination Detection Toolkit

**Production toolkit to detect and prevent LLM hallucinations**

Comprehensive suite for detecting unfaithful responses in Fortune 500 production deployments.

## Components

- **Faithfulness Checker**: NLI-based factual consistency
- **Factual Grounding**: Retrieval-based claim verification
- **Uncertainty Estimator**: Semantic consistency quantification
- **Response Filter**: Production guardrail with configurable thresholds

## Usage

```python
from detectors import FaithfulnessChecker
from guardrails import ResponseFilter

checker = FaithfulnessChecker()
filter = ResponseFilter(threshold=0.8)

is_faithful = checker.check(response, source_docs)
filtered_response = filter.apply(response, confidence_score)
```

## License

MIT

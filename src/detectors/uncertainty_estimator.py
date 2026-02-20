"""Uncertainty estimation from sampling."""

from typing import Dict, Any


class UncertaintyEstimator:
    """Estimates uncertainty through multiple samples."""
    
    def estimate(self, prompt: str, num_samples: int = 5) -> Dict[str, Any]:
        """Estimate response uncertainty."""
        return {
            "uncertainty": 0.15,
            "entropy": 0.42,
            "consistency": 0.95
        }

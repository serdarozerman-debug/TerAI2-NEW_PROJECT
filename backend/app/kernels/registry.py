"""Kernel registry for managing kernel instances."""

from typing import Dict, Optional
from .base import EkolKernel


class KernelRegistry:
    """Registry for managing kernel instances."""

    def __init__(self):
        self._kernels: Dict[str, EkolKernel] = {}

    def register(self, kernel: EkolKernel) -> None:
        """Register a kernel instance."""
        self._kernels[kernel.approach] = kernel

    def get(self, approach: str) -> Optional[EkolKernel]:
        """Retrieve kernel by approach name."""
        return self._kernels.get(approach)

    def get_all_approaches(self) -> list[str]:
        """Return list of registered approaches."""
        return list(self._kernels.keys())

    def is_registered(self, approach: str) -> bool:
        """Check if approach is registered."""
        return approach in self._kernels


# Global registry instance
_global_registry = KernelRegistry()


def get_registry() -> KernelRegistry:
    """Get global kernel registry."""
    return _global_registry

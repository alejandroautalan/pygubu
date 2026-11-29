from .config import TK_BITMAP_FORMATS, TK_IMAGE_FORMATS, TK_PHOTO_FORMATS
from .exceptions import StockImageException
from .loader import StockImageCache
from .registry import StockRegistry

DefaultRegistry = StockRegistry()  # pylint:disable=invalid-name

StockImage = StockImageCache(None, DefaultRegistry)  # pylint:disable=invalid-name

__all__ = [
    "TK_BITMAP_FORMATS",
    "TK_IMAGE_FORMATS",
    "TK_PHOTO_FORMATS",
    "StockImageException",
    "StockImageCache",
    "StockRegistry",
    "DefaultRegistry",
    "StockImage",
]

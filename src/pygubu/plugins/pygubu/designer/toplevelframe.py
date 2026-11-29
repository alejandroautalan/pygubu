import tkinter as tk

from .basehelpers import (
    ToplevelPreviewBaseBO,
    ToplevelPreviewFactory,
    ToplevelPreviewMixin,
)

ToplevelFramePreview = ToplevelPreviewFactory(
    "ToplevelFramePreview",
    (ToplevelPreviewMixin, tk.Frame, object),
    {},
)


class ToplevelFramePreviewBO(ToplevelPreviewBaseBO):
    class_ = ToplevelFramePreview

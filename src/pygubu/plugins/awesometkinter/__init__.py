# pylint: disable=invalid-name
import importlib

from pygubu.api.v1 import BuilderLoaderPlugin
from pygubu.i18n import _

_designer_tab_label = _("AwesomeTkinter")
_plugin_uid = "awesometkinter"
_designer_tabs = ("ttk", _designer_tab_label)


class AwesometkinterLoader(BuilderLoaderPlugin):
    module_map = {
        "pygubu.plugins.awesometkinter.frame": (
            f"{_plugin_uid}.Frame3d",
            f"{_plugin_uid}.ScrollableFrame",
        ),
        "pygubu.plugins.awesometkinter.button": (
            f"{_plugin_uid}.Button3d",
            f"{_plugin_uid}.Radiobutton",
            f"{_plugin_uid}.Checkbutton",
        ),
        "pygubu.plugins.awesometkinter.label": (
            f"{_plugin_uid}.AutoWrappingLabel",
            f"{_plugin_uid}.AutofitLabel",
        ),
        "pygubu.plugins.awesometkinter.progressbar": (
            f"{_plugin_uid}.RadialProgressbar",
            f"{_plugin_uid}.RadialProgressbar3d",
            f"{_plugin_uid}.Segmentbar",
        ),
        "pygubu.plugins.awesometkinter.scrollbar": (f"{_plugin_uid}.SimpleScrollbar",),
        "pygubu.plugins.awesometkinter.text": (f"{_plugin_uid}.ScrolledText",),
    }

    @classmethod
    def get_uid(cls) -> str:
        """Return plugin unique ID."""
        return "pygubu_awesometkinter"

    @classmethod
    def get_dependencies(cls) -> list[str]:
        """Return a list of required plugins UID."""
        return ["pygubu_tk", "pygubu_ttk"]

    def do_activate(self) -> bool:
        spec = importlib.util.find_spec("awesometkinter")
        return spec is not None

    def get_module_for(self, identifier: str) -> str:
        for module, identifiers in self.module_map.items():
            if identifier in identifiers:
                return module
        return None

    def get_all_modules(self):
        return [*self.module_map.keys()]

    def can_load(self, identifier: str) -> bool:
        return identifier.startswith("awesometkinter.")

    def get_designer_plugin(self):
        """Load class that implements IDesignerPlugin"""

        # Just load the module for properties definitions.
        # pylint: disable=import-outside-toplevel
        from .designer.designerplugin import AwesometkinterPlugin

        return AwesometkinterPlugin()

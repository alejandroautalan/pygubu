import importlib

from pygubu.api.v1 import BuilderLoaderPlugin
from pygubu.i18n import _

_designer_tab_label = _("tkcalendar")  # pylint: disable=invalid-name
_plugin_uid = "tkcalendar"  # pylint: disable=invalid-name


class TkcalendarLoader(BuilderLoaderPlugin):
    module_map = {
        "pygubu.plugins.tkcalendar.calendar": (f"{_plugin_uid}.Calendar",),
        "pygubu.plugins.tkcalendar.dateentry": (f"{_plugin_uid}.DateEntry",),
    }

    @classmethod
    def get_uid(cls) -> str:
        """Return plugin unique ID."""
        return "pygubu_tkcalendar"

    @classmethod
    def get_dependencies(cls) -> list[str]:
        """Return a list of required plugins UID."""
        return ["pygubu_ttk"]

    def do_activate(self) -> bool:
        spec = importlib.util.find_spec("tkcalendar")
        return spec is not None

    def get_module_for(self, identifier: str) -> str:
        for module, identifiers in self.module_map.items():
            if identifier in identifiers:
                return module
        return None

    def get_all_modules(self):
        return [*self.module_map.keys()]

    def can_load(self, identifier: str) -> bool:
        return identifier.startswith("tkcalendar.")

    def get_designer_plugin(self):
        """Load class that implements IDesignerPlugin"""
        # pylint: disable=import-outside-toplevel
        from .designer.designerplugin import TkcalendarPlugin

        return TkcalendarPlugin()

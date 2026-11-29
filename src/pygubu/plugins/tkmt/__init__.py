import importlib

from pygubu.api.v1 import BuilderLoaderPlugin
from pygubu.i18n import _

_designer_tab_label = _("TkinterModernThemes")  # pylint:disable=invalid-name
_plugin_uid = "tkmt"  # pylint:disable=invalid-name


class TkmthemesLoader(BuilderLoaderPlugin):
    module_map = {
        "pygubu.plugins.tkmt.widgets": (f"{_plugin_uid}.ThemedTKinterFrame",),
    }

    @classmethod
    def get_uid(cls) -> str:
        """Return plugin unique ID."""
        return "pygubu_tkintermodernthemes"

    def do_activate(self) -> bool:
        spec = importlib.util.find_spec("TKinterModernThemes")
        return spec is not None

    def get_module_for(self, identifier: str) -> str:
        for module, identifiers in self.module_map.items():
            if identifier in identifiers:
                return module
        return None

    def get_all_modules(self):
        return [*self.module_map.keys()]

    def can_load(self, identifier: str) -> bool:
        for builders in self.module_map.values():
            if identifier in builders:
                return True
        return False

    def get_designer_plugin(self):
        """Load class that implements IDesignerPlugin"""
        # pylint:disable=import-outside-toplevel
        from .designer.designerplugin import PygubuDesignerPlugin

        return PygubuDesignerPlugin()

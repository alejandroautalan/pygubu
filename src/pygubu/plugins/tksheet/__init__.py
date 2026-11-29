import importlib

from pygubu.api.v1 import BuilderLoaderPlugin
from pygubu.i18n import _

_designer_tab_label = _("tksheet")  # pylint:disable=invalid-name
_plugin_uid = "tksheet"  # pylint:disable=invalid-name


class TksheetLoader(BuilderLoaderPlugin):
    _module = "pygubu.plugins.tksheet.sheet"

    @classmethod
    def get_uid(cls) -> str:
        """Return plugin unique ID."""
        return "pygubu_tksheet"

    def do_activate(self) -> bool:
        spec = importlib.util.find_spec("tksheet")
        return spec is not None

    def get_module_for(self, identifier: str) -> str:
        return self._module

    def get_all_modules(self):
        return (self._module,)

    def can_load(self, identifier: str) -> bool:
        return identifier.startswith("tksheet.")

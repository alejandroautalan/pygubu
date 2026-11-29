"""No UI forms"""

# from .fields import CharField as CharFieldBase
# from .fields import ChoiceField as ChoiceFieldBase
# from .fields import IntegerField as IntegerFieldBase
# from .forms import FormBase
from .widget import FieldWidget

# class Form(FormBase):
#     pass


class NoUIWidget(FieldWidget):
    def __init__(self, *args, **kw):
        self._value = None
        super().__init__(*args, **kw)

    def wset_value(self, value):
        self._value = value

    def wget_value(self):
        return self._value

    def wmark_invalid(self, state: bool):
        print(f"Field {self.field_name} invalid: {state}")

    def wis_disabled(self) -> bool:
        return False


# class CharField(CharFieldBase, NoUIWidget):
#    pass


# class IntegerField(IntegerFieldBase, NoUIWidget):
#     pass


# class NoUIChoiceWidget(NoUIWidget, ChoiceWidget):
#    pass


# class ChoiceField(ChoiceFieldBase, NoUIChoiceWidget):
#    pass

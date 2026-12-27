import tkinter as tk
import unittest

import pygubu
import pygubu.widgets.scrollbarhelper
import pygubu.widgets.tkscrollbarhelper
import support


class TestScrollbarHelper(unittest.TestCase):
    def setUp(self):
        support.root_deiconify()
        xmldata = """<?xml version="1.0" ?>
<interface>
  <object class="pygubu.builder.widgets.scrollbarhelper" id="scrollbarhelper">
    <property name="scrolltype">both</property>
    <property name="padding">5 5 5 5</property>
    <property name="relief">raised</property>
    <layout>
      <property name="column">0</property>
      <property name="propagate">True</property>
      <property name="row">0</property>
    </layout>
    <child>
      <object class="tk.Canvas" id="tk.Canvas_1">
        <property name="background">#d9d900</property>
        <property name="scrollregion">0 0 10i 10i</property>
        <layout>
          <property name="column">0</property>
          <property name="propagate">True</property>
          <property name="row">0</property>
        </layout>
      </object>
    </child>
  </object>
</interface>
"""
        builder = pygubu.Builder()
        builder.add_from_string(xmldata)
        self.widget = builder.get_object("scrollbarhelper")

    def tearDown(self):
        support.root_withdraw()

    def test_class(self):
        self.assertIsInstance(
            self.widget, pygubu.widgets.scrollbarhelper.ScrollbarHelper
        )
        self.widget.destroy()

    def test_padding(self):
        expected_value = ("5", "5", "5", "5")
        tclobj = self.widget.cget("padding")
        padding = (
            str(tclobj[0]),
            str(tclobj[1]),
            str(tclobj[2]),
            str(tclobj[3]),
        )
        self.assertEqual(expected_value, padding)
        self.widget.destroy()


class TestTkScrollbarHelper(unittest.TestCase):
    def setUp(self):
        support.root_deiconify()
        xmldata = """<?xml version="1.0" ?>
<interface>
  <object class="pygubu.builder.widgets.tkscrollbarhelper" id="scrollbarhelper">
    <property name="scrolltype">both</property>
    <property name="padx">5</property>
    <property name="pady">10</property>
    <property name="relief">raised</property>
    <layout>
      <property name="column">0</property>
      <property name="propagate">True</property>
      <property name="row">0</property>
    </layout>
    <child>
      <object class="tk.Canvas" id="tk.Canvas_1">
        <property name="background">#d9d900</property>
        <property name="scrollregion">0 0 10i 10i</property>
        <layout>
          <property name="column">0</property>
          <property name="propagate">True</property>
          <property name="row">0</property>
        </layout>
      </object>
    </child>
  </object>
</interface>
"""
        builder = pygubu.Builder()
        builder.add_from_string(xmldata)
        self.widget = builder.get_object("scrollbarhelper")

    def tearDown(self):
        support.root_withdraw()

    def test_class(self):
        self.assertIsInstance(
            self.widget, pygubu.widgets.tkscrollbarhelper.TkScrollbarHelper
        )
        self.widget.destroy()

    def test_padx(self):
        prop = "padx"
        expected_value = "5"
        tclobj = self.widget.cget(prop)
        value = str(tclobj)
        self.assertEqual(expected_value, value)
        self.widget.destroy()

    def test_pady(self):
        prop = "pady"
        expected_value = "10"
        tclobj = self.widget.cget(prop)
        value = str(tclobj)
        self.assertEqual(expected_value, value)
        self.widget.destroy()


class TestTextScrollbarResize(unittest.TestCase):
    def setUp(self):
        support.root_deiconify()
        self.addCleanup(support.root_withdraw)

    def test_ttk_partial_wide_line(self):
        self.check_partial_wide_line(pygubu.widgets.scrollbarhelper.ScrollbarHelper)

    def test_tk_partial_wide_line(self):
        self.check_partial_wide_line(pygubu.widgets.tkscrollbarhelper.TkScrollbarHelper)

    def check_partial_wide_line(self, cls):
        helper = cls(support.get_tk_root(), scrolltype="both")
        self.addCleanup(helper.destroy)
        text = tk.Text(helper.container, width=20, height=4, wrap="none")
        helper.add_child(text)
        text.insert("1.0", "a\n" * 4 + "b" * 80 + "\nc\nd")
        height = text.winfo_reqheight()

        # Bound the number of resizes so a regression cannot hang Tk.
        sizes = []

        def on_resize(event):
            sizes.append(event.height)
            if len(sizes) >= 10:
                text.configure(xscrollcommand="")

        text.bind("<Configure>", on_resize)
        helper.place(width=text.winfo_reqwidth(), height=height)
        helper.update()
        self.assertFalse(helper.hsb.winfo_ismapped())

        # One pixel of the long line appears, then the bar covers it.
        sizes.clear()
        helper.place_configure(height=height + 1)
        helper.update()
        self.assertLess(len(sizes), 10)
        self.assertTrue(helper.hsb.winfo_ismapped())
        self.assertEqual(helper.hsb.get(), (0.0, 1.0))

        helper.place_configure(height=height)
        helper.update()
        self.assertFalse(helper.hsb.winfo_ismapped())
        text.yview_scroll(2, "units")
        helper.update()
        self.assertLess(helper.hsb.get()[1], 1)
        text.delete("5.0", "5.end")
        helper.update()
        self.assertFalse(helper.hsb.winfo_ismapped())


if __name__ == "__main__":
    unittest.main()

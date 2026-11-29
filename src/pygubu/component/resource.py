from abc import ABC, abstractmethod
from enum import Enum, auto
from functools import reduce
from typing import Any
from urllib.parse import urlparse


class ResourceError(Exception): ...  # noqa: E701


class ResourceValue(Enum):
    UNDEFINED = auto()


class ResouceDefinition:  # pylint: disable=too-few-public-methods
    def __init__(self, uid: str, meta: dict = None):
        self.uid = uid
        self.meta = {} if meta is None else meta

    def __repr__(self):
        return f"{type(self).__name__}({self.uid}, {self.meta})"


class IDataPool(ABC):
    """A generic pool of data."""

    # pylint: disable=unused-argument
    def add_definition(self, definition: ResouceDefinition):
        """Add a resouce definition to the pool."""

    @abstractmethod
    def get_resource(
        self, uri: str, *, default_value=ResourceValue.UNDEFINED, **kw
    ) -> Any:
        """Get resource value from pool.

        If value for uri is not defined, must return ResourceValue.UNDEFINED
        If uri is invalid, must return ResourceError
        For any other error must return ResourceError
        """

    def get_uri_path(self, uri: str) -> str:
        try:
            result = urlparse(uri)
            if all([result.scheme == "res", result.netloc]):
                return f"{result.netloc}{result.path}"
        except AttributeError:
            pass
        raise ResourceError(f"Invalid URI: {uri}")


class DictDataPool(IDataPool):
    def __init__(self, data: dict = None):
        self.data = {} if data is None else data

    def get_resource(
        self, uri: str, *, default_value=ResourceValue.UNDEFINED, **kw
    ) -> Any:
        path = self.get_uri_path(uri)
        return self.deep_get(self.data, path, default_value)

    def deep_get(self, dictionary, keys, default):
        return reduce(
            lambda d, key: (d.get(key, default) if isinstance(d, dict) else default),
            keys.split("/"),
            dictionary,
        )


class ChainedResoucePool(IDataPool):
    def __init__(self, chain: list[IDataPool]):
        self.chain = chain

    def add_definition(self, definition: ResouceDefinition):
        for pool in self.chain:
            pool.add_definition(definition)

    def get_resource(
        self, uri: str, *, default_value=ResourceValue.UNDEFINED, **kw
    ) -> Any:
        value = ResourceValue.UNDEFINED
        for rpool in self.chain:
            value = rpool.get_resource(uri, **kw)
            is_undefined = (
                isinstance(value, ResourceValue) and value == ResourceValue.UNDEFINED
            )
            if not is_undefined:
                break
        is_undefined = (
            isinstance(value, ResourceValue) and value == ResourceValue.UNDEFINED
        )
        if is_undefined:
            value = default_value
        return value


class PygubuResourcePool(IDataPool):
    def __init__(self):
        self._definitions = {}
        self.translator = None
        self.value_cache = {}

    def add_definition(self, definition: ResouceDefinition):
        self._definitions[definition.uid] = definition

    def get_resource(
        self, uri: str, *, default_value=ResourceValue.UNDEFINED, **kw
    ) -> Any:
        value = ResourceValue.UNDEFINED
        uid = self.get_uri_path(uri)
        if uid in self.value_cache:
            return self.value_cache[uid]
        if uid in self._definitions:
            value = self.create_value(uid)
        is_undefined = (
            isinstance(value, ResourceValue) and value == ResourceValue.UNDEFINED
        )
        if is_undefined:
            value = default_value
        else:
            # store value in cache
            self.value_cache[uid] = value
        return value

    def create_value(self, res_uid: str):
        rdef: ResouceDefinition = self._definitions[res_uid]

        def_uri = rdef.meta["uri"]
        if def_uri == "pygubu://text":
            return self.create_text(rdef)
        return ResourceValue.UNDEFINED

    def create_text(self, definition: ResouceDefinition):
        return definition.meta["text"]


if __name__ == "__main__":
    test_data = {"value_a": 185, "lists": {"dogs": [10, 20, 30]}}
    test_pool = DictDataPool(test_data)
    rlist = [
        "res://value_a",
        "res://lists/dogs",
        "something",
        "res://lists/dogs//failed",
    ]
    for uri_item in rlist:
        try:
            res = test_pool.get_resource(uri_item)
            print(res)
        except ResourceError:
            print("Invalid uri error:", uri_item)

    print("Chained test:")
    data1 = {"dog_age": 5}
    data2 = {"dog_age": 10, "dog_name": "generic dog"}
    pool_a = DictDataPool(data1)
    pool_b = DictDataPool(data2)
    pool_chain = ChainedResoucePool([pool_a, pool_b])
    rlist = [
        "res://dog_age",
        "res://dog_name",
        "res://dog_failed",
        "ftp//invalid_uri",
    ]
    for uri_item in rlist:
        try:
            res = pool_chain.get_resource(uri_item)
            print(res)
        except ResourceError:
            print("Invalid uri error:", uri_item)
    print("Test default value:")
    uri_test = "res://dog_not_exist"
    rvalue = pool_chain.get_resource(uri_test, default_value=None)
    print(f"Value for {uri_test} -> {rvalue}")

    print("Test pygubu resource pool:\n")
    res_def = [
        ResouceDefinition(
            "string1",
            meta={
                "uri": "pygubu://text",
                "i18n_translatable": True,
                "i18n_context": "Main window",
                "i18n_comment": "Es un boton grande",
                "text": "simple button",
            },
        )
    ]
    test_pool = PygubuResourcePool()
    for ritem in res_def:
        test_pool.add_definition(ritem)

    uri_test = "res://string1"
    rvalue = test_pool.get_resource(uri_test)
    print(f"Value for {uri_test} is {rvalue}")

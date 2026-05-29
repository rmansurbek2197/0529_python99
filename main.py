class PluginLoader:
    def __init__(self, plugin_dir):
        self.plugin_dir = plugin_dir
        self.plugins = []

    def load_plugins(self):
        import os
        for filename in os.listdir(self.plugin_dir):
            if filename.endswith(".py"):
                plugin_name = filename[:-3]
                plugin_module = __import__(f"{self.plugin_dir}.{plugin_name}")
                self.plugins.append(getattr(plugin_module, plugin_name))

    def get_plugins(self):
        return self.plugins

    def run_plugins(self):
        for plugin in self.plugins:
            plugin.run()

class Plugin:
    def __init__(self, name):
        self.name = name

    def run(self):
        print(f"Plugin {self.name} is running")

class MyPlugin(Plugin):
    def __init__(self):
        super().__init__("MyPlugin")

    def run(self):
        print("MyPlugin is running")

def main():
    plugin_dir = "plugins"
    loader = PluginLoader(plugin_dir)
    loader.load_plugins()
    plugins = loader.get_plugins()
    for plugin in plugins:
        plugin.run()

if __name__ == "__main__":
    main()

import importlib
import importlib.util

class DynamicPluginLoader:
    def __init__(self, plugin_dir):
        self.plugin_dir = plugin_dir

    def load_plugin(self, plugin_name):
        spec = importlib.util.spec_from_file_location(plugin_name, f"{self.plugin_dir}/{plugin_name}.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def run_plugin(self, plugin_name):
        plugin = self.load_plugin(plugin_name)
        plugin.run()

def run_dynamic_plugin(plugin_name):
    loader = DynamicPluginLoader("plugins")
    loader.run_plugin(plugin_name)

def test_dynamic_plugin():
    run_dynamic_plugin("myplugin")

test_dynamic_plugin()

import inspect

class PluginInspector:
    def __init__(self, plugin):
        self.plugin = plugin

    def get_plugin_info(self):
        info = {}
        info["name"] = self.plugin.__name__
        info["methods"] = inspect.getmembers(self.plugin, inspect.isfunction)
        return info

def inspect_plugin(plugin):
    inspector = PluginInspector(plugin)
    return inspector.get_plugin_info()

def test_plugin_inspector():
    plugin = MyPlugin()
    info = inspect_plugin(plugin)
    print(info)

test_plugin_inspector()
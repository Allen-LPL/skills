"""List host tool availability without executing tools or enumerating phones."""
import json
import shutil


def inventory():
    return {name: shutil.which(name) is not None for name in
            ("xcodebuild", "xcrun", "node", "appium", "pymobiledevice3")}


if __name__ == "__main__":
    print(json.dumps(inventory(), sort_keys=True))

import json
import sys

class Parser():
    def __init__(self, config_file):
        self.config = config_file

    def set_defaults(self):
        self.default_conf = {"level_max_time": 90}
        return self.default_conf

    def detect_dups(self, dicts):
        seen = []
        for key , _ in dicts:
            if key in seen:
                raise TypeError("duplicate detected")
            if key not in seen:
                seen.append(key)
        return dict(dicts)

    def handle_comments(self):
        cleaned_lines = []
        with open(self.config) as f:
            for line in f:
                stripped = line.strip()
                if stripped and not stripped.startswith('#'):
                    cleaned_lines.append(line)
        clear_json_str = "".join(cleaned_lines)
        if not clear_json_str:
            print("warning: empty json file detected, falling back to default value")
            return self.default_conf
        try:
            nodups_string = json.loads(clear_json_str, object_pairs_hook=self.detect_dups)
        except TypeError:
            print("warning: duplicates detected , falling back to default values")
            return self.default_conf
        return nodups_string

    def strip_keys(self, content):
        new = {}
        for c in content:
            new[c.strip()] = content[c]
        return new

    def read_config(self):
        try:
            content = self.handle_comments()
        except json.JSONDecodeError:
            print(
                "warning: config_file content does not respect json format, falling back to defaults values")
            return self.default_conf
        if not isinstance(content, dict):
            print(
                "warning: config_file content is not supported in a format other than dictionary, falling back to defaults values")
            return self.default_conf
        return self.strip_keys(content)

    def validate_key(self, k, config_content, default_config):
        if k != "level_max_time":
            return None

        value = config_content[k]
        if isinstance(value, bool) or not isinstance(value, int) or value < 90:
            print(
                "warning: level_max_time must be an integer of at least 90 seconds, "
                "falling back to 90 seconds"
            )
            return default_config["level_max_time"]
        return value

    def parse_config(self):
        default_config = self.set_defaults()
        config_content = self.read_config()
        new = {}
        supported_keys = ['level_max_time']

        for k in config_content:
            if k not in supported_keys:
                continue
            new[k] = self.validate_key(k, config_content, default_config)

        for k, default_val in self.default_conf.items():
            if k in supported_keys and k not in new:
                new[k] = default_val

        return new


# try:
#     parser = Parser("config.json")
#     final_config = parser.parse_config()
#     print("\nSuccessfully parsed configuration:")
#     for key, value in final_config.items():
#         print(f"  {key}: {value} ({type(value).__name__})")
# except Exception as e:
#     print(f"Error: {e}")
#     sys.exit(1)

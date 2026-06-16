class SimpleJSON:
    @staticmethod
    def dumps(obj, indent=0):
        if isinstance(obj, dict):
            items = []
            for k, v in obj.items():
                items.append(f'"{k}": {SimpleJSON.dumps(v, indent + 1)}')
            spaces = "  " * indent
            return "{\n" + ",\n".join(["  " + spaces + i for i in items]) + "\n" + spaces + "}"
        elif isinstance(obj, list):
            items = [SimpleJSON.dumps(i, indent + 1) for i in obj]
            return "[" + ", ".join(items) + "]"
        elif isinstance(obj, str):
            return f'"{obj}"'
        elif isinstance(obj, bool):
            return "true" if obj else "false"
        elif obj is None:
            return "null"
        else:
            return str(obj)

    @staticmethod
    def loads(s):
        s = s.strip()
        if s.startswith('{'):
            return SimpleJSON._parse_dict(s)
        elif s.startswith('['):
            return SimpleJSON._parse_list(s)
        elif s.startswith('"'):
            return s.strip('"')
        elif s == 'true':
            return True
        elif s == 'false':
            return False
        elif s == 'null':
            return None
        else:
            try:
                return int(s)
            except:
                return float(s)

    @staticmethod
    def _parse_dict(s):
        s = s[1:-1].strip()
        if not s:
            return {}
        result = {}
        parts = []
        current = ""
        in_string = False
        level = 0

        for ch in s:
            if ch == '"':
                in_string = not in_string
                current += ch
            elif ch == '{' and not in_string:
                level += 1
                current += ch
            elif ch == '}' and not in_string:
                level -= 1
                current += ch
            elif ch == ',' and level == 0 and not in_string:
                parts.append(current)
                current = ""
            else:
                current += ch
        if current:
            parts.append(current)

        for part in parts:
            if ':' in part:
                k, v = part.split(':', 1)
                result[SimpleJSON.loads(k)] = SimpleJSON.loads(v)
        return result

    @staticmethod
    def _parse_list(s):
        s = s[1:-1].strip()
        if not s:
            return []
        items = []
        current = ""
        in_string = False
        level = 0

        for ch in s:
            if ch == '"':
                in_string = not in_string
                current += ch
            elif ch == '[' and not in_string:
                level += 1
                current += ch
            elif ch == ']' and not in_string:
                level -= 1
                current += ch
            elif ch == ',' and level == 0 and not in_string:
                items.append(current)
                current = ""
            else:
                current += ch
        if current:
            items.append(current)

        return [SimpleJSON.loads(i) for i in items]


if __name__ == "__main__":
    data = {"name": "Alice", "age": 30, "city": "Moscow"}

    json_str = SimpleJSON.dumps(data, 0)
    print("Сериализация:")
    print(json_str)

    parsed = SimpleJSON.loads(json_str)
    print("\nДесериализация:")
    print(parsed)

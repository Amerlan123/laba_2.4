class SimpleXML:
    @staticmethod
    def serialize(obj, root="root", indent=0):
        spaces = "  " * indent
        if isinstance(obj, dict):
            result = [f'{spaces}<{root}>']
            for k, v in obj.items():
                if isinstance(v, list):
                    for item in v:
                        result.append(SimpleXML.serialize(item, k, indent + 1))
                else:
                    result.append(SimpleXML.serialize(v, k, indent + 1))
            result.append(f'{spaces}</{root}>')
            return '\n'.join(result)
        else:
            return f'{spaces}<{root}>{str(obj)}</{root}>'

    @staticmethod
    def deserialize(xml_str):
        xml_str = xml_str.strip()
        tag = SimpleXML._get_tag(xml_str)
        content = SimpleXML._get_content(xml_str)
        return SimpleXML._parse(content)

    @staticmethod
    def _get_tag(s):
        start = s.find('<') + 1
        end = s.find('>')
        return s[start:end]

    @staticmethod
    def _get_content(s):
        start = s.find('>') + 1
        end = s.rfind('<')
        return s[start:end].strip()

    @staticmethod
    def _parse(content):
        result = {}
        i = 0
        while i < len(content):
            if content[i] == '<':
                end = content.find('>', i)
                tag = content[i + 1:end]
                close = f'</{tag}>'
                close_pos = content.find(close, end)
                inner = content[end + 1:close_pos]
                if inner.strip() and not inner.strip().startswith('<'):
                    result[tag] = inner.strip()
                else:
                    result[tag] = SimpleXML._parse(inner)
                i = close_pos + len(close)
            else:
                i += 1
        return result if result else content


if __name__ == "__main__":
    data = {"person": {"name": "Alice", "age": "30"}}

    xml_str = SimpleXML.serialize(data)
    print("Сериализация:")
    print(xml_str)

    parsed = SimpleXML.deserialize(xml_str)
    print("\nДесериализация:")
    print(parsed)

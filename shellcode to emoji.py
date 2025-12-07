filename = 'Script.PS1'
emojies = ''

with open(filename, 'rb') as file:
    data = file.read()
    for byte in data:
        hex_str = f"0x1F4{byte:02X}"
        codepoint = int(hex_str, 16)
        try:
            emojies += chr(codepoint)
        except ValueError:
            print(f"{hex_str}: Invalid Unicode code point")

template = """
function G{param($s)$o="";$e=[System.Globalization.StringInfo]::GetTextElementEnumerator($s);while($e.MoveNext()){$e.GetTextElement().EnumerateRunes()|%{$o+=[char]([int]("0x$($_.Value.ToString('X'))".Remove(2,3)))}}$o}
iex(G $data)
"""

with open("output.ps1", "w", encoding="utf-8-sig") as f:
    f.write("$data = '{0}'".format(emojies))
    f.write(template)
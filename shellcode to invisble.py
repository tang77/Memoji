filename = 'Script.PS1'
ghosts = ''

with open(filename, 'rb') as file:
    data = file.read()
    for byte in data:
        if hex(byte) == '0xa' or hex(byte) == '0xd':
            hex_str = "0x1DC0"
        else:
            hex_str = f"0xE00{byte:02X}"
        codepoint = int(hex_str, 16)
        try:
            ghosts += chr(codepoint)
        except ValueError:
            print(f"{hex_str}: Invalid Unicode code point")

template = """
function G{param($s)$o="";$e=[System.Globalization.StringInfo]::GetTextElementEnumerator($s);while($e.MoveNext()){$e.GetTextElement().EnumerateRunes()|%{if($_.Value.Equals(7616)){$o+="`n"}else{$o+=[char]([int]("0x$($_.Value.ToString('X'))".Remove(2,3)))}}}$o}
iex(G $data)
"""

with open("output2.ps1", "w", encoding="utf-8-sig") as f:
    f.write("$data = '{0}'".format(ghosts))
    f.write(template)
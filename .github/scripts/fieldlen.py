import sys, xml.etree.ElementTree as ET
r = ET.parse(sys.argv[1]).getroot()
vals = [(n.get('text') or '') for n in r.iter('node') if (n.get('class') or '').endswith('EditText')]
print(len(vals[0]) if vals else 0)

import tempfile, unittest
from pathlib import Path
from rooom_parse.core import DocumentConverter
class DocTests(unittest.TestCase):
 def test_html_and_chunks(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'a.html'; p.write_text('<h1>Title</h1><p>Hello world.</p>',encoding='utf-8')
   c=DocumentConverter(); doc=c.convert(p)
   self.assertIn('Title',doc.text); self.assertTrue(c.chunks(doc,200,20))
if __name__=='__main__': unittest.main()

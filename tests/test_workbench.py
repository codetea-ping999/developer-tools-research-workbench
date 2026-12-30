import io
import json
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
import workbench as w

class Sources(unittest.TestCase):
    def setUp(self):self.d=w.load()
    def test_count(self):self.assertEqual(len(self.d['items']),5)
    def test_ids(self):self.assertEqual(set(x['id'] for x in self.d['items']),set(w.IDS))
    def test_invalid_sha(self):
        self.d['items'][0]['commit']='main'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_url(self):
        self.d['items'][0]['url']='http://local.invalid'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_readme(self):
        self.d['items'][0]['readme']='../README.md'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_duplicate(self):
        self.d['items'][1]=self.d['items'][0]
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_prerelease(self):
        self.d['items'][0]['release']['prerelease']=True
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_release_sha(self):
        self.d['items'][0]['release']['commit']='main'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_no_runtime_claim(self):
        self.d['items'][0]['verification']='tested'
        with self.assertRaises(w.ReviewError):w.validate(self.d)
    def test_catalog_has_pins(self):
        doc=(w.ROOT/'docs/CATALOG.md').read_text(encoding='utf-8')
        for row in self.d['items']:self.assertIn(row['commit'],doc);self.assertIn(row['release']['commit'],doc)
    def test_raea_license_note(self):
        self.assertIn('FSL-1.1-ALv2',self.d['items'][0]['license_en']);self.assertIn('competing-use',self.d['items'][0]['license_en'])
class Plans(unittest.TestCase):
    def test_all_pending(self):
        for id in w.IDS:self.assertTrue(all(x['status']=='pending' for x in w.plan(w.load(),id)['gates']))
    def test_single_domain(self):self.assertEqual(w.plan(w.load(),'motty')['id'],'motty')
    def test_unknown(self):
        with self.assertRaises(w.ReviewError):w.plan(w.load(),'unknown')
    def test_no_execution(self):
        with patch('socket.socket',side_effect=AssertionError),patch('subprocess.Popen',side_effect=AssertionError),redirect_stdout(io.StringIO()) as out:
            self.assertEqual(w.main(['plan','raea']),0);self.assertEqual(json.loads(out.getvalue())['scope'],'planning-only-no-execution')
    def test_creative_only(self):
        with redirect_stdout(io.StringIO()) as out:self.assertEqual(w.main(['list','--category','creative']),0);self.assertEqual([x['id'] for x in json.loads(out.getvalue())],['raea'])
    def test_storage_scope(self):self.assertIn('No real drive scan',w.plan(w.load(),'mangodisk')['gates'][0]['requirement'])
    def test_remote_scope(self):self.assertIn('no real keys',w.plan(w.load(),'motty')['gates'][0]['requirement'])
    def test_writing_synthetic(self):self.assertIn('synthetic text',w.plan(w.load(),'pagekin')['gates'][1]['requirement'])
    def test_knowledge_synthetic(self):self.assertIn('synthetic docs',w.plan(w.load(),'ragflow')['gates'][0]['requirement'])
if __name__=='__main__':unittest.main()

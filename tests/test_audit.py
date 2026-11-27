import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from ark_validation_claim_audit.audit import audit, claims, evidence, prose
from ark_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_phrases(self):
        for phrase in YES:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (True, False))
        for phrase in NO:
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, True))
        for phrase in ('ark', 'archival resource key', 'archival resource', 'ark.org', 'identifier', 'digits', 'prefix', 'suffix'):
            with self.subTest(phrase=phrase):
                self.assertEqual(claims(phrase), (False, False))
        self.assertEqual(claims("doesn't validate-ark"), (False, True))
        self.assertEqual(claims('documented ark validation claim false'), (True, False))
        self.assertEqual(claims('ark validation claim audit'), (True, False))
        self.assertEqual(claims('documented no ark validation claim false'), (False, True))
        self.assertEqual(claims(prose('```\nvalidate ark\n```\n~~~\nno ark validation\n~~~')), (False, False))
        self.assertEqual(claims(prose('`validate ark`')), (True, False))

    def test_routes(self):
        for source in ('import idutils\nidutils.is_ark(x)', 'import idutils as iu\niu.is_ark(x)', 'from idutils import is_ark\nis_ark(x)', 'from idutils import is_ark as check\ncheck(x)'):
            with self.subTest(source=source): self.assertTrue(evidence(source))
        for source in ('from arklet.ark.forms import validate_ark as f\nf(x)', 'from arklet.ark import forms\nforms.validate_ark(x)', 'import arklet.ark.forms\narklet.ark.forms.validate_ark(x)', 'import arklet.ark.forms as f\nf.validate_ark(x)'):
            self.assertTrue(evidence(source))
        for name in GENERIC:
            for source in ('x.' + name + '(v)', 'from package import ' + name + ' as f\nf(v)', 'x = thing()\nx.' + name + '(v)'):
                with self.subTest(source=source): self.assertTrue(evidence(source))

    def test_not_evidence(self):
        cases = ['import idutils', 'is_ark(x)', 'x.is_ark(x)', 'validate_ark(x)', 'from idutils import *\nis_ark(x)', 'import idutils.is_ark\nidutils.is_ark(x)', 'idutils.is_ark(x)', 'import idutils\nidutils = 1\nidutils.is_ark(x)', 'import idutils as iu\nwith x as iu: pass\niu.is_ark(x)', 'from idutils import is_ark\ndef is_ark(x): pass\nis_ark(x)', 'def validate_ark(x): pass\nx.validate_ark(x)', 'import idutils\nidutils.normalize_pid(x, "ark")', 'import idutils\nidutils.to_url(x, "ark")', 'import idutils\nidutils.detect_identifier_schemes(x)', 'import idutils\nidutils.ark_suffix_regexp.match(x)', 'import idutils\nidutils.ark_suffix_regexp.search(x)', 'import validators\nvalidators.ark(x)', 'import stdnum\nstdnum.ark(x)', 'import pyark\npyark.lookup(x)', 'import scholid\nscholid.checksum(x)', 'import re\nre.match("ark", x)', 'len(x) == 9', 'x.isdigit()', 'x.startswith("ark.org/")', 'registry.lookup(x)', '"validate ark"', '# validate ark', 'import subprocess\nsubprocess.run(["checker"])', 'import arklet\narklet.parse_ark(x)', 'import arklet\narklet.noid_check_digit(x)', 'import arklet\narklet.validate_shoulder(x)', 'Ark.clean(x)', 'Ark.objects.mint()', 'oarepo_ark.mint()', 're.search("ark", x)', 're.fullmatch("ark", x)', 'idutils.is_ark', 'from idutils import is_ark\nwith x as is_ark: pass\nis_ark(x)', 'def broken(']
        for name in ('handle doi ror urn orcid isni istc cstr openalex viaf wikidata gnd hal swh rrid pmid pmcid arxiv ean email url ror lsid purl').split(): cases.append('import idutils\nidutils.is_' + name + '(x)')
        for source in cases:
            with self.subTest(source=source): self.assertFalse(evidence(source))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); doc = root / 'README.md'; doc.write_text('validate ark')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir(); (root / 'tests/test_x.py').write_text('import idutils\nidutils.is_ark(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import idutils\nidutils.is_ark(x)')
            self.assertFalse(audit(root)['findings'])
            doc.write_text('no ark validation')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'app.py').unlink(); self.assertFalse(audit(root)['findings'])

    def test_files_and_ignore(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'README.md').write_text('validate ark')
            for name in ('fixtures', 'docs', 'examples'):
                (root / name).mkdir(); (root / name / 'x.py').write_text('import idutils\nidutils.is_ark(x)')
            (root / 'a.py').write_text('import idutils'); (root / 'b.py').write_text('idutils.is_ark(x)')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'good.py').write_text('import idutils\nidutils.is_ark(x)')
            (root / 'link.py').symlink_to(root / 'good.py')
            self.assertTrue(audit(root, ['good.py'])['findings'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); (root / 'README.md').write_text('validate ark')
            cmd = [sys.executable, '-m', 'ark_validation_claim_audit']
            self.assertEqual(subprocess.run(cmd + ['--version'], capture_output=True, text=True).stdout.strip(), '0.1.0')
            result = subprocess.run(cmd + ['audit', tmp, '--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2); self.assertTrue(json.loads(result.stdout)['findings'])
            self.assertEqual(subprocess.run(cmd + ['audit', '/nonexistent'], capture_output=True).returncode, 1)
            self.assertEqual(subprocess.run(cmd + ['audit', '--fail-on', 'HIGH'], capture_output=True).returncode, 1)
